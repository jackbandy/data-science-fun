#!/usr/bin/env python3
"""
NOTICE: This file was substantially modified by an LLM-based coding system.

Builds the coil-bound CS 418 class notebook (an 8.5x11 print PDF):

  workbook.pdf   cover, contents, then one section per course unit
                 (unit cover, readings, guiding questions, four dot-grid
                 notes pages per station), then the glossary and references.

The four pages per station are two same-week facing pairs in the bound
book, so any week opens flat under a camera. The build keeps every note
block aligned to the sheet fronts: the cover sheet is printed separately
with a blank back, the cover is counted as page 0, and a build-time parity
check inserts a dot-grid page if an edit would push a week's note block off
the even page it needs.

At four pages per week, plus readings and references, the notebook runs
84 body pages (42 duplex sheets plus the cover sheet); the print estimate
in estimate.pdf was quoted for 60, so ask the shop to re-quote.

The look follows the ethics course's blue-line notebook, with the CTA Orange
Line standing in for the Blue Line: Big Shoulders type, full-bleed orange
cover rules (two on the front cover, one under each unit title), and a route
strip across every notes page with the page's own station as the open dot.
One station per course week, Harold Washington Library (week 1) to Midway
(week 15).

Content comes from these files:

  QUESTIONS.md   guiding questions, one flat list per unit
  GLOSSARY.md    glossary entries from the course mini book
  SOURCES.md     each unit's readings by chapter/section, then the glossary's
                 works cited; printed per unit and as the references
  ../docs/_data/stations.yml  Orange Line station for each course week

Requires: lualatex (fontspec, geometry, fancyhdr, tikz, xcolor, amsmath,
multicol) and the Big Shoulders font family installed on the system; qpdf
splits the cover and body into their own files for the print shop.
"""

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

# --------------------------------------------------------------------------
# Paths and filenames
# --------------------------------------------------------------------------

HERE = Path(__file__).resolve().parent
STATIONS_YML = HERE.parent / "docs" / "_data" / "stations.yml"
QUESTIONS_MD = HERE / "QUESTIONS.md"
GLOSSARY_MD = HERE / "GLOSSARY.md"
SOURCES_MD = HERE / "SOURCES.md"
BUILD_DIRNAME = "_build"
MAIN_STEM = "workbook"
MAIN_PDF = f"{MAIN_STEM}.pdf"
MAIN_TEX = f"{MAIN_STEM}.tex"
LOG_PATH = f"{MAIN_STEM}.log"
OUTPUT_PDF = MAIN_PDF
# What goes to the shop: the cover sheet (printed one side) and the duplex
# body as separate files, so the body cannot be run onto the cover's back.
COVER_PDF = f"{MAIN_STEM}-cover.pdf"
BODY_PDF = f"{MAIN_STEM}-body.pdf"
KEEP_SUFFIXES = (".tex", ".pdf")

# --------------------------------------------------------------------------
# Content
# --------------------------------------------------------------------------

DEFAULT_TITLE = "Introduction to Data Science"
DEFAULT_SUBTITLE = "CS 418 at UIC, Winter 2027"
COVER_STOPS_LINE = "Harold Washington Library to Midway"
COVER_NAME_LINE = "Name:"
# Printed under "Guiding questions" on every unit's questions page.
QUESTIONS_INTRO = ("A sample of the kinds of questions you will be able to "
                   "address if you pay attention during this unit.")

# Which course weeks belong to each unit. Unit titles and their guiding
# questions come from QUESTIONS.md.
UNIT_WEEKS = {
    1: [1, 2, 3],
    2: [4, 5, 6, 7],
    3: [8, 9, 10],
    4: [11, 12, 13, 14, 15],
}

NOTES_PAGES_PER_WEEK = 4

# --------------------------------------------------------------------------
# Page design
# --------------------------------------------------------------------------

CTA_ORANGE = "249,70,28"    # the route color; used ONLY for the cover rules,
                            # strip, and headings
DOT_GRAY = "0.62"           # xcolor gray level for the dot grid
RULE_GRAY = "0.55"          # xcolor gray level for every drawn line
HAIRLINE = "0.4pt"          # thickness of every drawn line

PAGE_W, PAGE_H = "8.5in", "11in"
# The coil eats the binding edge, so the inner margin is the generous one.
# The top margin holds the route strip; at 0.95in its station label sits about
# a third of an inch inside the sheet edge, clear of printer and trim limits.
MARGINS = "top=0.95in,bottom=0.5in,inner=0.8in,outer=0.5in"
HEAD_GEOMETRY = "headheight=38pt,headsep=12pt,footskip=12pt"

BODY_FONT = "Big Shoulders 18pt"
DISPLAY_FONT = "Big Shoulders 60pt"

# The grid: dots that divide the page into eight even rectangles, as in the
# blue-line notebook.
GRID_COLS = 2
GRID_ROWS = 4
DEFAULT_DOT_SIZE = "2pt"
DOT_OPACITY = "0.5"
DRAW_DOT_GRID = True

COVER_RULE_THICKNESS = "9pt"   # 12px site rule at 0.75pt/px

