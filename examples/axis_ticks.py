"""
Axis Ticks and Visibility
=========================

Set tick values and labels, then hide tick marks and labels while retaining
their configuration.

Tick values define positions and count; labels set the text. Supplying an
``AxisTicks`` component replaces its configuration, so build a validated
replacement from the existing component when changing only visibility.
"""

import matplotlib.pyplot as plt

import paxplot as pax

plot = pax.ParallelPlot()
plot.set_data([[0.0, 0.0], [1.0, 1.0], [3.0, 2.0]])
plot.set_axis_label(0, "A")
plot.set_axis_label(1, "B")

plot.set_axis_ticks(0, values=[0.0, 1.0, 3.0], labels=["Low", "Mid", "High"])
plot.set_axis_ticks(1, values=[0.0, 1.0, 2.0], labels=["Low", "Mid", "High"])
ticks = plot.state.presentation.axes[1].ticks.model_dump()
ticks["marks"]["visible"] = False
ticks["labels"]["visible"] = False
plot.set_axis(1, ticks=pax.AxisTicks(**ticks))

fig = plot.render(figsize=(7, 4))
plt.show()
