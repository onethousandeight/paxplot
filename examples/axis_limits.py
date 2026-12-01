"""
Axis Limits and Inversion
==========================

Update limits and invert an axis without rebuilding the rest of the plot.

Omitted limits keep their current values. Supplying ``AxisScale(inverted=True)``
replaces the scale and also resets limits; use ``invert_axis`` to retain them.
"""

import matplotlib.pyplot as plt

import paxplot as pax

plot = pax.ParallelPlot()
plot.set_data([[0, 2], [1, 1], [2, 0]])
plot.set_axis_label(0, "First Axis")
plot.set_axis_label(1, "Second Axis")

plot.set_axis_limits(0, lower=-1.0, upper=3.0)
plot.invert_axis(1)

fig = plot.render(figsize=(7, 4))
plt.show()