# Fixed slots for the cover, so the orange rules land at the same height on
# every cover page.
COVER_NAME_SLOT = "0.9in"
COVER_BAND_TOP = "1.83in"
COVER_TITLE_SLOT = "1.15in"
COVER_FOOT_GAP = "22pt"

# Route strip in the header: the whole Orange Line left to right, one dot per
# week; the page's own week is the only open dot, with its label set above the
# line and the page number below it.
STRIP_LINE_WIDTH = "1.1pt"
STRIP_DOT_RADIUS = "1.4pt"
STRIP_OPEN_RADIUS = "2.6pt"
STRIP_OPEN_WIDTH = "1.0pt"
STRIP_LABEL_GAP = "5pt"

NAMEBOX_WIDTH = "2.2in"
NAMEBOX_HEIGHT = "0.7in"
NAMEBOX_BORDER = HAIRLINE

# --------------------------------------------------------------------------
# LaTeX templates
# --------------------------------------------------------------------------

TEX_ESCAPES = {
    "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
    "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}", "\\": r"\textbackslash{}",
    # Curly quotes pass through as glyphs (Big Shoulders has them): their TeX
    # spellings `` and ` would read as `code` spans in texify.
    "–": "--", "—": "---", "×": r"$\times$", "·": "~",
}

PREAMBLE = r"""
\documentclass[10pt,twoside]{article}
\usepackage{fontspec}
\setsansfont{%(bodyfont)s}
\newfontfamily{\displayfont}{%(displayfont)s}
\renewcommand{\familydefault}{\sfdefault}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{xcolor}
\usepackage[paperwidth=%(pw)s,paperheight=%(ph)s,
            %(margins)s,%(head)s]{geometry}
\usepackage{fancyhdr}
\usepackage{multicol}
\usepackage{tikz}

\definecolor{ctaorange}{RGB}{%(orange)s}
\definecolor{dotgray}{gray}{%(dotgray)s}
\definecolor{rulegray}{gray}{%(rulegray)s}

\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt}
\setlength{\columnsep}{22pt}

%% Strip pages use the fancy style; pages that carry no route strip (contents,
%% glossary, extra notes) get plain: the page number alone, in the same spot
%% the strip pages put theirs, and no drawn rules in either style.
\fancypagestyle{plain}{%%
  \fancyhf{}%%
  \fancyhead[LE]{\footnotesize\bfseries\thepage}%%
  \fancyhead[RO]{\footnotesize\bfseries\thepage}%%
  \renewcommand{\headrulewidth}{0pt}}

\fancypagestyle{fancy}{%%
  \fancyhf{}%%
  %% The route strip, with the page number on the outer edge beneath it. The
  %% strip's orange line doubles as the header rule.
  \fancyhead[LE]{\headerline{l}}%%
  \fancyhead[RO]{\headerline{r}}%%
  \renewcommand{\headrulewidth}{0pt}%%
  \renewcommand{\footrulewidth}{0pt}}

%% Set only after plain is redefined above, so the contents page numbers like
%% every other page.
\pagestyle{plain}

%% The Orange Line itself, drawn across the top of every unit and notes page:
%% the route from Harold Washington Library (left) to Midway (right) with one
%% dot per stop. Every stop is a small solid dot except the page's own, which
%% is larger and open, with its label set directly above the line.
\newlength{\orstp}
\setlength{\orstp}{\dimexpr\textwidth/%(nlast)s\relax}
\newsavebox{\ordlabelbox}
\newlength{\ordlabelx}
\newcommand{\stopindex}{0}
\newcommand{\stopname}{}

\newcommand{\orangelinestrip}[2]{%%
  \sbox{\ordlabelbox}{\footnotesize\bfseries #2}%%
  \setlength{\ordlabelx}{\dimexpr #1\orstp-0.5\wd\ordlabelbox\relax}%%
  \ifdim\ordlabelx<0pt\relax\setlength{\ordlabelx}{0pt}\fi
  \ifdim\dimexpr\ordlabelx+\wd\ordlabelbox\relax>\textwidth\relax
    \setlength{\ordlabelx}{\dimexpr\textwidth-\wd\ordlabelbox\relax}\fi
  \begin{tikzpicture}[x=\orstp,y=1pt,baseline=0pt]
    \draw[ctaorange,line width=%(striplw)s] (0,0) -- (%(nlast)s,0);
    \foreach \oridx in {0,...,%(nlast)s}{%%
      \ifnum\oridx=#1\relax
        \fill[white] (\oridx,0) circle[radius=%(openr)s];
        \draw[ctaorange,line width=%(openw)s] (\oridx,0) circle[radius=%(openr)s];
      \else
        \fill[ctaorange] (\oridx,0) circle[radius=%(dotr)s];
      \fi}%%
    \node[anchor=south west,inner sep=0pt,
          xshift=\ordlabelx,yshift=%(labelgap)s]
          at (0,0) {\usebox{\ordlabelbox}};
  \end{tikzpicture}%%
}

%% Header for strip pages is configured in the fancy page style above.

\newcommand{\headerline}[1]{%%
  \parbox[b]{\textwidth}{%%
    \makebox[\textwidth][c]{\orangelinestrip{\stopindex}{\stopname}}\\[3pt]
    \makebox[\textwidth][#1]{\footnotesize\textbf{\thepage}}%%
  }%%
}

%% The book's one splash of CTA orange: a rule running the full width of the
%% paper, set in a zero-width box so it never counts as an overfull line.
\newcommand{\fullrule}[1]{%%
  \par\noindent\makebox[0pt][l]{%%
    \hspace*{-\dimexpr 1in+%%
      \ifodd\value{page}\oddsidemargin\else\evensidemargin\fi+\hoffset\relax}%%
    \textcolor{ctaorange}{\rule{\paperwidth}{#1}}}\par
}

%% Write-in box for the owner's name, anchored to the top-right corner.
\newcommand{\namebox}[1]{%%
  \par\noindent\hfill
  \fboxrule=%(nbborder)s\fboxsep=5pt
  \textcolor{rulegray}{\fbox{%%
    \parbox[t][%(nbheight)s][t]{%(nbwidth)s}{%%
      \scriptsize\textbf{#1}}}}\par
}

%% The grid: one dot at every corner of a %(gcols)s-by-%(grows)s division of
%% the text block.
\newif\ifdotgrid\dotgrid%(dotgrid)s
\newlength{\dotsize}\setlength{\dotsize}{%(dotsize)s}
\makeatletter
\newcommand{\dg@grid}{%%
  \begin{tikzpicture}[x=\dimexpr\textwidth/%(gcols)s\relax,
                      y=-\dimexpr\textheight/%(grows)s\relax,
                      baseline=0pt]
    \foreach \dg@c in {0,...,%(gcols)s}{%%
      \foreach \dg@r in {0,...,%(grows)s}{%%
        \fill[dotgray,opacity=%(dotopacity)s]
          (\dg@c,\dg@r) circle[radius=0.5\dotsize];}}%%
  \end{tikzpicture}%%
}
\newcommand{\padpage}{%%
  \thispagestyle{plain}%%
  \noindent\vbox to \textheight{%%
    \ifdotgrid\noindent\makebox[\textwidth][c]{\dg@grid}\fi
    \vss}%%
  \clearpage
}
\let\notepage\padpage

%% A notes page: set this page's stop on the strip, label it (the id, when
%% given, anchors a contents entry), then a full dot grid.
\newcommand{\notespage}[3]{%%
  \renewcommand{\stopindex}{#1}%%
  \renewcommand{\stopname}{#2}%%
  \ifx\relax#3\relax\else\label{pag:#3}\fi
  \noindent\vbox to \textheight{%%
    \ifdotgrid\noindent\makebox[\textwidth][c]{\dg@grid}\fi
    \vss}%%
  \clearpage
}
\makeatother

%% Check square for the guiding questions; you check it when you can draw or
%% explain the answer. It sits on the baseline and rises to about cap height.
\newcommand{\ckbox}{%%
  \tikz[baseline=0pt]%%
    {\draw[rulegray,line width=0.6pt] (0,0) rectangle (0.62em,0.62em);}}

%% One guiding question: the box hangs in the margin of its own indent, so
%% wrapped lines align with the first line's text.
\newlength{\qindent}\setlength{\qindent}{1.25em}
\newcommand{\qitem}[1]{%%
  \par{\interlinepenalty=10000 \noindent\hangindent=\qindent\hangafter=1
  \makebox[\qindent][l]{\ckbox}#1\par}\vspace{9pt}}

%% One glossary entry with a hanging indent.
\newcommand{\gentry}[2]{%%
  \noindent\hangafter=1\hangindent=1.4em{\bfseries #1}\enspace #2\par
  \vspace{7pt}}

%% One reading on a unit's readings page; a sub-item sits one indent in.
\newcommand{\ritem}[1]{%%
  \par{\noindent\hangindent=1.4em\hangafter=1 #1\par}\vspace{4pt}}
\newcommand{\rsubitem}[1]{%%
  \par{\noindent\leftskip=1.4em\hangindent=1.4em\hangafter=1 #1\par}%%
  \vspace{4pt}}

%% A class day's heading on a readings page; it keeps to its first reading.
\newcommand{\rday}[1]{%%
  \par\addvspace{8pt}\noindent{\bfseries #1}\par\nobreak\vspace{4pt}}

%% One entry in the references, with its link (if any) on a line of its own.
\newcommand{\refentry}[2]{%%
  \par{\noindent\hangindent=1.4em\hangafter=1 #1%%
  \ifx\relax#2\relax\else\\{\footnotesize #2}\fi\par}\vspace{6pt}}

%% The letter that opens a run of glossary entries. It keeps to the entry
%% below it rather than stranding at the foot of a column.
\newcommand{\gletter}[1]{%%
  \par\addvspace{8pt}\noindent{\displayfont\Large\bfseries #1}\par
  \nobreak\vspace{4pt}}

%% Front and unit covers share one object, with fixed slots so the orange
%% rules land at the same height everywhere. #4 may carry a contents label.
\newlength{\cvnameslot}\setlength{\cvnameslot}{%(cvnameslot)s}
\newlength{\cvbandtop}\setlength{\cvbandtop}{%(cvbandtop)s}
\newlength{\cvtitleslot}\setlength{\cvtitleslot}{%(cvtitleslot)s}
\newlength{\cvfootgap}\setlength{\cvfootgap}{%(cvfootgap)s}

%% The front cover bands its title between a rule above and a rule below;
%% unit covers carry the lower rule alone.
\newif\ifcovertoprule\covertopruletrue

\newcommand{\coverpage}[4]{%%
  \thispagestyle{empty}%%
  \vbox to \cvnameslot{#1\vss}%%
  \vskip\cvbandtop
  \ifcovertoprule\fullrule{%(coverrule)s}\fi
  \vbox to \cvtitleslot{\vss#2\vss}%%
  \fullrule{%(coverrule)s}%%
  \vskip\cvfootgap
  #3%%
  #4%%
  \vfill\null
  \clearpage
}

\begin{document}
%% The cover sheet is printed separately with a blank back, so the body's
%% first printed side is the second PDF page. Counting the cover as page 0
%% (unnumbered) makes the printed numbers equal the body-sheet collation and
%% puts LaTeX's twoside margins and outer-edge heads on the correct physical
%% sides of the coil book.
\setcounter{page}{0}
"""

