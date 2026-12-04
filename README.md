# CCG Case Files

Bilingual (English / Arabic) case study library of the Cataleya Council for Governance.
Live site: https://ccg-global.github.io/CCG-Case-Files/

## Features
- Search across titles, summaries, regions and keywords (English and Arabic)
- Category filters matching the CCG story categories
- One-click English / Arabic switch with full right-to-left layout
- Google Scholar citation tags on every Case File

## Structure
- `index.html`: library page (generated)
- `case-files/<category>/`: one page per Case File (generated)
- `assets/`: styles and the library script
- `tools/`: content (`cases.py`, `meta.py`) and the generator (`build.py`)
- `stories/`: notes on the source stories

## Categories
`governance`, `economics`, `geopolitics`, `history`, `law`, `philosophy`

## Adding a Case File
1. Add the full Arabic text as `tools/ar/<ID>.html`.
2. Add an entry to `tools/cases.py` (next CCG-CS number) and its Arabic title, summary and region to `tools/meta.py`.
3. Run `python3 -I tools/build.py .` from the repository root.
4. Commit and push. GitHub Pages republishes automatically.

## Source stories
Case Files CCG-CS-002 to 006 expand the "Case File" slide of the Canva designs "CCG Stories - <Category>".
