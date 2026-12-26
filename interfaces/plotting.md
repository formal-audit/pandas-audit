# Plot settings and grouped plots

[All topics](../README.md) · [Index](README.md) · [Evidence](plotting.csv) · [Audit guide](../guide.md)

Inspect each plotting backend with distinct group labels and verify that the temporary settings are restored.

[Date coordinates](#section-date-coordinates) · [api.typing.DataFrameGroupBy.plot](#section-pandas-api-typing-dataframegroupby-plot) · [api.typing.SeriesGroupBy.plot](#section-pandas-api-typing-seriesgroupby-plot)

<a id="section-date-coordinates"></a>

## Date coordinates

- [ ] <a id="plotting-plot-params-xaxis-compat"></a>[`pandas.plotting.plot_params['xaxis.compat']`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.plotting.plot_params.html#pandas.plotting.plot_params) Check equivalent spellings, nested contexts and restoration of date-axis plotting behavior.
- [ ] <a id="plotting-plot-params-x-compat"></a>[`pandas.plotting.plot_params['x_compat']`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.plotting.plot_params.html#pandas.plotting.plot_params) Check equivalent spellings, nested contexts and restoration of date-axis plotting behavior.

<a id="section-pandas-api-typing-dataframegroupby-plot"></a>

## [`pandas.api.typing.DataFrameGroupBy.plot`](../reference/groupby.md#api-typing-dataframegroupby-plot)

- [ ] <a id="api-typing-dataframegroupby-plot-line"></a>`pandas.api.typing.DataFrameGroupBy.plot.line` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.DataFrame.plot.line`](../reference/frame.md#dataframe-plot-line)
- [ ] <a id="api-typing-dataframegroupby-plot-bar"></a>`pandas.api.typing.DataFrameGroupBy.plot.bar` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.DataFrame.plot.bar`](../reference/frame.md#dataframe-plot-bar)
- [ ] <a id="api-typing-dataframegroupby-plot-barh"></a>`pandas.api.typing.DataFrameGroupBy.plot.barh` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.DataFrame.plot.barh`](../reference/frame.md#dataframe-plot-barh)
- [ ] <a id="api-typing-dataframegroupby-plot-kde"></a>`pandas.api.typing.DataFrameGroupBy.plot.kde` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.DataFrame.plot.kde`](../reference/frame.md#dataframe-plot-kde)
- [ ] <a id="api-typing-dataframegroupby-plot-density"></a>`pandas.api.typing.DataFrameGroupBy.plot.density` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.DataFrame.plot.density`](../reference/frame.md#dataframe-plot-density)
- [ ] <a id="api-typing-dataframegroupby-plot-area"></a>`pandas.api.typing.DataFrameGroupBy.plot.area` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.DataFrame.plot.area`](../reference/frame.md#dataframe-plot-area)
- [ ] <a id="api-typing-dataframegroupby-plot-hist"></a>`pandas.api.typing.DataFrameGroupBy.plot.hist` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.DataFrame.plot.hist`](../reference/frame.md#dataframe-plot-hist)
- [ ] <a id="api-typing-dataframegroupby-plot-box"></a>`pandas.api.typing.DataFrameGroupBy.plot.box` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.DataFrame.plot.box`](../reference/frame.md#dataframe-plot-box)
- [ ] <a id="api-typing-dataframegroupby-plot-pie"></a>`pandas.api.typing.DataFrameGroupBy.plot.pie` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.DataFrame.plot.pie`](../reference/frame.md#dataframe-plot-pie)
- [ ] <a id="api-typing-dataframegroupby-plot-scatter"></a>`pandas.api.typing.DataFrameGroupBy.plot.scatter` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.DataFrame.plot.scatter`](../reference/frame.md#dataframe-plot-scatter)
- [ ] <a id="api-typing-dataframegroupby-plot-hexbin"></a>`pandas.api.typing.DataFrameGroupBy.plot.hexbin` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.DataFrame.plot.hexbin`](../reference/frame.md#dataframe-plot-hexbin)

<a id="section-pandas-api-typing-seriesgroupby-plot"></a>

## [`pandas.api.typing.SeriesGroupBy.plot`](../reference/groupby.md#api-typing-seriesgroupby-plot)

- [ ] <a id="api-typing-seriesgroupby-plot-line"></a>`pandas.api.typing.SeriesGroupBy.plot.line` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.Series.plot.line`](../reference/series.md#series-plot-line)
- [ ] <a id="api-typing-seriesgroupby-plot-bar"></a>`pandas.api.typing.SeriesGroupBy.plot.bar` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.Series.plot.bar`](../reference/series.md#series-plot-bar)
- [ ] <a id="api-typing-seriesgroupby-plot-barh"></a>`pandas.api.typing.SeriesGroupBy.plot.barh` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.Series.plot.barh`](../reference/series.md#series-plot-barh)
- [ ] <a id="api-typing-seriesgroupby-plot-kde"></a>`pandas.api.typing.SeriesGroupBy.plot.kde` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.Series.plot.kde`](../reference/series.md#series-plot-kde)
- [ ] <a id="api-typing-seriesgroupby-plot-density"></a>`pandas.api.typing.SeriesGroupBy.plot.density` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.Series.plot.density`](../reference/series.md#series-plot-density)
- [ ] <a id="api-typing-seriesgroupby-plot-area"></a>`pandas.api.typing.SeriesGroupBy.plot.area` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.Series.plot.area`](../reference/series.md#series-plot-area)
- [ ] <a id="api-typing-seriesgroupby-plot-hist"></a>`pandas.api.typing.SeriesGroupBy.plot.hist` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.Series.plot.hist`](../reference/series.md#series-plot-hist)
- [ ] <a id="api-typing-seriesgroupby-plot-box"></a>`pandas.api.typing.SeriesGroupBy.plot.box` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.Series.plot.box`](../reference/series.md#series-plot-box)
- [ ] <a id="api-typing-seriesgroupby-plot-pie"></a>`pandas.api.typing.SeriesGroupBy.plot.pie` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.Series.plot.pie`](../reference/series.md#series-plot-pie)
- [ ] <a id="api-typing-seriesgroupby-plot-scatter"></a>`pandas.api.typing.SeriesGroupBy.plot.scatter` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.Series.plot.scatter`](../objects/pandas/Series.plot.md#series-plot-scatter)
- [ ] <a id="api-typing-seriesgroupby-plot-hexbin"></a>`pandas.api.typing.SeriesGroupBy.plot.hexbin` Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately. [`pandas.Series.plot.hexbin`](../objects/pandas/Series.plot.md#series-plot-hexbin)