FRONT_COVER = r"""\coverpage{\namebox{%(nameline)s}}{%%
\begin{center}
{\displayfont\Huge\bfseries %(title)s}\\[10pt]
%(subtitle)s\end{center}}{%%
\begin{center}
%(lines)s
\end{center}}{}"""

UNIT_COVER = r"""\covertoprulefalse
\coverpage{}{%%
\begin{center}
{\displayfont\Huge\bfseries %(title)s}\\[10pt]
%(subtitle)s\end{center}}{%%
\begin{center}
%(lines)s
\end{center}}{\label{pag:u%(n)d}}"""

COVER_SUBTITLE_TEMPLATE = "{\\large %s}\n"
COVER_LINE_TEMPLATE = "{\\normalsize %s}"
COVER_LINE_SEP = "\\\\[10pt]\n"

HEADING = r"{\displayfont\Huge\bfseries %s}\par\vspace{10pt}"

TOC_LINE = r"\noindent\textbf{%s}\ \dotfill\ \pageref{pag:%s}\par"
TOC_SUBL = r"\noindent\hspace{1.6em}{\small %s}\ \dotfill\ \pageref{pag:%s}\par"
# Row pitch that spreads the contents down to about the middle of the page.
TOC_ROW_GAP = r"\vspace{5pt}"
TOC_UNIT_GAP = r"\vspace{9pt}"

