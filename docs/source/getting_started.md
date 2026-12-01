# Getting Started

paxplot keeps a validated, serializable description of a parallel coordinates
plot and renders it with Matplotlib. Configure a {class}`paxplot.ParallelPlot`,
then call {meth}`paxplot.ParallelPlot.render` when you need a figure.

## Install

```console
$ pip install paxplot
```

## Your first plot

Data is row-oriented: each row is an observation and each column is an axis.
Name the axes by position, then render.

```{literalinclude} ../../examples/basic_usage.py
:language: python
:start-at: import
```

String columns are treated as categorical automatically. See the
{doc}`/auto_examples/basic_usage` example for the rendered figure and
downloadable script.

## The core model

`plot.state` has two halves:

- `state.data` owns observations and their inferred column types.
- `state.presentation` owns axes and lines.

Each axis has a `scale`, `title`, `ticks`, and `spine`. Each component owns its
configuration and appearance directly, and axes match columns by position.

There are two ways to edit an axis:

- Focused setters such as {meth}`paxplot.ParallelPlot.set_axis_label` and
  {meth}`paxplot.ParallelPlot.set_axis_limits` update part of a component and
  preserve its other settings.
- {meth}`paxplot.ParallelPlot.set_axis` replaces the components you supply and
  leaves omitted components unchanged.

A supplied component replaces its previous configuration. For example,
`set_axis(0, scale=AxisScale(inverted=True))` also restores automatic limits;
use {meth}`paxplot.ParallelPlot.invert_axis` to retain them. Invalid edits leave
the entire plot unchanged.

Calling {meth}`paxplot.ParallelPlot.set_data` again rebuilds the axes, clears
row overrides and color encoding, and keeps the default line style.

## Where to go next

| Task | Example |
| --- | --- |
| Use a pandas DataFrame and add a colorbar | {doc}`/auto_examples/pandas_usage` |
| Update tick values and visibility | {doc}`/auto_examples/axis_ticks` |
| Update limits and invert an axis | {doc}`/auto_examples/axis_limits` |
| Highlight rows and style lines | {doc}`/auto_examples/highlight` |
| Change fonts | {doc}`/auto_examples/fonts` |
| Add a Matplotlib callout | {doc}`/auto_examples/matplotlib_callout` |
| Save and reload a definition | {doc}`/auto_examples/serialization` |

The {doc}`/auto_examples/index` gallery lists every example.

## Save and reload

paxplot serializes the plot definition, not the rendered figure. Save to JSON
and render again later:

```{literalinclude} ../../examples/serialization.py
:language: python
:start-after: Save and reload
:end-before: Render the restored plot
```

The JSON document has the shape `{"schema_version": 2, "state": ...}`. Loading
requires this envelope and rejects other versions, unversioned documents, and
unknown fields at every level. See {doc}`/auto_examples/serialization` and the
{doc}`api` reference.

## Work with the Matplotlib figure

{meth}`paxplot.ParallelPlot.render` returns a Matplotlib `Figure`. paxplot draws
the plot into `fig.axes[0]`; a colorbar, when present, is `fig.axes[1]`.

The paxplot axes uses a simple coordinate system:

- `x` is the column position: `0` for the first axis, `1` for the second, and
  so on.
- `y` is normalized to `0` to `1` for each column after limits, categories, and
  inversion are applied.

paxplot clears the normal x/y ticks and hides the axes spines, then draws its
own lines, spines, tick marks, and labels. Observation lines, spines, and tick
marks are `LineCollection` artists in `ax.collections`; titles and tick labels
are `Text` artists in `ax.texts`. Ordinary Matplotlib calls therefore work
downstream: `ax.annotate`, `ax.text`, `ax.axvspan`, `fig.savefig`, and so on.

The returned figure is a snapshot. After changing `plot.state`, call `render()`
again rather than editing the old figure. See
{doc}`/auto_examples/matplotlib_callout` for a complete callout example.

## Learn more

- Browse the {doc}`/auto_examples/index` gallery for runnable scripts.
- Read the {doc}`api` reference for every component and field.
- Pass keyword arguments such as `figsize` and `dpi` to
  {meth}`paxplot.ParallelPlot.render` to control the figure.
