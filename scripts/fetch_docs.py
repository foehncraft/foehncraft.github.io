"""Pull the documentation of the tool repositories into this site.

Reads sources.yml. For each section it takes the repository (a shallow,
sparse clone of main, or a local checkout given with --local NAME=PATH),
copies the listed pages into docs/<dir>/, rewrites every link that points
elsewhere in the repository, and writes the sidebar to nav.yml.

Link rewriting, for a link in a copied page:
  another copied page        relative link to it on this site
  a page of another tool     on GitHub in the source, relative link to it here
  a file under assets/       copied next to the pages, relative link
  anything else in the repo  https://github.com/<repo>/blob|tree/main/...

    python scripts/fetch_docs.py                  # clone from GitHub
    python scripts/fetch_docs.py --local Foehncraft=../Foehncraft
"""

from __future__ import annotations

import argparse
import fnmatch
import hashlib
import posixpath
import re
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
CACHE = ROOT / ".cache" / "repos"
NAV_FILE = ROOT / "nav.yml"
TRANSLATIONS = ROOT / "translations"

# Markdown links and images: [text](target "title") and ![alt](target)
MD_LINK = re.compile(
    r"(!?\[(?:[^\[\]]|!?\[[^\]]*\]\([^)]*\))*\]\()(<[^>]+>|[^)\s]+)((?:\s+\"[^\"]*\")?\))")
# Reference definitions: [id]: target
MD_REF = re.compile(r"^(\s*\[[^\]]+\]:\s*)(\S+)", re.M)
# HTML attributes
HTML_ATTR = re.compile(r"""(\b(?:href|src|poster)=)(["'])([^"']+)\2""")
# Fenced code blocks are left alone
FENCE = re.compile(r"^(```|~~~).*?^\1\s*$", re.M | re.S)
FENCE_LINE = re.compile(r" *(`{3,}|~{3,})")
LIST_ITEM = re.compile(r"( *)([-*+]|\d{1,9}[.)])( +)(?=\S)")
RULE_LINE = re.compile(r" {0,3}([-*_])( *\1){2,} *$")

# Status badges (CI, release, licence) belong on GitHub, not on the site
BADGE_LINE = re.compile(r"^\[!\[[^\]]*\]\([^)]*\)\]\([^)]*\)\s*\n", re.M)

# A page of a tool repository on GitHub: https://github.com/<repo>/blob/main/<path>.md
GITHUB_PAGE = re.compile(r"^https://github\.com/([\w.-]+/[\w.-]+)/blob/main/([^#?]+\.md)(#.*)?$")

EXTERNAL = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//|#)", re.I)


def run(*cmd: str, cwd: Path | None = None) -> None:
    subprocess.run(cmd, cwd=cwd, check=True)


