API Reference
=============

For a guided introduction, start with :doc:`getting_started`. For complete
runnable scripts, see :doc:`/auto_examples/index`. This page documents the
public classes, methods, and datasets.

Plot Object
-----------

.. autoclass:: paxplot.ParallelPlot
   :members:

State Models
------------

Data owns observations and their types. Presentation owns scales and visual
components. Each component owns its configuration and appearance directly.

.. autoclass:: paxplot.PlotState
   :members:

.. autoclass:: paxplot.PlotData
   :members:

.. autoclass:: paxplot.ColumnSpec
   :members:

.. autoclass:: paxplot.PlotPresentation
   :members:

.. autoclass:: paxplot.AxisPresentation
   :members:

.. autoclass:: paxplot.AxisScale
   :members:

.. autoclass:: paxplot.AxisTitle
   :members:

.. autoclass:: paxplot.AxisTicks
   :members:

.. autoclass:: paxplot.AxisTickMarks
   :members:

.. autoclass:: paxplot.AxisTickLabels
   :members:

.. autoclass:: paxplot.AxisSpine
   :members:

.. autoclass:: paxplot.FontSpec
   :members:

.. autoclass:: paxplot.ColorEncoding
   :members:

.. autoclass:: paxplot.ColorbarTitle
   :members:

.. autoclass:: paxplot.ColorbarTicks
   :members:

.. autoclass:: paxplot.ColorbarTickLabels
   :members:

Datasets
--------

.. autofunction:: paxplot.tradeoff

.. autofunction:: paxplot.hydroclimate_model_evaluation
