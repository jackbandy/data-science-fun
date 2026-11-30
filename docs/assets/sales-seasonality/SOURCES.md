# Sources — `sales-seasonality`

> _Note: this file and the figure were drafted by an LLM coding system and have not yet been reviewed._

`november-sales-extrapolation.svg` is the exhibit for the final exam practice page's question about a straight line fitted to one store's November sales and extended to January. It is not used in any deck.

## Regenerating

```bash
docs/slides/.venv/bin/python docs/assets/sales-seasonality/make_sales_seasonality_figures.py
```

## Data

None. The 30 days of November sales are synthetic, drawn with `numpy.random.default_rng(418)` from a weekday rhythm, a $110-a-day drift, a $16,000 Black Friday lift, and $380 of noise. The figure illustrates the *shape* of a seasonal extrapolation, so the numbers are chosen to make the mistake legible, and the figure says on its face that the data are illustrative.

The parameters make the line land where the question needs it: a straight fit through November 1–30 slopes about $202 a day, which reaches $27,574 a day on January 31, or 2.3 times November's own average of $11,885.

## Argument

The mistake is the one the Week 6 slides make about monthly seasonality: a straight line carries the last four weeks of the year, holiday shopping included, into months that have a calendar of their own. The Black Friday point also pulls the fitted slope up, which is a separate reason the projection is too steep.

## Fonts

Libre Franklin (OFL) from `docs/assets/fonts/`, drawn as paths so the SVG is self-contained.