# Big Shoulders has no italic face, so emphasis sets in bold.
GLOSHEAD = (r"{\large From the course mini book, \textbf{Sociotechnical"
            r" Glossary for Data Science} (dodatascience.fun)}\par"
            r"\vspace{12pt}")

REFHEAD = (r"{\large Readings come from the course schedule"
           r" (dodatascience.fun/schedule.html); glossary references from the"
           r" course mini book.}\par\vspace{12pt}")
SUBHEAD = r"{\large\bfseries %s}\par\vspace{8pt}"

END_DOCUMENT = r"\end{document}"

LATEX_CMD = ["lualatex", "-interaction=nonstopmode", "-halt-on-error"]
LATEX_PASSES = 2
LOG_TAIL_CHARS = 4000


def tex_escape(s: str) -> str:
    return "".join(TEX_ESCAPES.get(c, c) for c in s)


OPEN_QUOTE_AFTER = r"(^|[\s(\[{“‘—–/-])"


def smart_quotes(s: str) -> str:
    """Straight quotes to curly ones. LuaTeX's TeX ligatures set every
    straight " as a closing quote, so an opening one would print backwards."""
    s = re.sub(OPEN_QUOTE_AFTER + '"', "\\1“", s).replace('"', "”")
    return re.sub(OPEN_QUOTE_AFTER + r"'(?=[A-Za-z])", "\\1‘", s)


def texify(s: str) -> str:
    """Convert one line of QUESTIONS.md/GLOSSARY.md to LaTeX. Links become
    plain text; *emphasis* and `code` are unwrapped; math spans pass raw."""
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    s = smart_quotes(s)
    parts = re.split(r"(\$[^$]*\$)", s)
    out = []
    for i, part in enumerate(parts):
        if i % 2:  # math span: raw
            out.append(part)
        else:
            part = tex_escape(part)
            part = re.sub(r"`([^`]+)`", r"\\texttt{\1}", part)
            part = re.sub(r"\*\*([^*]+)\*\*", r"\\textbf{\1}", part)
            part = re.sub(r"\*([^*]+)\*", r"\\textbf{\1}", part)
            out.append(part)
    return "".join(out)


AUTOLINK_RE = r"<(https?://[^>\s]+)>"
LINK_RE = r"\[([^\]]+)\]\(([^)]*)\)"
URL_BREAK_AFTER = "/.-_?=&#"


def tex_url(url: str) -> str:
    """A URL as plain text that may break after any of its separators."""
    return "".join(tex_escape(c) + (r"\allowbreak{}" if c in URL_BREAK_AFTER
                                    else "") for c in url)


