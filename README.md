# foehncraft.github.io

Website and documentation of FoehnCraft, KoflCraft, MurmelCraft and Kraxn,
published at <https://foehncraft.github.io>.

## Build locally

```sh
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python scripts/fetch_docs.py   # pulls the tool docs from GitHub
mkdocs serve          # http://127.0.0.1:8000, reloads on every change
```

With the code repositories checked out next to this one, use them instead
of GitHub (handy while writing docs):

```sh
python scripts/fetch_docs.py --local Foehncraft=../Foehncraft \
    --local KoflCraft=../KoflCraft --local MurmelCraft=../MurmelCraft
```

## Where the tool docs come from

The pages under FoehnCraft, KoflCraft, MurmelCraft and Kraxn are not kept
here. They live in the `docs/` folder of each code repository and are
copied in at build time by `scripts/fetch_docs.py`, so a docs change there
shows up on the site with the next nightly build (or at once with
Actions ▸ Pages ▸ Run workflow). `sources.yml` says which pages are taken,
which stay internal (requirements, release notes for maintainers, pitfalls)
and how the sidebar is ordered. Each README becomes the tool's front page.
Links into the rest of a repository (source code, examples) point to GitHub.

## Where things are

| Path | What |
|---|---|
| `docs/index.en.md`, `docs/index.de.md` | Landing page texts (front matter), English and German |
| `overrides/home.html` | Landing page template |
| `docs/assets/stylesheets/craft.css` | Theme: every colour and font is a variable at the top |
| `docs/assets/images/` | Logos, hero image, gallery images |
| `sources.yml`, `scripts/fetch_docs.py` | Which tool docs are pulled in, and the script that does it |
| `.github/workflows/pages.yml` | Builds on every PR, publishes on main, nightly and by hand |

A page `name.de.md` next to `name.md` is the German version; pages without
one fall back to English.
