# NOTICE: LLM-generated prototype (Claude Code). Paths updated by Codex. Pending human review.
"""Build a 33-page prototype of "The ABCs of Data Science" in the Binary look.

Format follows Lulu's square hardcover templates:
  * interior: 8.5 x 8.5 in trim, pages built at 8.75 x 8.75 in (0.125 in bleed)
    to match lulu-square-interior-template.pdf; text kept 0.5 in inside trim.
  * cover: hardcover casewrap, 19 x 10.25 in,
    33 pages, 0.25 in spine, 0.625 in wrap, 8.75 x 9 in boards.

Page text comes from abcs-book-draft2.md and further-reading.md.
Front and back matter live in abcs-book-matter.md.

Each letter is drawn with 1s (slightly darker than the 0s) tracing the
hand-drawn letters in letters/, fitting between the top of the
page and the text card. A plate page after "How to read" shows all 26
original drawings; the colophon carries the letters credit.

Requires Python 3, rsvg-convert, qpdf and the Menlo font.

    python3 build_book.py  ->  abcs-interior.pdf   (33 pages, for Lulu)
                               abcs-cover.pdf      (wrap, for Lulu)
                               abcs-book-preview.pdf (front + 33 pages + back)
"""
import base64
import re
import struct
import subprocess
import tempfile
import zlib
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
DRAFT = HERE / "abcs-book-draft2.md"
READING = HERE / "further-reading.md"
MATTER = HERE / "abcs-book-matter.md"  # all frontmatter/backmatter
HANDS = HERE / "letters"              # hand-drawn letters, 512x512 RGBA PNGs

PT = 72
S = 630                 # interior page incl. bleed (8.75 in)
SAFE = 9 + 36           # bleed + 0.5 in safety
FONT = "Menlo"
CW = 0.602              # Menlo advance width, em
INK, ZERO, ONE, MUTED = "#111", "#c9c9c9", "#262626", "#777"   # ONE: the 1s, halfway from black to #4d4d4d it replaced

# CTA line colors, red -> purple, from the seat shuffler at doethics.fun/chairs
CTA = ["#c60c30", "#e06000", "#dcc800", "#009b3a", "#00a1de", "#522398"]