def checkout(repo: str, local: dict[str, Path]) -> Path:
    name = repo.split("/")[1]
    if name in local:
        return local[name]
    dest = CACHE / name
    if dest.exists():
        shutil.rmtree(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    run("git", "clone", "--quiet", "--depth", "1", "--filter=blob:none",
        "--sparse", f"https://github.com/{repo}.git", str(dest))
    run("git", "sparse-checkout", "set", "docs", "assets", cwd=dest)
    return dest


class Section:
    def __init__(self, spec: dict, src: Path | None):
        self.name = spec["name"]
        self.dir = spec["dir"]
        self.repo = spec.get("repo")
        self.src = src
        self.exclude = spec.get("exclude", [])
        self.nav = spec.get("nav", [])
        # repository path -> site path (relative to docs/)
        self.pages: dict[str, str] = {}

    def excluded(self, path: str) -> bool:
        return any(fnmatch.fnmatch(path, pat) for pat in self.exclude)

    def collect(self, mapping: dict[str, str]) -> None:
        """Fill self.pages from the pages: mapping of sources.yml."""
        for repo_path, site_path in mapping.items():
            if repo_path.endswith("/"):
                base = self.src / repo_path
                for f in sorted(base.rglob("*")):
                    if not f.is_file():
                        continue
                    rel = f.relative_to(self.src).as_posix()
                    if self.excluded(rel) or rel in self.pages:
                        continue
                    inner = f.relative_to(base).as_posix()
                    self.pages[rel] = posixpath.normpath(
                        posixpath.join(self.dir, site_path, inner))
            else:
                self.pages[repo_path] = posixpath.normpath(
                    posixpath.join(self.dir, site_path))


# (repository in lower case, repository path) -> site path, over all sections
SITE_PAGES: dict[tuple[str, str], str] = {}


def github_url(repo: str, path: str, src: Path) -> str:
    kind = "tree" if (src / path).is_dir() else "blob"
    return f"https://github.com/{repo}/{kind}/main/{path}"


def rewrite_target(target: str, page_repo: str, page_site: str,
                   sec: Section, assets: dict[str, str], html: bool = False) -> str:
    m = GITHUB_PAGE.match(target)
    if m and not html:
        # The tools link to each other's pages on GitHub; stay on this site
        # when the page is here too (the quick start runs through all three).
        site = SITE_PAGES.get((m.group(1).lower(), m.group(2)))
        if site:
            return posixpath.relpath(site, posixpath.dirname(page_site)) + (m.group(3) or "")
    if EXTERNAL.match(target):
        return target
    bare = target.strip("<>")
    path, sep, frag = bare.partition("#")
    path, qsep, query = path.partition("?")
    if not path:
        return target
    resolved = posixpath.normpath(
        posixpath.join(posixpath.dirname(page_repo), path))
    if resolved.startswith("../"):
        return target  # outside the repository, leave it
    site = sec.pages.get(resolved)
    if site is None and resolved.startswith("assets/") and (sec.src / resolved).is_file():
        site = posixpath.join(sec.dir, "_repo", resolved)
        assets[resolved] = site
    if site is None:
        url = github_url(sec.repo, resolved, sec.src)
        return url + (qsep + query if query else "") + (sep + frag if frag else "")
    if html:
        # Raw HTML is not rewritten by MkDocs, and every page is served as
        # a folder (page/index.html), so HTML links get absolute site paths.
        if site.endswith(".md"):
            site = site[:-3]
            site = site[:-5] if site.endswith("index") else site + "/"
        url = "/" + site
    else:
        url = posixpath.relpath(site, posixpath.dirname(page_site))
    return url + (sep + frag if frag else "")


def rewrite(text: str, page_repo: str, page_site: str, sec: Section,
            assets: dict[str, str]) -> str:
    fix = lambda t, html=False: rewrite_target(t, page_repo, page_site, sec, assets, html)
    parts, last = [], 0
    for m in FENCE.finditer(text):
        parts.append(("text", text[last:m.start()]))
        parts.append(("code", m.group(0)))
        last = m.end()
    parts.append(("text", text[last:]))
    out = []
    for kind, chunk in parts:
        if kind == "text":
            chunk = MD_LINK.sub(lambda m: m.group(1) + fix(m.group(2)) + m.group(3), chunk)
            chunk = MD_REF.sub(lambda m: m.group(1) + fix(m.group(2)), chunk)
            chunk = HTML_ATTR.sub(lambda m: m.group(1) + m.group(2) + fix(m.group(3), True) + m.group(2), chunk)
        out.append(chunk)
    return "".join(out)


def website_lists(text: str) -> str:
    """Rewrite lists from GitHub's rules to those of Python-Markdown.

    GitHub nests what is indented to the text of an item (2 or 3 spaces).
    Python-Markdown needs 4 spaces per level, a blank line before a list that
    follows a paragraph, and a blank line between an item of several paragraphs
    and the next item. Without this, the later steps of a numbered list run
    into the paragraph before them.
    """
    out: list[str] = []
    stack: list[list] = []  # per open item: indent of its text, has a blank line inside
    fence = ""  # the open code fence
    for line in text.split("\n"):
        body = line.lstrip(" ")
        indent = len(line) - len(body)
        if not body:
            for level in stack:
                level[1] = True
            out.append(line)
            continue
        if fence:
            cut = min(indent, stack[-1][0]) if stack else 0
            out.append("    " * len(stack) + line[cut:])
            if body.startswith(fence) and not body.strip(fence[0] + " "):
                fence = ""
            continue
        blank = not out or not out[-1].strip()
        item = None if RULE_LINE.match(line) else LIST_ITEM.match(line)
        if item and indent - (stack[-1][0] if stack else 0) >= 4:
            item = None  # indented code
        opens = FENCE_LINE.match(line)
        in_list, several = bool(stack), False
        if blank or item or opens or body.startswith("#"):
            while stack and indent < stack[-1][0]:
                several = stack.pop()[1]
        base = stack[-1][0] if stack else 0
        if item:
            number = item[2][:-1]
            if not blank and not in_list and number and int(number) != 1:
                item = None  # GitHub too: only a 1 starts a list inside a paragraph
            elif not blank and (several or not in_list):
                out.append("")
        if item:
            out.append("    " * len(stack) + item[2] + " " + line[item.end():])
            stack.append([item.end(), False])
        else:
            out.append("    " * len(stack) + (line[base:] if indent >= base else body))
        if opens:
            fence = opens[1]
    return "\n".join(out)


def copy_section(sec: Section) -> None:
    assets: dict[str, str] = {}
    for page_repo, page_site in sec.pages.items():
        src = sec.src / page_repo
        dest = DOCS / page_site
        dest.parent.mkdir(parents=True, exist_ok=True)
        if src.suffix == ".md":
            text = src.read_text(encoding="utf-8")
            if page_repo == "README.md":
                text = BADGE_LINE.sub("", text)
            text = website_lists(rewrite(text, page_repo, page_site, sec, assets))
            dest.write_text(text, encoding="utf-8")
        else:
            shutil.copyfile(src, dest)
    for repo_path, site_path in assets.items():
        dest = DOCS / site_path
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(sec.src / repo_path, dest)


def translate_section(sec: Section) -> None:
    """German pages that live in this repository, next to the pulled English ones.

    translations/de/<section>/<repository path> becomes <site path>.de.md and is rewritten
    like the English page. Its front matter holds source_sha256, the hash of the
    English page it was translated from; a different hash prints a warning,
    because the translation is then behind its source.
    """
    assets: dict[str, str] = {}
    for page_repo, page_site in sec.pages.items():
        tr = TRANSLATIONS / "de" / sec.dir / page_repo
        if not (page_repo.endswith(".md") and tr.is_file()):
            continue
        text = tr.read_text(encoding="utf-8")
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        meta = yaml.safe_load(m.group(1)) if m else {}
        digest = hashlib.sha256((sec.src / page_repo).read_bytes()).hexdigest()
        if meta.get("source_sha256") != digest:
            print(f"::warning file=translations/de/{sec.dir}/{page_repo}::the English page changed "
                  f"since it was translated (source_sha256 {digest})", file=sys.stderr)
        text = website_lists(rewrite(text, page_repo, page_site, sec, assets))
        dest = DOCS / (page_site[:-3] + ".de.md")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding="utf-8")
        print(f"  de: {page_repo}")
    for repo_path, site_path in assets.items():
        dest = DOCS / site_path
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(sec.src / repo_path, dest)


