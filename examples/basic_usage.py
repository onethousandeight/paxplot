"""
Basic Usage
===========

Build a parallel coordinate plot from a list of rows, name the columns, and
render a Matplotlib figure.

Data is row-oriented: each row is an observation and each column is an axis.
String columns become categorical automatically.
"""

import matplotlib.pyplot as plt

import paxplot as pax

data = [
    [0.0, "low", 2.0],
    [1.0, "medium", 1.0],
    [3.0, "high", 0.0],
]
plot = pax.ParallelPlot()
plot.set_data(data)
plot.set_axis_label(0, "A")
plot.set_axis_label(1, "Risk")
plot.set_axis_label(2, "C")

fig = plot.render(figsize=(8, 4))

plt.show()
