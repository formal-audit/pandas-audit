# `pandas.DataFrame.plot`

[All topics](../../README.md) · [Owner](../../reference/frame.md#dataframe-plot) · [Object index](../README.md) · [Audit guide](../../guide.md)

Compare plotted coordinates, labels and returned axes with the underlying data. Check missing values, grouping and backend selection.

[Manual entries](#section-manual-entries) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-manual-entries"></a>

## Manual entries

- [`pandas.DataFrame.plot.area`](../../reference/frame.md#dataframe-plot-area)
- [`pandas.DataFrame.plot.bar`](../../reference/frame.md#dataframe-plot-bar)
- [`pandas.DataFrame.plot.barh`](../../reference/frame.md#dataframe-plot-barh)
- [`pandas.DataFrame.plot.box`](../../reference/frame.md#dataframe-plot-box)
- [`pandas.DataFrame.plot.density`](../../reference/frame.md#dataframe-plot-density)
- [`pandas.DataFrame.plot.hexbin`](../../reference/frame.md#dataframe-plot-hexbin)
- [`pandas.DataFrame.plot.hist`](../../reference/frame.md#dataframe-plot-hist)
- [`pandas.DataFrame.plot.kde`](../../reference/frame.md#dataframe-plot-kde)
- [`pandas.DataFrame.plot.line`](../../reference/frame.md#dataframe-plot-line)
- [`pandas.DataFrame.plot.pie`](../../reference/frame.md#dataframe-plot-pie)
- [`pandas.DataFrame.plot.scatter`](../../reference/frame.md#dataframe-plot-scatter)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="dataframe-plot-call"></a>[`pandas.DataFrame.plot.__call__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L1130) Check forwarding, name collisions and exceptions when an argument or attribute is absent. [Choices](../../interfaces/modes/members.frame.md#dataframe-plot-call-colorbar-false) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/plotting/frame/test_frame.py#L51)
- [ ] <a id="dataframe-plot-dir"></a>[`pandas.DataFrame.plot.__dir__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/accessor.py#L49) Inspect label and attribute collisions, assignment behavior and invalidation of cached metadata. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/plotting/frame/test_frame.py#L51)
- [ ] <a id="dataframe-plot-repr"></a>[`pandas.DataFrame.plot.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L107) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/plotting/frame/test_frame.py#L51)
- [ ] <a id="dataframe-plot-sizeof"></a>[`pandas.DataFrame.plot.__sizeof__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L125) Compare memory reporting across empty and shared buffers, including deep object storage. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/plotting/frame/test_frame.py#L51)
- [ ] <a id="dataframe-plot-constructor"></a>[`pandas.DataFrame.plot._constructor`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L101) Exercise a subclass across slicing and reshaping. Inspect the constructed type, metadata propagation and sharing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/plotting/frame/test_frame.py#L51)