def texify_ref(s: str) -> str:
    """texify, but <autolinks> stay as breakable URLs."""
    parts = re.split(AUTOLINK_RE, s)
    return "".join(tex_url(p) if i % 2 else texify(p)
                   for i, p in enumerate(parts))


def strip_autolinks(s: str) -> str:
    return re.sub(r",?\s*" + AUTOLINK_RE, "", s)


def load_sources(path: Path):
    """-> ({unit: [(day heading, [(item, [sub-items])])]}, {book: home page},
    [glossary refs]). SOURCES.md has `## Unit N: ...` sections of readings,
    optionally split into `### day` lists, then a `## Book home pages` list
    (`- *Title* <url>`), then a `## Glossary references` list. Readings
    before any `### day` go in a group with an empty heading."""
    units, homes, refs = {}, {}, []
    unit = day = None
    in_homes = False
    for raw in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"## Unit (\d+):", raw)
        if m:
            unit, day = int(m.group(1)), ("", [])
            units[unit] = [day]
            in_homes = False
            continue
        if raw.startswith("## "):
            unit = day = None
            in_homes = raw.strip() == "## Book home pages"
            continue
        m = re.match(r"### (.+)$", raw)
        if m and unit:
            day = (m.group(1).strip(), [])
            units[unit].append(day)
            continue
        m = re.match(r"(\s*)- (.+)$", raw)
        if not m:
            continue
        if in_homes:
            h = re.match(r"\*([^*]+)\*\s*" + AUTOLINK_RE, m.group(2).strip())
            if h:
                homes[h.group(1)] = h.group(2)
        elif unit is None:
            refs.append(m.group(2).strip())
        elif day and m.group(1) and day[1]:
            day[1][-1][1].append(m.group(2).strip())
        elif day:
            day[1].append((m.group(2).strip(), []))
    return units, homes, refs


BOOK_ITEM_RE = re.compile(r"\*([^*]+)\*(\s*\([^)]*\))?,\s*" + LINK_RE + r"(.*)$")


def number_runs(nums):
    """Sorted (1,), (2,), (3,), (6,) -> "1–3, 6"; dotted numbers run only
    within one chapter, and a run of two stays a pair."""
    nums, runs = sorted(set(nums)), []
    for n in nums:
        if runs and n[:-1] == runs[-1][-1][:-1] and n[-1] == runs[-1][-1][-1] + 1:
            runs[-1].append(n)
        else:
            runs.append([n])
    show = lambda n: ".".join(map(str, n))
    out = []
    for run in runs:
        if len(run) > 2:
            out.append(show(run[0]) + "–" + show(run[-1]))
        else:
            out += [show(n) for n in run]
    return ", ".join(out)


def book_parts(labels):
    """The parts of one book read in the course, compactly: chapters, then
    sections, then numbered videos/lectures, then anything unnumbered."""
    chs, secs, nums, names, videos = [], [], [], [], True
    for label, rest in labels:
        m = re.match(r"Chapter (\d+)\b", label)
        if m:
            chs.append((int(m.group(1)),))
            continue
        m = re.match(r"Section (\d+(?:\.\d+)+)\b", label)
        if m:
            secs.append(tuple(map(int, m.group(1).split("."))))
            continue
        m = re.match(r"(\d+(?:\.\d+)*):", label)
        if m:
            nums.append(tuple(map(int, m.group(1).split("."))))
            videos = videos and "(video" in rest
            continue
        names.append(label)
    out = []
    if chs:
        out.append(("Ch. " if len(chs) == 1 else "Chs. ") + number_runs(chs))
    if secs:
        out.append("§" + number_runs(secs))
    if nums:
        out.append(("videos " if videos else "") + number_runs(nums))
    return "; ".join(out + names)


def reading_list(units, homes):
    """Every work read once, in natural sort order. -> [(text, url)]. Chapters
    and sections of one book (`*Title*, [part](url)`) fold into a single
    entry linked to the book's home page; any other reading is its own
    entry, linked to its first link or ""."""
    seen, books = {}, {}
    for days in units.values():
        for _, items in days:
            for item, subs in items:
                flat = [item]
                head = item.split("[", 1)[0] if "](" in item else item + ", "
                flat += [head + sub for sub in subs]
                for text in flat:
                    b = BOOK_ITEM_RE.match(text)
                    if b:
                        title, qual, label, url, rest = b.groups()
                        book = books.setdefault(title, [qual or "", {}, []])
                        book[1].setdefault(label, rest)
                        book[2].append(url)
                        continue
                    m = re.search(LINK_RE, text)
                    url = m.group(2) if m else ""
                    seen.setdefault(url or text, (text, url))
    for title, (qual, labels, urls) in books.items():
        url = homes.get(title) or (urls[0] if len(set(urls)) == 1 else "")
        text = "*%s*%s: %s" % (title, qual, book_parts(labels.items()))
        seen[title] = (text, url)

    def key(entry):
        plain = re.sub(LINK_RE, r"\1", entry[0])
        plain = re.sub(r"[*\"“”]", "", plain).lower()
        return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", plain)]
    return sorted(seen.values(), key=key)


def split_source(desc: str):
    """A glossary definition and its trailing [Source: ...], if any."""
    m = re.match(r"(.*?)\s*(\[Source:[^\]]*\])$", desc)
    return (m.group(1), m.group(2)) if m else (desc, "")


