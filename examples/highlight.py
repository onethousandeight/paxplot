"""
Highlight a Row
===============

Dim the default lines, pull one observation forward, and color by a column.

Line configuration lives in ``state.presentation.lines``: ``default`` stores
the default appearance, ``overrides`` maps row indices to overrides, and
``color_encoding`` owns its palette, normalization bounds, and colorbar. Row
overrides take precedence over color encoding and the default line style.
``set_colorbar`` replaces supplied title and tick components and preserves
omitted ones; each call resets palette and limits to the supplied values or
their defaults. To hide colorbar labels and offset text while retaining tick
marks, use ``ColorbarTicks(labels=ColorbarTickLabels(visible=False))``.
"""

import matplotlib.pyplot as plt
import pandas as pd

import paxplot as pax
from paxplot import tradeoff

df = pd.read_csv(tradeoff()).head(12)
columns = df.columns.tolist()

plot = pax.ParallelPlot()
plot.set_data(df[columns].values.tolist())
for index, column in enumerate(columns):
    plot.set_axis_label(index, column)
plot.set_default_line_style(color="0.35", alpha=0.25, width=1.0)
plot.set_line_style(3, color="crimson", alpha=1.0, width=2.5, zorder=10)
plot.set_colorbar(0, palette="viridis", title=pax.ColorbarTitle(text=columns[0]))

fig = plot.render(figsize=(10, 5))
plt.show()
