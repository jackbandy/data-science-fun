#!/usr/bin/env python3
"""The November-sales extrapolation figure for the final exam practice page.

NOTICE: this file was substantially drafted by an LLM coding system and has not yet been reviewed. Check the figure against the question it illustrates.

A straight line fitted to one store's daily sales for November 2025, extended
through December to January 31. The November points climb because the month
ends in the holiday shopping weeks, and the Black Friday spike pulls the fitted
slope up further; the line crosses into December and January as if neither
month had a calendar of its own. The data are synthetic (see SOURCES.md): the
figure illustrates the shape of the mistake, not a measurement.

Follows docs/assets/STYLE.md and mirrors viz-basics/make_viz_basics_figures.py:
golden-ratio canvas, grayscale neutrals with orange on the fitted line, vendored
Libre Franklin drawn as paths so the SVG is self-contained.

Usage:  python3 make_sales_seasonality_figures.py [name ...]
        (docs/slides/.venv has every dependency)
"""

from __future__ import annotations

import sys
from datetime import date, timedelta
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager

OUT_DIR = Path(__file__).resolve().parent
REPO_ROOT = OUT_DIR.parents[2]
FONT_PATH = OUT_DIR.parent / "fonts" / "libre-franklin" / "LibreFranklin-Regular.ttf"

# STYLE.md palette
INK = "#1A1A1A"
STEEL = "#565A5C"
MUTED = "#777777"
QUIET = "#AAAAAA"
BORDER = "#DDDDDD"
PAPER = "#FFFFFF"
ORANGE = "#F9461C"

PHI = (1 + 5**0.5) / 2
WIDTH_PX = 1000
HEIGHT_PX = round(WIDTH_PX / PHI)
DPI = 100
SEED = 418

START = date(2025, 11, 1)
LAST_FIT_DAY = 30                      # November 1-30, the days the line was fitted to
BLACK_FRIDAY = date(2025, 11, 28)
PROJECTION_END = date(2026, 1, 31)

FIGURES: dict[str, callable] = {}


def figure(name: str):
    """Register a builder under the filename stem it writes."""
    def wrap(fn):
        FIGURES[name] = fn
        return fn
    return wrap


def new_fig(width=WIDTH_PX, height=None, **kw):
    height = height or round(width / PHI)
    fig, ax = plt.subplots(figsize=(width / DPI, height / DPI), dpi=DPI, **kw)
    fig.patch.set_facecolor(PAPER)
    for a in np.atleast_1d(ax).ravel():
        a.set_facecolor(PAPER)
    return fig, ax


def tidy(ax, *, grid="y", spines=("left", "bottom")):
    """The deck's default axis furniture: two hairline spines, one grid."""
    for side in ("top", "right", "left", "bottom"):
        ax.spines[side].set_visible(side in spines)
        ax.spines[side].set_color(BORDER)
    if grid:
        ax.grid(axis=grid, color=BORDER, linewidth=0.8, alpha=0.7)
    ax.set_axisbelow(True)
    ax.tick_params(colors=STEEL, labelsize=12, length=0)
    for lbl in (ax.xaxis.label, ax.yaxis.label):
        lbl.set_color(STEEL)
        lbl.set_fontsize(13)
    return ax


def save(fig, name):
    out = OUT_DIR / f"{name}.svg"
    fig.savefig(out, format="svg", facecolor=PAPER, bbox_inches="tight", pad_inches=0.12)
    plt.close(fig)
    print(f"  wrote {out.relative_to(REPO_ROOT)}")


# Weekly rhythm and a gentle upward drift within November, plus the Friday after
# Thanksgiving. Chosen so a straight line through the 30 days lands near double
# the month's own average by January 31 -- the claim the question puts on the chart.
WEEKDAY_FACTOR = {0: 1.00, 1: 1.00, 2: 1.02, 3: 1.05, 4: 1.12, 5: 1.26, 6: 1.14}
BASE = 9_000.0
DRIFT = 110.0
BLACK_FRIDAY_LIFT = 16_000.0
NOISE_SD = 380.0


