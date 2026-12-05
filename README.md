# Rosary Mysteries — the standalone site

A guided, image-led meditation through the twenty mysteries of the Rosary, to sit beside
**1582rheims.com** and link from its resources page under "Prayer and devotion".

**Status:** assets housed (20 images + data). Design not yet decided — see `CLAUDE-BRIEF.md`.

## What's here

- `public/images/mysteries/` — 20 public-domain paintings at 1600 px long edge, plus
  `MANIFEST.md` (artist, work, date, licence, source).
- `data/mysteries.json` — the four sets and 20 mysteries: title, Scripture, fruit, reflection,
  image path, credit, dimensions, orientation.
- `CLAUDE-BRIEF.md` — the design brief / prompt for exploring directions.

## The house pattern

Each free resource is its own repo under `3stepuk`, built static, deployed to GitHub Pages,
and linked from `1582rheims.com/resources.html`. This will live at
`https://3stepuk.github.io/rosary-mysteries/` (repo name to confirm).

## Notes

- Images live here (GitHub), not in the Obsidian vault.
- Public-domain art only; credits shown on the site.
- The existing "One Decade" rosary app (`3stepuk/Rosary.-`) is the praying companion —
  cross-link, don't duplicate.
