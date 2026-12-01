"""
Font Customization
==================

Reuse a font specification across axis titles, tick labels, and the
colorbar while leaving other text at renderer defaults.

Each text component owns a ``FontSpec``. Unset fields defer to the renderer, so
partial specifications such as ``FontSpec(weight="bold")`` keep the renderer's
role-specific defaults. ``family`` accepts a name or an ordered fallback list;
``weight`` accepts CSS names from ``thin`` through ``black``; ``style`` accepts
``normal``, ``italic``, or ``oblique``. Reusing a specification supplies
independent values to each component.

There is no plot-wide font inheritance. ``set_axis_label`` and
``set_axis_ticks`` preserve fonts; supplying a replacement component resets its
unspecified properties. ``set_colorbar`` preserves omitted title and tick
components.
"""

from matplotlib import pyplot as plt

import paxplot as pax

heading = pax.FontSpec(family=["DejaVu Serif", "serif"], size=14, weight="bold")
labels = pax.FontSpec(family="DejaVu Sans Mono", size=9, style="italic")

plot = pax.ParallelPlot().set_data([[0, 10], [1, 20], [4, 15]])
plot.set_axis(
    0,
    title=pax.AxisTitle(text="Revenue", font=heading),
    ticks=pax.AxisTicks(labels=pax.AxisTickLabels(font=labels)),
)
plot.set_axis_label(1, "Cost")  # Uses renderer font defaults.
plot.set_colorbar(
    1,
    title=pax.ColorbarTitle(text="Cost", font=heading),
    ticks=pax.ColorbarTicks(labels=pax.ColorbarTickLabels(font=labels)),
)

fig = plot.render(figsize=(8, 4))
plt.show()