def _lum(h):
    def lin(u):
        u /= 255
        return u / 12.92 if u <= 0.04045 else ((u + 0.055) / 1.055) ** 2.4
    r, g, b = (int(h[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)

def darken_to(h, min_contrast):
    """Darken h toward black until it reads against white at min_contrast: 1.
    The shuffler puts dark text on its yellow/blue; same idea for text here."""
    r, g, b = (int(h[i:i + 2], 16) for i in (1, 3, 5))
    while 1.05 / (_lum(f"#{r:02x}{g:02x}{b:02x}") + 0.05) < min_contrast and r + g + b:
        r, g, b = round(r * 0.92), round(g * 0.92), round(b * 0.92)
    return f"#{r:02x}{g:02x}{b:02x}"

CTA_TEXT = [darken_to(c, 4.5) for c in CTA]   # card text: small sizes need the darker pairings

# cover wrap (from cover_template.pdf)
CW_W, CW_H = 19 * PT, 10.25 * PT
WRAP = 0.625 * PT
BOARD_W, BOARD_H = 8.75 * PT, 9 * PT
SPINE = 0.25 * PT
BACK_X = WRAP
SPINE_X = WRAP + BOARD_W
FRONT_X = SPINE_X + SPINE
BOARD_Y = WRAP


# ---------------------------------------------------------------- text ----
def load_letters():
    out = {}
    for ln in DRAFT.read_text().splitlines():
        m = re.match(r"^([A-Z]) is for ", ln)
        if m and m.group(1) not in out:
            out[m.group(1)] = ln.strip()
    missing = [c for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" if c not in out]
    assert not missing, f"no draft line for {missing}"
    return out


def split_head(sentence):
    """'A is for anyone, because ...' -> ('A is for anyone,', 'because ...')."""
    m = re.match(r"^(.*?[.,:!])\s+(.*)$", sentence)
    return (m.group(1), m.group(2)) if m else (sentence, "")


def load_reading():
    """further-reading.md -> [(heading, [entry, ...]), ...] as plain text."""
    sections, cur = [], None
    for ln in READING.read_text().splitlines():
        if ln.startswith("## "):
            cur = (ln[3:].strip(), [])
            sections.append(cur)
        elif ln.startswith("- ") and cur:
            t = re.sub(r"\*\*?([^*]+)\*\*?", r"\1", ln[2:])
            t = re.sub(r"<([^>]+)>", r"\1", t)
            cur[1].append(t.strip())
    return sections


def load_matter():
    """abcs-book-matter.md: '# Heading' blocks -> {heading.lower(): (heading, [lines])}."""
    secs, cur = {}, None
    for ln in MATTER.read_text().splitlines():
        if ln.startswith("# "):
            key = ln[2:].strip().lower()
            assert key not in secs, f"duplicate matter block: {key}"
            cur = key
            secs[cur] = (ln[2:].strip(), [])
        elif cur and ln.strip() and not ln.lstrip().startswith("<!--"):
            secs[cur][1].append(ln.strip())
    missing = {"title", "author", "dedication", "how to read this book", "the letters",
               "every letter as a byte", "colophon", "further reading"} - set(secs)
    assert not missing, f"matter blocks missing: {missing}"
    return secs


def wrap(text, n):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > n:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}" if cur else w
    if cur:
        lines.append(cur)
    return lines


def chars_for(width, size):
    return int(width / (CW * size))


def text_block(x, y, lines, size, lh, attrs=""):
    spans = "".join(
        f'<tspan x="{x}" dy="{0 if i == 0 else lh}">{escape(t)}</tspan>'
        for i, t in enumerate(lines))
    return f'<text x="{x}" y="{y}" font-size="{size}" font-family="{FONT}" {attrs}>{spans}</text>'


def byte(ch):
    return f"{ord(ch):08b}"


def word_line(x, y, text, size, palette, start=0, attrs=""):
    """One baseline of text, each word in the next rainbow color. Menlo is
    monospace, so per-word x positions are exact: len(word) chars + one space."""
    out, cx = [], x
    for i, word in enumerate(text.split(" ")):
        fill = palette[(start + i) % len(palette)]
        out.append(f'<text x="{cx:.2f}" y="{y}" font-family="{FONT}" font-size="{size}" '
                   f'fill="{fill}" {attrs}>{escape(word)}</text>')
        cx += (len(word) + 1) * CW * size
    return "".join(out)


def char_line(label, y, right_x, size, palette, keep, keep_fill):
    """Right-aligned label, one <text> per char; chars matching `keep` stay gray."""
    x0 = right_x - len(label) * CW * size
    return "".join(
        f'<text x="{x0 + i * CW * size:.2f}" y="{y}" font-family="{FONT}" font-size="{size}" '
        f'fill="{keep_fill if ch == keep else palette[i % len(palette)]}">{escape(ch)}</text>'
        for i, ch in enumerate(label))


# ------------------------------------------------------- letter masks ----
def _png_rows(path):
    """RGBA8 PNG -> (w, h, list of unfiltered RGBA row bytearrays)."""
    data = Path(path).read_bytes()
    pos, idat, w, h = 8, b"", None, None
    while pos < len(data):
        ln, typ = struct.unpack(">I4s", data[pos:pos + 8])
        chunk = data[pos + 8:pos + 8 + ln]
        if typ == b"IHDR":
            w, h, depth, ctype = struct.unpack(">IIBB", chunk[:10])
            assert depth == 8 and ctype == 6, "expect RGBA8"
        elif typ == b"IDAT":
            idat += chunk
        pos += 12 + ln
    raw, bpp, stride = zlib.decompress(idat), 4, w * 4
    rows, prev, i = [], bytearray(stride), 0
    for _ in range(h):
        f = raw[i]; line = bytearray(raw[i + 1:i + 1 + stride]); i += 1 + stride
        for x in range(stride):
            a = line[x - bpp] if x >= bpp else 0
            b = prev[x]
            c = prev[x - bpp] if x >= bpp else 0
            if f == 1: line[x] = (line[x] + a) & 255
            elif f == 2: line[x] = (line[x] + b) & 255
            elif f == 3: line[x] = (line[x] + (a + b) // 2) & 255
            elif f == 4:
                p = a + b - c; pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pr = a if pa <= pb and pa <= pc else (b if pb <= pc else c)
                line[x] = (line[x] + pr) & 255
        rows.append(line)
        prev = line
    return w, h, rows


def png_alpha(path):
    """-> (w, h, rows of alpha 0..1)."""
    w, h, rows = _png_rows(path)
    return w, h, [[row[x * 4 + 3] / 255 for x in range(w)] for row in rows]


def write_png_rgba(w, h, rows):
    """Encode row bytearrays (RGBA, one bytearray per row) as a PNG."""
    def chunk(typ, d):
        c = typ + d
        return struct.pack(">I", len(d)) + c + struct.pack(">I", zlib.crc32(c))
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)
    raw = b"".join(b"\x00" + bytes(row) for row in rows)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b""))