def november_sales() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Day offsets, dates, and daily sales for the 30 days of November."""
    rng = np.random.default_rng(SEED)
    days = np.arange(LAST_FIT_DAY)
    dates = [START + timedelta(days=int(d)) for d in days]
    sales = np.array([
        BASE + DRIFT * d
        + BASE * (WEEKDAY_FACTOR[day.weekday()] - 1)
        + (BLACK_FRIDAY_LIFT if day == BLACK_FRIDAY else 0.0)
        + rng.normal(0, NOISE_SD)
        for d, day in zip(days, dates)
    ])
    return days, dates, sales


def fit(days: np.ndarray, sales: np.ndarray) -> tuple[float, float]:
    slope, intercept = np.polyfit(days, sales, 1)
    return float(slope), float(intercept)


@figure("november-sales-extrapolation")
def november_sales_extrapolation():
    """A straight line through November, carried to January 31."""
    days, dates, sales = november_sales()
    slope, intercept = fit(days, sales)
    end_day = (PROJECTION_END - START).days + 1
    projected = slope * end_day + intercept
    november_mean = sales.mean()

    fig, ax = new_fig()
    ax.scatter(dates, sales, s=34, color=STEEL, zorder=3)

    fit_dates = [START + timedelta(days=int(d)) for d in (0, LAST_FIT_DAY - 1)]
    ax.plot(fit_dates, [intercept, slope * (LAST_FIT_DAY - 1) + intercept],
            color=ORANGE, linewidth=2.6, zorder=4)
    ax.plot([fit_dates[-1], PROJECTION_END],
            [slope * (LAST_FIT_DAY - 1) + intercept, projected],
            color=ORANGE, linewidth=2.6, linestyle=(0, (6, 5)), zorder=4)
    ax.scatter([PROJECTION_END], [projected], s=70, color=ORANGE, zorder=5)

    ax.annotate("Black Friday", xy=(BLACK_FRIDAY, sales[LAST_FIT_DAY - 3]),
                xytext=(0, 5), textcoords="offset points", ha="center", va="bottom",
                fontsize=13, color=STEEL)
    # The line climbs to the right, so the only clear ground near its end is above it.
    ax.annotate(f"the fitted line reaches\n{projected:,.0f} a day by January 31",
                xy=(PROJECTION_END, projected), xytext=(-6, 30),
                textcoords="offset points", ha="right", va="bottom",
                fontsize=13, color=ORANGE)

    ax.set_xlim(START - timedelta(days=4), PROJECTION_END + timedelta(days=4))
    ax.set_ylim(0, max(projected, sales.max()) * 1.14)
    ax.set_yticks(np.arange(5_000, ax.get_ylim()[1], 5_000))
    ax.set_xticks([date(2025, 11, 1), date(2025, 12, 1), date(2026, 1, 1)])
    ax.set_xticklabels(["November 1", "December 1", "January 1"])
    ax.set_ylabel("Daily sales (dollars)", rotation=0, ha="left", va="bottom")
    ax.yaxis.set_label_coords(0, 1.03)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
    tidy(ax)

    fig.text(0.005, -0.02,
             "Illustrative data: daily sales for one store, November 2025.",
             fontsize=10.5, color=MUTED, ha="left")
    print(f"  November mean {november_mean:,.0f}/day; line slope {slope:,.0f}/day; "
          f"January 31 {projected:,.0f} ({projected / november_mean:.2f}x the November mean)")
    return fig


# --------------------------------------------------------------------------

def main(argv: list[str]) -> None:
    if FONT_PATH.exists():
        font_manager.fontManager.addfont(str(FONT_PATH))
        plt.rcParams["font.family"] = font_manager.FontProperties(
            fname=str(FONT_PATH)).get_name()
    # Text as paths, per STYLE.md: the SVG stays self-contained.
    plt.rcParams["svg.fonttype"] = "path"
    plt.rcParams["svg.hashsalt"] = "sales-seasonality"

    wanted = argv or list(FIGURES)
    unknown = [name for name in wanted if name not in FIGURES]
    if unknown:
        raise SystemExit(f"unknown figure(s): {', '.join(unknown)}\n"
                         f"available: {', '.join(FIGURES)}")
    print(f"writing {len(wanted)} figure(s) to {OUT_DIR.relative_to(REPO_ROOT)}")
    for name in wanted:
        save(FIGURES[name](), name)


if __name__ == "__main__":
    main(sys.argv[1:])
