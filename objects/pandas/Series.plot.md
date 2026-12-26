# `pandas.Series.plot`

[All topics](../../README.md) · [Owner](../../reference/series.md#series-plot) · [Object index](../README.md) · [Audit guide](../../guide.md)

Compare plotted coordinates, labels and returned axes with the underlying data. Check missing values, grouping and backend selection.

[Manual entries](#section-manual-entries) · [Methods](#section-methods) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-manual-entries"></a>

## Manual entries

- [`pandas.Series.plot.area`](../../reference/series.md#series-plot-area)
- [`pandas.Series.plot.bar`](../../reference/series.md#series-plot-bar)
- [`pandas.Series.plot.barh`](../../reference/series.md#series-plot-barh)
- [`pandas.Series.plot.box`](../../reference/series.md#series-plot-box)
- [`pandas.Series.plot.density`](../../reference/series.md#series-plot-density)
- [`pandas.Series.plot.hist`](../../reference/series.md#series-plot-hist)
- [`pandas.Series.plot.kde`](../../reference/series.md#series-plot-kde)
- [`pandas.Series.plot.line`](../../reference/series.md#series-plot-line)
- [`pandas.Series.plot.pie`](../../reference/series.md#series-plot-pie)

<a id="section-methods"></a>

## Methods

- [ ] <a id="series-plot-hexbin"></a>[`pandas.Series.plot.hexbin`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L2342) Compare plotted coordinates, labels and returned axes with the underlying data. Check missing values, grouping and backend selection. [Callbacks](../../interfaces/callbacks.md#series-plot-hexbin-reduce-c-function) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/plotting/frame/test_frame.py#L1617)
- [ ] <a id="series-plot-scatter"></a>[`pandas.Series.plot.scatter`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L2244) Compare plotted coordinates, labels and returned axes with the underlying data. Check missing values, grouping and backend selection. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/plotting/frame/test_frame.py#L792)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="series-plot-call"></a>[`pandas.Series.plot.__call__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L1130) Check forwarding, name collisions and exceptions when an argument or attribute is absent. [Choices](../../interfaces/modes/members.series.md#series-plot-call-colorbar-false) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/plotting/frame/test_frame.py#L244)
- [ ] <a id="series-plot-dir"></a>[`pandas.Series.plot.__dir__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/accessor.py#L49) Inspect label and attribute collisions, assignment behavior and invalidation of cached metadata. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/plotting/frame/test_frame.py#L244)
- [ ] <a id="series-plot-repr"></a>[`pandas.Series.plot.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L107) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/plotting/frame/test_frame.py#L244)
- [ ] <a id="series-plot-sizeof"></a>[`pandas.Series.plot.__sizeof__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L125) Compare memory reporting across empty and shared buffers, including deep object storage. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/plotting/frame/test_frame.py#L244)
- [ ] <a id="series-plot-constructor"></a>[`pandas.Series.plot._constructor`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L101) Exercise a subclass across slicing and reshaping. Inspect the constructed type, metadata propagation and sharing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/plotting/frame/test_frame.py#L244)
