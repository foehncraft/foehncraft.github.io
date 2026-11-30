# foehncraft.github.io

Website and documentation of FoehnCraft, KoflCraft, MurmelCraft and Kraxn,
published at <https://foehncraft.github.io>.

## Build locally

```sh
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
mkdocs serve          # http://127.0.0.1:8000, reloads on every change
```

## Where things are

| Path | What |
|---|---|
| `docs/index.en.md`, `docs/index.de.md` | Landing page texts (front matter), English and German |
| `overrides/home.html` | Landing page template |
| `docs/assets/stylesheets/craft.css` | Theme: every colour and font is a variable at the top |
| `docs/assets/images/` | Logos, hero image, gallery images |
| `.github/workflows/pages.yml` | Builds on every PR, publishes on main, nightly and by hand |

A page `name.de.md` next to `name.md` is the German version; pages without
one fall back to English.
