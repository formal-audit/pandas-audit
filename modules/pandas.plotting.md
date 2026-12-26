# `pandas.plotting`

[All topics](../README.md) · [Module map](README.md) · [Objects](../objects/README.md) · [Audit guide](../guide.md)

Follow a linked name for its review. Import visibility alone does not establish a public guarantee.

[Access](#section-access) · [Classes](#section-classes) · [Functions](#section-functions) · [Data and attributes](#section-data-and-attributes)

<a id="section-access"></a>

## Access

- [ ] <a id="plotting"></a>[`pandas.plotting`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/index.html) Check fresh import, exported names, lazy attributes and optional dependency behavior. [Settings](../interfaces/environment.md#pandas-plotting-backends-matplotlib) · [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/__init__.py#L1) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/plotting/frame/test_frame.py#L386)

<a id="section-classes"></a>

## Classes

- [ ] <a id="plotting-plotaccessor"></a>[`pandas.plotting.PlotAccessor`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L785) Access the plotting object on a Series and a DataFrame. Compare named methods with the matching kind and check incompatible combinations. [Members](../objects/plotting/PlotAccessor.md) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/plotting/frame/test_frame.py#L1518)

<a id="section-functions"></a>

## Functions

- [`pandas.plotting.andrews_curves`](../reference/plotting.md#plotting-andrews-curves)
- [`pandas.plotting.autocorrelation_plot`](../reference/plotting.md#plotting-autocorrelation-plot)
- [`pandas.plotting.bootstrap_plot`](../reference/plotting.md#plotting-bootstrap-plot)
- [`pandas.plotting.boxplot`](../reference/plotting.md#plotting-boxplot)
- [ ] <a id="plotting-boxplot-frame"></a>[`pandas.plotting.boxplot_frame`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L473) Compare plotted data, bin counts or box statistics with independent calculations. Check axes, grouping, missing values and backend arguments. [Choices](../interfaces/modes/members.plotting.md#plotting-boxplot-frame-grid-false)
- [ ] <a id="plotting-boxplot-frame-groupby"></a>[`pandas.plotting.boxplot_frame_groupby`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L677) Compare plotted data, bin counts or box statistics with independent calculations. Check axes, grouping, missing values and backend arguments. [Choices](../interfaces/modes/members.plotting.md#plotting-boxplot-frame-groupby-grid-false)
- [`pandas.plotting.deregister_matplotlib_converters`](../reference/plotting.md#plotting-deregister-matplotlib-converters)
- [ ] <a id="plotting-hist-frame"></a>[`pandas.plotting.hist_frame`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L153) Compare plotted data, bin counts or box statistics with independent calculations. Check axes, grouping, missing values and backend arguments. [Choices](../interfaces/modes/members.plotting.md#plotting-hist-frame-grid-false) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/plotting/test_groupby.py#L101)
- [ ] <a id="plotting-hist-series"></a>[`pandas.plotting.hist_series`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L50) Compare plotted data, bin counts or box statistics with independent calculations. Check axes, grouping, missing values and backend arguments. [Choices](../interfaces/modes/members.plotting.md#plotting-hist-series-grid-false) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/plotting/test_groupby.py#L133)
- [`pandas.plotting.lag_plot`](../reference/plotting.md#plotting-lag-plot)
- [`pandas.plotting.parallel_coordinates`](../reference/plotting.md#plotting-parallel-coordinates)
- [`pandas.plotting.radviz`](../reference/plotting.md#plotting-radviz)
- [`pandas.plotting.register_matplotlib_converters`](../reference/plotting.md#plotting-register-matplotlib-converters)
- [`pandas.plotting.scatter_matrix`](../reference/plotting.md#plotting-scatter-matrix)
- [`pandas.plotting.table`](../reference/plotting.md#plotting-table)

<a id="section-data-and-attributes"></a>

## Data and attributes

- [`pandas.plotting.plot_params`](../reference/plotting.md#plotting-plot-params)