_URIS = {}


def data_uri(ch):
    """Hand-drawn letter cropped to its ink box, embedded as a PNG data URI."""
    if ch not in _URIS:
        w, h, rows = _png_rows(HANDS / f"{ch}.png")
        xs = [x for x in range(w) if any(row[x * 4 + 3] > 5 for row in rows)]
        ys = [y for y, row in enumerate(rows) if any(a > 5 for a in row[3::4])]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        cropped = [row[x0 * 4:(x1 + 1) * 4] for row in rows[y0:y1 + 1]]
        png = write_png_rgba(x1 - x0 + 1, y1 - y0 + 1, cropped)
        _URIS[ch] = "data:image/png;base64," + base64.b64encode(png).decode()
    return _URIS[ch]


T = 0.4      # alpha treated as the ink of a hand-drawn stroke


def crop(rows):
    """Bool ink grid cropped to its bounding box."""
    ys = [y for y, r in enumerate(rows) if any(a > T for a in r)]
    xs = [x for x in range(len(rows[0])) if any(r[x] > T for r in rows)]
    return [[a > T for a in rows[y][min(xs):max(xs) + 1]]
            for y in range(min(ys), max(ys) + 1)]


def _lerp2(g, u, v):
    """Bilinear sample of a bool grid at (u, v) in 0..1."""
    h, w = len(g), len(g[0])
    x, y = u * (w - 1), v * (h - 1)
    x0, y0 = int(x), int(y)
    fx, fy = x - x0, y - y0
    x1, y1 = min(x0 + 1, w - 1), min(y0 + 1, h - 1)
    a = ((g[y0][x0] * (1 - fx) + g[y0][x1] * fx) * (1 - fy)
         + (g[y1][x0] * (1 - fx) + g[y1][x1] * fx) * fy)
    return a > T


def scale(g, nw, nh):
    return [[_lerp2(g, i / (nw - 1), j / (nh - 1)) for i in range(nw)] for j in range(nh)]


class HandMask:
    """Ink mask of one or more hand-drawn letters from letters/,
    cropped to the bounding box; multi-letter strings are laid out side by
    side, each scaled to the tallest letter's height."""

    def __init__(self, text):
        gs = [crop(png_alpha(HANDS / f"{ch}.png")[2]) for ch in text]
        H = max(len(g) for g in gs)
        gap = [False] * max(1, round(H * 0.16))
        if len(gs) > 1:
            gs = [scale(g, max(1, round(len(g[0]) * H / len(g))), H) for g in gs]
        rows = []
        for y in range(len(gs[0])):
            row = []
            for i, g in enumerate(gs):
                if i:
                    row += gap
                row += g[y]
            rows.append(row)
        self.px = rows
        self.H, self.W = len(rows), len(rows[0])
        self.aspect = self.W / self.H

    def fit(self, cx, cy, h, max_w=None):
        """Place mask with height h (shrunk to max_w if needed) centred at (cx, cy)."""
        w = h * self.aspect
        if max_w and w > max_w:
            w, h = max_w, max_w / self.aspect
        left, top = cx - w / 2, cy - h / 2

        def inside(x, y):
            u, v = (x - left) / w, (y - top) / h
            if not (0 <= u <= 1 and 0 <= v <= 1):
                return False
            return _lerp2(self.px, u, v)
        return inside