def title_of(path: Path) -> str:
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return re.sub(r"`([^`]*)`", r"\1", line[2:]).strip()
    return path.stem.replace("-", " ").capitalize()


def expand_nav(items: list, base: str) -> list:
    out = []
    for item in items:
        if isinstance(item, dict):
            for title, value in item.items():
                if isinstance(value, list):
                    out.append({title: expand_nav(value, base)})
                else:
                    out.append({title: posixpath.join(base, value)})
        elif item.endswith("/*"):
            folder = DOCS / base / item[:-2]
            for f in sorted(folder.glob("*.md")):
                rel = f.relative_to(DOCS).as_posix()
                out.append({title_of(f): rel})
        else:
            rel = posixpath.join(base, item)
            out.append({title_of(DOCS / rel): rel})
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--local", action="append", default=[], metavar="NAME=PATH",
                    help="use a local checkout instead of cloning")
    args = ap.parse_args()
    local = {}
    for item in args.local:
        name, _, path = item.partition("=")
        local[name] = Path(path).resolve()

    spec = yaml.safe_load((ROOT / "sources.yml").read_text(encoding="utf-8"))
    sections = []
    for s in spec["sections"]:
        src = checkout(s["repo"], local) if s.get("repo") else None
        sec = Section(s, src)
        if src is not None:
            sec.collect(s["pages"])
            SITE_PAGES.update({(sec.repo.lower(), p): site for p, site in sec.pages.items()})
        sections.append(sec)

    # clean the generated folders, keep nothing stale
    for sec in sections:
        shutil.rmtree(DOCS / sec.dir, ignore_errors=True)
    for sec in sections:
        if sec.src is not None:
            copy_section(sec)
            translate_section(sec)
            print(f"{sec.name}: {len(sec.pages)} files from {sec.repo}")

    nav = [{"Home": "index.md"}, {"Quick start": "murmelcraft/quickstart.md"}, {"Agents": "agents/index.md"}]
    for sec in sections:
        nav.append({sec.name: expand_nav(sec.nav, sec.dir)})
    NAV_FILE.write_text(
        "# Generated by scripts/fetch_docs.py from sources.yml. Do not edit.\n"
        + yaml.safe_dump({"nav": nav}, sort_keys=False, allow_unicode=True),
        encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