def load_stations(path: Path):
    text = path.read_text(encoding="utf-8")
    stops = [(int(m.group(1)), m.group(2).strip().strip('"'))
             for m in re.finditer(r'^"(\d+)":\s*(.+)$', text, re.M)]
    stops.sort()
    names = [name for _, name in stops]
    if len(names) != 15 or names[0] != "Harold Washington Library":
        raise SystemExit(f"unexpected stations in {path}: {names}")
    return names


def load_questions(path: Path):
    """-> sorted [(unit_number, unit_title, [items])], every `- ` bullet
    under a `## Unit N: Title` heading, in order."""
    units = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        m = re.match(r"## Unit (\d+):\s*(.+)$", line)
        if m:
            units.append((int(m.group(1)), m.group(2).strip(), []))
            continue
        m = re.match(r"-\s+(.+)$", line)
        if m and units:
            units[-1][2].append(m.group(1).strip())
    return sorted(units)


def load_glossary(path: Path):
    entries = []
    linebuf = []
    for raw in path.read_text(encoding="utf-8").splitlines() + ["## "]:
        line = raw.strip()
        m = re.match(r"##\s+(.+)$", line)
        if m:
            if linebuf:
                term, *rest = linebuf
                entries.append((term.strip(), " ".join(rest).strip()))
            linebuf = [m.group(1)]
        elif line and linebuf:
            linebuf.append(line)
    return entries


def cover_foot_lines(lines):
    return COVER_LINE_SEP.join(COVER_LINE_TEMPLATE % tex_escape(line)
                               for line in lines)


def glossary_sections(glossary):
    """-> [(letter, [(term, description)])] with the entries under the letter
    they start with."""
    sections = []
    for term, desc in glossary:
        head = term.lstrip("$\\")[:1].upper()   # "$p$-value" files under P
        if not head.isalpha():
            head = "#"
        if not sections or sections[-1][0] != head:
            sections.append((head, []))
        sections[-1][1].append((term, desc))
    return sections


