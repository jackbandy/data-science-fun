# CS 418 Workbook

A coil-bound class notebook (8.5x11). The print-shop estimate was quoted for 60 body pages; with four notes pages per week, a readings page per unit, and the references, the notebook runs 84 body pages (42 duplex sheets, plus the cover sheet), so ask the shop to re-quote before ordering.

The look follows the ethics course's
[`blue-line-notebook`](../../ethical-issues-in-computing-uic/blue-line-notebook),
with the CTA Orange Line standing in for the Blue Line: Big Shoulders type,
two full-bleed orange cover rules, and a route strip across every notes page
with the page's own station as the open dot. One station per course week,
Harold Washington Library (week 1) to Midway (week 15), same mapping as the
homepage schedule dots. Cover copy is set in `build_notebook.py`
(`DEFAULT_TITLE`, `DEFAULT_SUBTITLE`).

Layout (85 PDF pages = cover sheet + 84 body pages):

- Front cover (its back prints blank, per the shop's 4/0 cover sheet)
- Contents
- Per unit (4 units): unit cover, readings (by class day), guiding
  questions, a dot-grid parity page, four dot-grid notes pages per station
  (weeks 1-3, 4-7, 8-10, 11-15)
- Glossary (5 pages), from the course's "Sociotechnical Glossary for Data Science" mini book, each entry with its source
- References (2 pages): every reading once, then the glossary's works cited

## Lay-flat note spreads

The four notes pages per week are two same-week facing pairs in the bound
book, so any week opens flat under a camera. The cover sheet's back is
blank, the printed page numbers start at 1 on the body (the cover counts as
page 0 and carries no number), and margins mirror like a book, so LaTeX's
twoside margins and the outer-edge page numbers land on the correct physical
sides. If a later edit pushes a week's note block off its even start page,
the build detects it from the aux file and inserts a dot-grid parity page
automatically.

Build:

```
python3 build_notebook.py
```

Inputs, read every run:

- `QUESTIONS.md` — guiding questions drawn from the worksheet checkpoints, one flat `- question` list under each `## Unit N: Title`; every unit's list fits on one page.
- `GLOSSARY.md` — `## term` + definition text, ending in `[Source: ...]` where the mini book cites one; prints in two columns.
- `SOURCES.md` — `## Unit N: Title` sections, each one flat list of the chapters and sections assigned that unit (drawn from `../docs/_includes/schedule-topics.md`, deduplicated and grouped by work), then a `## Book home pages` list (`- *Title* <url>`), then a `## Glossary references` list (rendered from `../docs/ethics-in-data-science/references.bib` with pandoc citeproc, Chicago author-date). Each unit's list prints after its cover. The References section lists each work once: a book's chapters and sections fold into one entry (e.g. `Chs. 1–4, 6; §2.4`) linked to its home page, other readings keep their own link, then the glossary references.
- `../docs/_data/stations.yml` — Orange Line station for each course week.

Useful flags: `--pad-to N` (appends extra notes pages up to N body pages; the 4-per-week layout already exceeds the quoted 60, so this is off unless asked for), `--dot-size`, `--keep-tex`. Intermediates land in `_build/`; `workbook.pdf` is the whole book. For the shop, the build also uses `qpdf` to write `workbook-cover.pdf` (the cover sheet, printed one side) and `workbook-body.pdf` (the 84 duplex body pages); send those two, so the body never runs onto the cover's back and shifts every note spread by a page.

Unit titles, weeks-to-units mapping, and cover text are set in
`build_notebook.py` (`UNIT_WEEKS`).
