# CCG Case Studies

Bilingual (English / Arabic) case study library of the Cataleya Council for Governance.
Live site: https://ccg-global.github.io/CCG-Case-Studies/

## Features
- Search across titles, summaries, regions and keywords (English and Arabic)
- Category filters matching the CCG story categories
- One-click English / Arabic switch with full right-to-left layout
- Google Scholar citation tags on every Case Study

## Structure
- `index.html`: library page (generated)
- `case-files/<category>/`: one page per Case Study (generated)
- `assets/`: styles and the library script
- `tools/`: content (`cases.py`, `meta.py`) and the generator (`build.py`)
- `stories/`: notes on the source stories

## Categories
`governance`, `economics`, `geopolitics`, `history`, `law`, `philosophy`

## Adding a Case Study
1. Add the full Arabic text as `tools/ar/<ID>.html`.
2. Add an entry to `tools/cases.py` (next CCG-CS number) and its Arabic title, summary and region to `tools/meta.py`.
3. Run `python3 -I tools/build.py .` from the repository root.
4. Commit and push. GitHub Pages republishes automatically.

## Source stories
Case Studies CCG-CS-002 to 006 expand the "Case Study" slide of the Canva designs "CCG Stories - <Category>".


## Full Case Studies

Each topic has a short brief (`case-files/`) and a full Case Study (`case-studies/`).
Full Case Studies are written in `tools/long/<ID>.en.html` and `tools/long/<ID>.ar.html`
(10 parts: summary and key facts, timeline, actors, how it worked, results with a chart,
criticisms, comparison incl. a Gulf/Arab angle, lessons, discussion questions, references).
An optional `tools/long/<ID>.chart.json` is rendered as a bar chart at `<!--CHART-->`.
Every page has a "Download PDF" button with a branded print layout.

Sourcing rule: never cite Wikipedia. Use official and institutional sites, books, papers or interviews.