def build_tex(stations, units, glossary, sources, pads, spacers, dot_size):
    readings, homes, glossary_refs = sources
    nlast = len(stations) - 1
    out = [PREAMBLE % {
        "pw": PAGE_W, "ph": PAGE_H, "margins": MARGINS, "head": HEAD_GEOMETRY,
        "orange": CTA_ORANGE, "dotgray": DOT_GRAY, "rulegray": RULE_GRAY,
        "nlast": nlast, "striplw": STRIP_LINE_WIDTH, "dotr": STRIP_DOT_RADIUS,
        "openr": STRIP_OPEN_RADIUS, "openw": STRIP_OPEN_WIDTH,
        "labelgap": STRIP_LABEL_GAP,
        "dotgrid": "true" if DRAW_DOT_GRID else "false",
        "dotopacity": DOT_OPACITY, "bodyfont": BODY_FONT,
        "displayfont": DISPLAY_FONT, "gcols": GRID_COLS, "grows": GRID_ROWS,
        "dotsize": dot_size, "nbwidth": NAMEBOX_WIDTH,
        "nbheight": NAMEBOX_HEIGHT, "nbborder": NAMEBOX_BORDER,
        "coverrule": COVER_RULE_THICKNESS,
        "cvnameslot": COVER_NAME_SLOT, "cvbandtop": COVER_BAND_TOP,
        "cvtitleslot": COVER_TITLE_SLOT, "cvfootgap": COVER_FOOT_GAP}]

    # Front cover
    out.append(FRONT_COVER % {
        "title": tex_escape(DEFAULT_TITLE),
        "subtitle": COVER_SUBTITLE_TEMPLATE % tex_escape(DEFAULT_SUBTITLE),
        "lines": cover_foot_lines([COVER_STOPS_LINE]),
        "nameline": tex_escape(COVER_NAME_LINE)})

    # Contents entries
    toc = []
    for n, title, _ in units:
        weeks = UNIT_WEEKS[n]
        first, last = weeks[0] - 1, weeks[-1] - 1
        toc.append(("unit", f"Unit {n}: {title}", f"u{n}"))
        toc.append(("sub",
                    f"Weeks {weeks[0]}-{weeks[-1]}, "
                    f"{stations[first]} to {stations[last]}", f"u{n}"))
        if readings.get(n):
            toc.append(("sub", "Readings", f"u{n}r"))
        toc.append(("sub", "Guiding questions", f"u{n}q"))
        toc.append(("sub", "Notes", f"u{n}n"))
    toc.append(("unit", "Glossary", "gloss"))
    toc.append(("unit", "References", "refs"))
    if pads:
        toc.append(("unit", f"Extra notes ({pads} pages)", "pad"))

    out.append(HEADING % "Contents")
    rows = []
    for i, (kind, text, label) in enumerate(toc):
        if kind == "unit" and i:
            rows.append(TOC_UNIT_GAP)
        rows.append((TOC_LINE if kind == "unit" else TOC_SUBL)
                    % (tex_escape(text), label))
        rows.append(TOC_ROW_GAP)
    out.append("\n".join(rows))
    out.append(r"\clearpage")

    # Units: cover, readings, guiding questions, notes pages
    for n, title, questions in units:
        weeks = UNIT_WEEKS[n]
        first, last = weeks[0] - 1, weeks[-1] - 1
        out.append(r"\pagestyle{fancy}")
        out.append(UNIT_COVER % {
            "n": n, "title": tex_escape(title),
            "subtitle": COVER_SUBTITLE_TEMPLATE % tex_escape(
                "Unit %d (Weeks %d-%d)" % (n, weeks[0], weeks[-1])),
            "lines": cover_foot_lines(
                [f"{stations[first]} to {stations[last]}"])})
        out.append(r"\renewcommand{\stopindex}{%d}"
                   r"\renewcommand{\stopname}{%s}" % (first,
                       tex_escape(f"Week {weeks[0]}, {stations[first]}")))
        if readings.get(n):
            out.append(f"\\label{{pag:u{n}r}}")
            out.append(HEADING % ("Unit %d: %s" % (n, title)))
            cols = [r"{\large Readings}\par\vspace{10pt}"]
            for day, items in readings[n]:
                if day:
                    cols.append("\\rday{%s}" % texify(day))
                for item, subs in items:
                    cols.append("\\ritem{%s}" % texify(strip_autolinks(item)))
                    cols += ["\\rsubitem{%s}" % texify(strip_autolinks(sub))
                             for sub in subs]
            out.append(r"\begin{multicols}{2}\raggedcolumns\small" + "\n"
                       + "\n".join(cols) + "\n" + r"\end{multicols}")
            out.append(r"\clearpage")
        out.append(f"\\label{{pag:u{n}q}}")
        out.append(HEADING % ("Unit %d: %s" % (n, title)))
        cols = [r"{\large Guiding questions}\par\vspace{6pt}",
                r"{\small\itshape %s}\par\vspace{14pt}"
                % tex_escape(QUESTIONS_INTRO)]
        cols += ["\\qitem{%s}" % texify(q) for q in questions]
        out.append(r"\begin{multicols}{2}\raggedcolumns" + "\n"
                   + "\n".join(cols) + "\n" + r"\end{multicols}")
        out.append(r"\clearpage")
        # A parity page keeps every week's note block starting on an even
        # printed page, so the block opens as two same-week facing pairs.
        if n in spacers:
            out.append(r"\notepage")
        for j, w in enumerate(weeks):
            label = tex_escape(f"Week {w}, {stations[w - 1]}")
            for i in range(NOTES_PAGES_PER_WEEK):
                out.append("\\notespage{%d}{%s}{%s}"
                           % (w - 1, label,
                              f"u{n}n" if j == 0 and i == 0 else ""))

    # Glossary (plain header, two columns, flows across pages)
    out.append(r"\pagestyle{plain}")
    out.append(r"\label{pag:gloss}")
    out.append(HEADING % "Glossary")
    out.append(GLOSHEAD)
    out.append(r"\begin{multicols}{2}\raggedcolumns\normalsize")
    for head, entries in glossary_sections(glossary):
        out.append("\\gletter{%s}" % tex_escape(head))
        for t, d in entries:
            text, cite = split_source(d)
            text = texify(text)
            if cite:
                text += r" {\small %s}" % texify(cite)
            out.append("\\gentry{%s}{%s}" % (texify(t), text))
    out.append(r"\end{multicols}")
    out.append(r"\clearpage")

    # References (plain header, two columns): every reading once, then the
    # works the glossary cites.
    out.append(r"\label{pag:refs}")
    out.append(HEADING % "References")
    out.append(REFHEAD)
    out.append(r"\begin{multicols}{2}\raggedcolumns\small")
    out.append(SUBHEAD % "Readings")
    out += ["\\refentry{%s}{%s}" % (texify_ref(t), tex_url(u) if u else "")
            for t, u in reading_list(readings, homes)]
    out.append(r"\par\addvspace{10pt}")
    out.append(SUBHEAD % "Glossary references")
    out += ["\\refentry{%s}{}" % texify_ref(r) for r in glossary_refs]
    out.append(r"\end{multicols}")
    out.append(r"\clearpage")

    # Extra notes pages, padding to the print estimate
    if pads:
        out.append(r"\label{pag:pad}")
        out.append(r"\padpage")
        for _ in range(pads - 1):
            out.append(r"\padpage")

    out.append(END_DOCUMENT)
    return "\n".join(out)


ERR_LATEX = "lualatex failed on {name}"
PAGE_RE_LOG = r"Output written on .+ \((\d+) pages"

MSG_SUMMARY = ("{units} units, {stops} stations -> {pages} pages "
               "({spreads} same-week note spreads, {pads} extra-notes pages)")
MSG_OUTPUT = "   {path}"
MSG_PARITY = "   note spread parity ok: {starts}"
ERR_PARITY = ("note spread parity failed after correction: {starts}; "
              "edit QUESTIONS.md, delete _build, and rebuild")