_HANDS = {}


def hand(text):
    if text not in _HANDS:
        _HANDS[text] = HandMask(text)
    return _HANDS[text]


# ------------------------------------------------------------ drawing ----
def svg(body, w=S, h=S, view=None, bg="#fff"):
    vb = view or (0, 0, w, h)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{vb[2]}pt" height="{vb[3]}pt" '
            f'viewBox="{" ".join(str(v) for v in vb)}"><rect x="0" y="0" width="{w}" height="{h}" '
            f'fill="{bg}"/>{body}</svg>')


def bit_grid(w, h, inside, k=1.0, rainbow=False):
    """Field of 0s across (w, h); 1s wherever inside(x, y) is true. Each cell
    is supersampled at 4 points so thin strokes trace without gaps. k scales.
    rainbow colors the 1s with the CTA palette; 0s always stay ZERO."""
    cw, rh, fs = 12 * k, 15 * k, 13 * k
    cols, rows = int(w // cw), int(h // rh) + 1
    ox = (w - cols * cw) / 2
    ones, zeros = [], []
    for c in range(cols):
        for r in range(rows):
            x, y = ox + c * cw, r * rh + 12 * k
            inside_cell = any(inside(x + dx, y + dy)
                              for dx in (cw * 0.25, cw * 0.66)
                              for dy in (-7 * k, -3 * k))
            (ones if inside_cell else zeros).append((x, y))
    def run(cells, ch):
        return "".join(f'<tspan x="{x:.1f}" y="{y:.1f}">{ch}</tspan>' for x, y in cells)
    # rainbow: 1s band through CTA colors left-to-right across the ink's extent
    if rainbow and ones:
        c_lo, c_hi = min(x for x, _ in ones), max(x for x, _ in ones)
        buckets = [[] for _ in CTA]
        for x, y in ones:
            buckets[min(5, int((x - c_lo) / max(c_hi - c_lo, 1e-9) * 6))].append((x, y))
        one_runs = [f'<text fill="{CTA[i]}" font-weight="bold">{run(b, "1")}</text>'
                    for i, b in enumerate(buckets) if b]
    else:
        one_runs = [f'<text fill="{ONE}">{run(ones, "1")}</text>']
    return (f'<g font-family="{FONT}" font-size="{fs:.1f}">'
            f'<text fill="{ZERO}">{run(zeros, "0")}</text>{"".join(one_runs)}</g>')


def card(x, y, w, h, stroke=INK):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="{stroke}" stroke-width="1.5"/>'


def letter_page(L, sentence, rainbow=False):
    head, body = split_head(sentence)
    pad, inner = 18, S - 2 * SAFE - 36
    hsize = min(26, inner / (CW * len(head)))
    bsize, blh = 15, 21
    blines = wrap(body, chars_for(inner, bsize)) if body else []
    card_h = pad + hsize + (12 + bsize + blh * (len(blines) - 1) if blines else 0) + 30 + pad
    card_y = S - SAFE - card_h
    gap = 28               # keep the lowest 1s clear of the card's top edge
    inside = hand(L).fit(S / 2, (SAFE + card_y - gap) / 2, card_y - SAFE - gap, S - 18)
    defs = ""
    stroke = INK
    if rainbow:
        stroke = "url(#rbg)"
        stops = "".join(f'<stop offset="{i / 5:.2f}" stop-color="{c}"/>' for i, c in enumerate(CTA))
        defs = f'<defs><linearGradient id="rbg" x1="0" y1="0" x2="1" y2="0">{stops}</linearGradient></defs>'
    o = [defs, bit_grid(S, S, inside, k=0.6, rainbow=rainbow),
         card(SAFE, card_y, S - 2 * SAFE, card_h, stroke=stroke)]
    y = card_y + pad + hsize
    if rainbow:
        o.append(word_line(SAFE + pad, y, head, round(hsize, 1), CTA_TEXT, attrs='font-weight="bold"'))
    else:
        o.append(text_block(SAFE + pad, y, [head], round(hsize, 1), 0, f'font-weight="bold" fill="{INK}"'))
    wi = 0                 # running word index, so the rainbow continues line to line
    if blines:
        y += 12 + bsize
        if rainbow:
            for i, ln in enumerate(blines):
                o.append(word_line(SAFE + pad, y + i * blh, ln, bsize, CTA_TEXT, start=wi))
                wi += len(ln.split())
        else:
            o.append(text_block(SAFE + pad, y, blines, bsize, blh, 'fill="#222"'))
        y += blh * (len(blines) - 1)
    label = f"{L} = {byte(L)}"
    if rainbow:
        o.append(char_line(label, card_y + card_h - pad, S - SAFE - pad, 13, CTA_TEXT, "0", MUTED))
    else:
        o.append(f'<text x="{S-SAFE-pad}" y="{card_y+card_h-pad}" text-anchor="end" font-family="{FONT}" '
                 f'font-size="13" fill="{MUTED}">{L} = {byte(L)}</text>')
    return svg("".join(o))


def band(label, h=63):
    """Top-of-page strip: the page heading spelled out in ASCII bytes."""
    bits = " ".join(byte(c) for c in label)
    n = chars_for(S, 9) + 1
    line = (bits + "   ") * (n // len(bits) + 2)
    rows = [line[(i * 11) % (len(bits) + 3):][:n] for i in range(int(h // 11))]
    return text_block(0, 11, rows, 9, 11, f'fill="{ZERO}"')


def text_page(label, blocks):
    """blocks: list of (kind, text) with kind in h1, h2, p, li, small."""
    style = {"h1": (24, 32, "bold", INK, 14), "h2": (13, 18, "bold", INK, 8),
             "p": (13, 19, "normal", "#222", 12), "li": (10, 14, "normal", "#222", 7),
             "small": (9, 13, "normal", MUTED, 6)}
    o, y, inner = [band(label)], SAFE + 60, S - 2 * SAFE
    for kind, text in blocks:
        size, lh, wt, col, gap = style[kind]
        lines = wrap(text, chars_for(inner - (14 if kind == "li" else 0), size))
        x = SAFE + (14 if kind == "li" else 0)
        if kind == "li":
            o.append(text_block(SAFE, y, ["•"], size, 0, f'fill="{col}"'))
        o.append(text_block(x, y, lines, size, lh, f'font-weight="{wt}" fill="{col}"'))
        y += lh * (len(lines) - 1) + lh + gap
    assert y - lh - gap < S - SAFE, f"{label}: text runs past the safe area"
    return svg("".join(o))


def title_page(matter):
    inside = hand("ABC").fit(S / 2, 205, 235, S - 2 * SAFE)
    o = [bit_grid(S, S, inside, k=0.6), card(SAFE, 400, S - 2 * SAFE, S - SAFE - 400)]
    o.append(text_block(SAFE + 18, 450, matter["title"][1], 34, 42, f'font-weight="bold" fill="{INK}"'))
    o.append(text_block(SAFE + 18, 540, [" ".join(byte(c) for c in "ABC")], 13, 0, f'fill="{MUTED}"'))
    return svg("".join(o))


def ascii_table_page(matter):
    o = [band("ABC")]
    o.append(text_block(SAFE, SAFE + 60, [matter["every letter as a byte"][0]],
                        20, 0, f'font-weight="bold" fill="{INK}"'))
    for i, ch in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
        col, row = divmod(i, 13)
        x, y = SAFE + col * 280, SAFE + 110 + row * 32
        o.append(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="22" font-weight="bold" fill="{INK}">{ch}</text>'
                 f'<text x="{x+34}" y="{y}" font-family="{FONT}" font-size="22" fill="{MUTED}">'
                 f'{escape(byte(ch)[:3])}<tspan fill="{INK}" font-weight="bold">{byte(ch)[3:]}</tspan></text>'
                 f'<text x="{x+190}" y="{y}" font-family="{FONT}" font-size="13" fill="{MUTED}">= {ord(ch)}</text>')
    o.append(text_block(SAFE, SAFE + 110 + 13 * 32 + 8, wrap(
        matter["every letter as a byte"][1][0], chars_for(S - 2 * SAFE, 12)),
        12, 17, f'fill="#222"'))
    return svg("".join(o))


def letters_plate_page(matter):
    """All 26 hand-drawn originals, embedded from letters/, with labels."""
    heading, paras = matter["the letters"]
    o = [band(heading)]
    o.append(text_block(SAFE, SAFE + 64, [heading], 20, 0, f'font-weight="bold" fill="{INK}"'))
    y = SAFE + 96
    for para in paras:
        lines = wrap(para, chars_for(S - 2 * SAFE, 12))
        o.append(text_block(SAFE, y, lines, 12, 17, f'fill="#222"'))
        y += 17 * len(lines) + 8
    y += 26
    gh = 58
    for row in ("ABCDEF", "GHIJKLM", "NOPQRST", "UVWXYZ"):
        pitch = (S - 2 * SAFE) / len(row)
        for i, ch in enumerate(row):
            cx = S / 2 + (i - (len(row) - 1) / 2) * pitch
            gw = min(gh * hand(ch).aspect, pitch - 8)
            gy = gw / hand(ch).aspect
            o.append(f'<image x="{cx - gw / 2:.1f}" y="{y:.1f}" width="{gw:.1f}" height="{gy:.1f}" '
                     f'xlink:href="{data_uri(ch)}"/>')
        y += gh + 38
    assert y - (gh + 38) + gh < S - SAFE, "letter plate overflows"
    return svg("".join(o))


def colophon_page(matter):
    """Colophon verso: dedication centred, colophon anchored at the bottom."""
    heading, lines = matter["colophon"]
    smalls = [t for line in lines[1:] for t in wrap(line, chars_for(S - 2 * SAFE, 9))]
    o = [band("colophon")]
    o.append(f'<text x="{S/2}" y="{S*0.44:.0f}" text-anchor="middle" font-family="{FONT}" '
             f'font-size="18" fill="{INK}">{escape(matter["dedication"][1][0])}</text>')
    y = S - SAFE - 19 * len(smalls) - 21
    o.append(text_block(SAFE, y, [lines[0]], 13, 18, f'font-weight="bold" fill="{INK}"'))
    for i, t in enumerate(smalls):
        y += 25 if i == 0 else 19
        o.append(text_block(SAFE, y, [t], 9, 13, f'fill="{MUTED}"'))
    assert y < S - SAFE, "colophon overflows"
    return svg("".join(o))


# -------------------------------------------------------------- cover ----
def cover_body(sentence_a, matter):
    front_cx = FRONT_X + BOARD_W / 2
    a_inside = hand("ABC").fit(front_cx, BOARD_Y + 200, 230, BOARD_W - 2 * WRAP)
    o = [bit_grid(CW_W, CW_H, lambda x, y: x > SPINE_X + SPINE and a_inside(x, y), k=0.6)]
    # front
    fx, fw = FRONT_X + WRAP, BOARD_W - 2 * WRAP
    fy = BOARD_Y + BOARD_H - WRAP - 200
    o.append(card(fx, fy, fw, 200))
    o.append(text_block(fx + 20, fy + 56, matter["title"][1], 38, 46, f'font-weight="bold" fill="{INK}"'))
    o.append(text_block(fx + 20, fy + 132, [" ".join(byte(c) for c in "ABC")], 13, 0, f'fill="{MUTED}"'))
    o.append(text_block(fx + 20, fy + 170, [matter["author"][1][0]], 16, 0, f'fill="{INK}"'))
    # back
    bx, bw = BACK_X + WRAP, BOARD_W - 2 * WRAP
    lines = wrap(sentence_a, chars_for(bw - 40, 17))
    bh = 40 + 24 * len(lines) + 10
    o.append(card(bx, BOARD_Y + WRAP, bw, bh))
    o.append(text_block(bx + 20, BOARD_Y + WRAP + 40, lines, 17, 24, f'fill="{INK}"'))
    bc_w, bc_h = 3.622 * PT, 1.26 * PT          # barcode area, 0.625 in from spine edge
    bcx, bcy = SPINE_X - WRAP - bc_w, BOARD_Y + BOARD_H - WRAP - bc_h
    o.append(f'<rect x="{bcx}" y="{bcy}" width="{bc_w}" height="{bc_h}" fill="#fff"/>'
             f'<text x="{bcx+bc_w/2}" y="{bcy+bc_h/2+4}" text-anchor="middle" font-family="{FONT}" '
             f'font-size="9" fill="{MUTED}">barcode area</text>')
    # spine: a solid ink strip, no text (0.25 in is too thin to set a title safely)
    o.append(f'<rect x="{SPINE_X}" y="0" width="{SPINE}" height="{CW_H}" fill="{INK}"/>')
    return "".join(o)


# --------------------------------------------------------------- main ----
def interior_pages(letters, reading, matter):
    sec = dict(reading)
    fr_h, fr_lines = matter["further reading"]
    start = [("h1", fr_h), ("p", fr_lines[0])]
    for h in ("Start here", "Keep going"):
        start.append(("h2", h))
        start += [("li", e) for e in sec[h]]
    if len(fr_lines) > 1:
        start.append(("small", fr_lines[1]))
    ideas_h = next(h for h in sec if h not in ("Start here", "Keep going"))
    ideas = [("h1", ideas_h)] + [("li", e) for e in sec[ideas_h]]
    how_h, how_lines = matter["how to read this book"]

    pages = [title_page(matter), colophon_page(matter),
             text_page("How to read", [("h1", how_h)] + [("p", p) for p in how_lines]),
             letters_plate_page(matter)]
    pages += [letter_page(L, letters[L], rainbow=(L == "C"))
              for L in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"]
    pages += [ascii_table_page(matter), text_page("Further reading", start), text_page("Ideas", ideas)]
    assert len(pages) == 33, len(pages)
    return pages


def render(svgs, out, td, tag):
    files = []
    for i, s in enumerate(svgs):
        p = Path(td, f"{tag}{i:02d}.svg")
        p.write_text(s)
        files.append(str(p))
    subprocess.run(["rsvg-convert", "-f", "pdf", "-o", str(out), *files], check=True)


def main():
    letters, reading, matter = load_letters(), load_reading(), load_matter()
    body = cover_body(letters["A"], matter)
    with tempfile.TemporaryDirectory() as td:
        interior, cover = HERE / "abcs-interior.pdf", HERE / "abcs-cover.pdf"
        render(interior_pages(letters, reading, matter), interior, td, "p")
        render([svg(body, CW_W, CW_H)], cover, td, "c")
        front, back = Path(td, "front.pdf"), Path(td, "back.pdf")
        render([svg(body, CW_W, CW_H, (FRONT_X, BOARD_Y, BOARD_W, BOARD_H))], front, td, "f")
        render([svg(body, CW_W, CW_H, (BACK_X, BOARD_Y, BOARD_W, BOARD_H))], back, td, "b")
        preview = HERE / "abcs-book-preview.pdf"
        subprocess.run(["qpdf", "--empty", "--pages", str(front), str(interior), str(back), "--",
                        str(preview)], check=True)
    for f in (interior, cover, preview):
        print(f"wrote {f.name}")


if __name__ == "__main__":
    main()
