# CS 418 Workbook

A coil-bound class notebook (8.5x11). The print-shop estimate in
`estimate.pdf` was quoted for 60 body pages; at four notes pages per week
the notebook runs 72 body pages (36 duplex sheets plus the cover sheet), so
ask the shop to re-quote before ordering.

The look follows the ethics course's
[`blue-line-notebook`](../../ethical-issues-in-computing-uic/blue-line-notebook),
with the CTA Orange Line standing in for the Blue Line: Big Shoulders type,
two full-bleed orange cover rules, and a route strip across every notes page
with the page's own station as the open dot. One station per course week,
Harold Washington Library (week 1) to Midway (week 15), same mapping as the
homepage schedule dots. Cover copy is set in `build_notebook.py`
(`DEFAULT_TITLE`, `DEFAULT_SUBTITLE`).

Layout (73 PDF pages = cover sheet + 72 body pages):

- Front cover (its back prints blank, per the shop's 4/0 cover sheet)
- Contents
- Per unit (4 units): unit cover, guiding questions, four dot-grid notes
  pages per station (weeks 1-3, 4-7, 8-10, 11-15)
- Glossary (3 pages), from the course's "Sociotechnical Glossary for Data
  Science" mini book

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
- `GLOSSARY.md` — `## term` + definition text; prints in two columns.
- `../docs/_data/stations.yml` — Orange Line station for each course week.

Useful flags: `--pad-to N` (appends extra notes pages up to N body pages;
the 4-per-week layout already exceeds the quoted 60, so this is off unless
asked for), `--dot-size`, `--keep-tex`. Intermediates land in `_build/`;
`workbook.pdf` is the deliverable.

Unit titles, weeks-to-units mapping, and cover text are set in
`build_notebook.py` (`UNIT_WEEKS`).