def read_aux_notes_starts(build: Path):
    """First notes page of each unit, in printed page numbers, from the aux."""
    aux = build / f"{MAIN_STEM}.aux"
    if not aux.exists():
        return {}
    text = aux.read_text(encoding="utf-8", errors="ignore")
    starts = {}
    for m in re.finditer(r"\\newlabel\{pag:u(\d+)n\}\{\{\}\{(\d+)\}", text):
        starts.setdefault(int(m.group(1)), int(m.group(2)))
    return starts


def plan_spacers(starts, n_units):
    """Units that need a parity page so their note blocks start on an even
    printed page (a coil book's left-hand pages are the even ones). Spacers
    shift every later unit, so they are decided sequentially."""
    spacers, shift = set(), 0
    for n in sorted(starts):
        if n > n_units:
            continue
        if (starts[n] + shift) % 2 != 0:
            spacers.add(n)
            shift += 1
    return spacers


def run_latex(tex_path: Path):
    for _ in range(LATEX_PASSES):
        proc = subprocess.run(LATEX_CMD + [tex_path.name],
                              cwd=tex_path.parent, capture_output=True,
                              text=True)
        if proc.returncode != 0:
            sys.stderr.write(proc.stdout[-LOG_TAIL_CHARS:])
            raise SystemExit(ERR_LATEX.format(name=tex_path.name))


def count_pages(build: Path):
    m = re.search(PAGE_RE_LOG,
                  (build / LOG_PATH).read_text(encoding="utf-8",
                                               errors="ignore"))
    return int(m.group(1)) if m else 0


MSG_NO_QPDF = "   qpdf not found: skipped {cover} and {body}"


def split_for_print(pdf: Path):
    """Write the cover (PDF page 1) and the body (the rest) as their own
    files. -> the paths written."""
    outs = [pdf.parent / COVER_PDF, pdf.parent / BODY_PDF]
    qpdf = shutil.which("qpdf")
    if not qpdf:
        for out in outs:
            out.unlink(missing_ok=True)   # never leave a stale split behind
        print(MSG_NO_QPDF.format(cover=COVER_PDF, body=BODY_PDF))
        return []
    for out, pages in zip(outs, ("1", "2-z")):
        subprocess.run([qpdf, str(pdf), "--pages", ".", pages, "--", str(out)],
                       check=True)
    return outs


def write_tex(path: Path, stations, units, glossary, sources, pads, spacers,
              dot_size):
    path.write_text(build_tex(stations, units, glossary, sources, pads,
                              spacers, dot_size),
                    encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--pad-to", type=int, default=60,
                    help="pad the back with extra notes pages up to N body "
                         "pages; 0 disables (default 60 matches the current "
                         "print estimate, which 4 pages/week exceeds)")
    ap.add_argument("--keep-tex", action="store_true",
                    help="leave the intermediate build files in place")
    ap.add_argument("--dot-size", default=DEFAULT_DOT_SIZE,
                    help="diameter of each grid dot")
    args = ap.parse_args()

    stations = load_stations(STATIONS_YML)
    units = load_questions(QUESTIONS_MD)
    glossary = load_glossary(GLOSSARY_MD)
    sources = load_sources(SOURCES_MD)

    build = HERE / BUILD_DIRNAME
    build.mkdir(parents=True, exist_ok=True)

    # Pass 1: one compile to measure the page count and each unit's first
    # notes page, before any pads or parity pages.
    tex = build / MAIN_TEX
    write_tex(tex, stations, units, glossary, sources, pads=0,
              spacers=frozenset(),
              dot_size=args.dot_size)
    subprocess.run(LATEX_CMD + [tex.name], cwd=build,
                   capture_output=True, text=True)
    starts = read_aux_notes_starts(build)
    missing = [n for n, _, _ in units if n not in starts]
    if missing:
        raise SystemExit(f"could not locate notes pages for units {missing}; "
                         "is the first lualatex pass failing? run with "
                         "--keep-tex and check _build/workbook.log")
    spacers = plan_spacers(starts, len(units))

    total = count_pages(build) + len(spacers)
    pads = max(0, args.pad_to - total) if args.pad_to else 0

    # Pass 2: with parity pages and pads; two full passes so every contents
    # ref resolves. (Spacer and pad pages only go after earlier content, so
    # earlier page numbers do not shift.)
    write_tex(tex, stations, units, glossary, sources, pads=pads,
              spacers=spacers,
              dot_size=args.dot_size)
    run_latex(tex)
    total = count_pages(build)

    starts = read_aux_notes_starts(build)
    bad = {n: s for n, s in starts.items() if s % 2}
    if bad:
        raise SystemExit(ERR_PARITY.format(starts=bad))

    shutil.copy(build / MAIN_PDF, HERE / OUTPUT_PDF)
    split = split_for_print(HERE / OUTPUT_PDF)
    if not args.keep_tex:
        for f in build.iterdir():
            if f.suffix not in KEEP_SUFFIXES:
                f.unlink()

    print(MSG_SUMMARY.format(units=len(units), stops=len(stations),
                             pages=total, spreads=15 * 2, pads=pads))
    print(MSG_PARITY.format(starts=dict(sorted(starts.items()))))
    for path in [HERE / OUTPUT_PDF] + split:
        print(MSG_OUTPUT.format(path=path))


if __name__ == "__main__":
    main()
