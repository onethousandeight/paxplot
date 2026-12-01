"""
Matplotlib Callouts
===================

Use the returned Matplotlib Figure to add a shaded region and an annotation
downstream of paxplot.

``render`` returns a ``Figure`` and draws into ``fig.axes[0]``. X is the column
position and Y is normalized to 0..1 for each column. Observation lines,
spines, and tick marks are ``LineCollection`` artists in ``ax.collections``;
titles and tick labels are ``Text`` artists in ``ax.texts``.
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

fig = plot.render(figsize=(10, 5))

# paxplot draws into fig.axes[0]. X is the column position; Y is normalized
# to 0..1 for each column.
ax = fig.axes[0]
axis_index = 1
row = 3
values = df[columns[axis_index]].to_numpy()
y = (values[row] - values.min()) / (values.max() - values.min())

ax.axvspan(axis_index - 0.08, axis_index + 0.08, color="0.85", alpha=0.5, zorder=0)
ax.annotate(
    "Selected row",
    xy=(axis_index, y),
    xytext=(axis_index + 0.45, 0.95),
    ha="left",
    va="center",
    color="crimson",
    arrowprops={"arrowstyle": "->", "color": "crimson"},
)

plt.show()
