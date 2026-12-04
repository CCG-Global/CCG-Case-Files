# CCG Case Files

Bilingual (English / Arabic) case study library of the Cataleya Council for Governance, published with GitHub Pages.

## Structure

- `index.html`: English library
- `ar/index.html`: Arabic library (right to left)
- `case-files/`: English Case Files
- `ar/case-files/`: Arabic Case Files
- `assets/style.css`: shared styles

## Adding a Case File

1. Copy an existing file in `case-files/` and rename it `ccg-cs-NNN-short-title.html`.
2. Update the title, `citation_*` tags, record table and body.
3. Add a card to `index.html` (and the Arabic version to `ar/index.html`).

## Publishing

Settings → Pages → Deploy from branch → `main` / root.

## Categories

Case Files are filed by the same categories as the Instagram highlights:
`governance`, `economics`, `geopolitics`, `history`, `law`, `ideas`, `thinkers`.
Path: `case-files/<category>/ccg-cs-NNN-short-title.html` (Arabic: `ar/case-files/<category>/...`).

## Story to Case File workflow

1. Each Instagram story's text (and image) is saved in `stories/YYYY-MM-DD-<category>-<slug>.md`.
2. Claude expands it into a full Case File (what happened, why, how it worked, results, lessons, sources),
   gives it the next CCG-CS number, files it under its category, and adds it to both library pages.
3. Facts are checked against sources before publishing.
