# `pandas.plotting`

[All topics](../README.md) · [Source index](README.md) · [Locations](../interfaces/locations.csv) · [Audit guide](../guide.md)

Check inputs, return values, state, errors and callers. Follow a linked spelling to review its public behavior.

[pandas/plotting/__init__.py](#section-pandas-plotting-init-py) · [pandas/plotting/_core.py](#section-pandas-plotting-core-py) · [pandas/plotting/_misc.py](#section-pandas-plotting-misc-py)

<a id="section-pandas-plotting-init-py"></a>

## `pandas/plotting/__init__.py`

<a id="file-pandas-plotting-init-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/__init__.py)


<a id="section-pandas-plotting-core-py"></a>

## `pandas/plotting/_core.py`

<a id="file-pandas-plotting-core-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py)

- [ ] <a id="core-py-holds-integer-l45"></a>[`holds_integer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L45) (function)
- [ ] <a id="core-py-hist-series-l50"></a>[`hist_series`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L50) (function) · [`pandas.plotting.hist_series`](../modules/pandas.plotting.md#plotting-hist-series) · [Other names](public.csv)
- [ ] <a id="core-py-hist-frame-l153"></a>[`hist_frame`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L153) (function) · [`pandas.plotting.hist_frame`](../modules/pandas.plotting.md#plotting-hist-frame) · [Other names](public.csv)
- [ ] <a id="core-py-boxplot-l283"></a>[`boxplot`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L283) (function) · [`pandas.plotting.boxplot`](../reference/plotting.md#plotting-boxplot)
- [ ] <a id="core-py-boxplot-frame-l473"></a>[`boxplot_frame`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L473) (function) · [`pandas.plotting.boxplot_frame`](../modules/pandas.plotting.md#plotting-boxplot-frame) · [Other names](public.csv)
- [ ] <a id="core-py-boxplot-frame-groupby-l677"></a>[`boxplot_frame_groupby`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L677) (function) · [`pandas.plotting.boxplot_frame_groupby`](../modules/pandas.plotting.md#plotting-boxplot-frame-groupby) · [Other names](public.csv)
- [ ] <a id="core-py-plotaccessor-l785"></a>[`PlotAccessor`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L785) (class) · [`pandas.plotting.PlotAccessor`](../modules/pandas.plotting.md#plotting-plotaccessor)
- [ ] <a id="core-py-plotaccessor-init-l1021"></a>[`PlotAccessor.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L1021) (method)
- [ ] <a id="core-py-plotaccessor-get-call-args-l1025"></a>[`PlotAccessor._get_call_args`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L1025) (method)
- [ ] <a id="core-py-plotaccessor-call-l1130"></a>[`PlotAccessor.__call__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L1130) (method) · [`pandas.Series.plot.__call__`](../objects/pandas/Series.plot.md#series-plot-call) · [Other names](public.csv)
- [ ] <a id="core-py-plotaccessor-line-l1437"></a>[`PlotAccessor.line`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L1437) (method) · [`pandas.Series.plot.line`](../reference/series.md#series-plot-line) · [Other names](public.csv)
- [ ] <a id="core-py-plotaccessor-bar-l1552"></a>[`PlotAccessor.bar`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L1552) (method) · [`pandas.Series.plot.bar`](../reference/series.md#series-plot-bar) · [Other names](public.csv)
- [ ] <a id="core-py-plotaccessor-barh-l1698"></a>[`PlotAccessor.barh`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L1698) (method) · [`pandas.Series.plot.barh`](../reference/series.md#series-plot-barh) · [Other names](public.csv)
- [ ] <a id="core-py-plotaccessor-box-l1842"></a>[`PlotAccessor.box`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L1842) (method) · [`pandas.Series.plot.box`](../reference/series.md#series-plot-box) · [Other names](public.csv)
- [ ] <a id="core-py-plotaccessor-hist-l1907"></a>[`PlotAccessor.hist`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L1907) (method) · [`pandas.Series.plot.hist`](../reference/series.md#series-plot-hist) · [Other names](public.csv)
- [ ] <a id="core-py-plotaccessor-kde-l1968"></a>[`PlotAccessor.kde`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L1968) (method) · [`pandas.Series.plot.kde`](../reference/series.md#series-plot-kde) · [Other names](public.csv)
- [ ] <a id="core-py-plotaccessor-area-l2096"></a>[`PlotAccessor.area`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L2096) (method) · [`pandas.Series.plot.area`](../reference/series.md#series-plot-area) · [Other names](public.csv)
- [ ] <a id="core-py-plotaccessor-pie-l2183"></a>[`PlotAccessor.pie`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L2183) (method) · [`pandas.Series.plot.pie`](../reference/series.md#series-plot-pie) · [Other names](public.csv)
- [ ] <a id="core-py-plotaccessor-scatter-l2244"></a>[`PlotAccessor.scatter`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L2244) (method) · [`pandas.DataFrame.plot.scatter`](../reference/frame.md#dataframe-plot-scatter) · [Other names](public.csv)
- [ ] <a id="core-py-plotaccessor-hexbin-l2342"></a>[`PlotAccessor.hexbin`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L2342) (method) · [`pandas.DataFrame.plot.hexbin`](../reference/frame.md#dataframe-plot-hexbin) · [Other names](public.csv)
- [ ] <a id="core-py-load-backend-l2455"></a>[`_load_backend`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L2455) (function)
- [ ] <a id="core-py-get-plot-backend-l2522"></a>[`_get_plot_backend`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_core.py#L2522) (function)

<a id="section-pandas-plotting-misc-py"></a>

## `pandas/plotting/_misc.py`

<a id="file-pandas-plotting-misc-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py)

- [ ] <a id="misc-py-table-l32"></a>[`table`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py#L32) (function) · [`pandas.plotting.table`](../reference/plotting.md#plotting-table)
- [ ] <a id="misc-py-register-l86"></a>[`register`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py#L86) (function) · [`pandas.plotting.register_matplotlib_converters`](../reference/plotting.md#plotting-register-matplotlib-converters)
- [ ] <a id="misc-py-deregister-l133"></a>[`deregister`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py#L133) (function) · [`pandas.plotting.deregister_matplotlib_converters`](../reference/plotting.md#plotting-deregister-matplotlib-converters)
- [ ] <a id="misc-py-scatter-matrix-l178"></a>[`scatter_matrix`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py#L178) (function) · [`pandas.plotting.scatter_matrix`](../reference/plotting.md#plotting-scatter-matrix)
- [ ] <a id="misc-py-radviz-l275"></a>[`radviz`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py#L275) (function) · [`pandas.plotting.radviz`](../reference/plotting.md#plotting-radviz)
- [ ] <a id="misc-py-andrews-curves-l364"></a>[`andrews_curves`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py#L364) (function) · [`pandas.plotting.andrews_curves`](../reference/plotting.md#plotting-andrews-curves)
- [ ] <a id="misc-py-bootstrap-plot-l456"></a>[`bootstrap_plot`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py#L456) (function) · [`pandas.plotting.bootstrap_plot`](../reference/plotting.md#plotting-bootstrap-plot)
- [ ] <a id="misc-py-parallel-coordinates-l518"></a>[`parallel_coordinates`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py#L518) (function) · [`pandas.plotting.parallel_coordinates`](../reference/plotting.md#plotting-parallel-coordinates)
- [ ] <a id="misc-py-lag-plot-l626"></a>[`lag_plot`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py#L626) (function) · [`pandas.plotting.lag_plot`](../reference/plotting.md#plotting-lag-plot)
- [ ] <a id="misc-py-autocorrelation-plot-l682"></a>[`autocorrelation_plot`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py#L682) (function) · [`pandas.plotting.autocorrelation_plot`](../reference/plotting.md#plotting-autocorrelation-plot)
- [ ] <a id="misc-py-options-l732"></a>[`_Options`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py#L732) (class)
- [ ] <a id="misc-py-options-init-l768"></a>[`_Options.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py#L768) (method)
- [ ] <a id="misc-py-options-getitem-l771"></a>[`_Options.__getitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py#L771) (method) · [`pandas.plotting.plot_params.__getitem__`](../objects/plotting/plot_params.md#plotting-plot-params-getitem)
- [ ] <a id="misc-py-options-setitem-l777"></a>[`_Options.__setitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py#L777) (method) · [`pandas.plotting.plot_params.__setitem__`](../objects/plotting/plot_params.md#plotting-plot-params-setitem)
- [ ] <a id="misc-py-options-delitem-l781"></a>[`_Options.__delitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py#L781) (method) · [`pandas.plotting.plot_params.__delitem__`](../objects/plotting/plot_params.md#plotting-plot-params-delitem)
- [ ] <a id="misc-py-options-contains-l787"></a>[`_Options.__contains__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py#L787) (method) · [`pandas.plotting.plot_params.__contains__`](../objects/plotting/plot_params.md#plotting-plot-params-contains)
- [ ] <a id="misc-py-options-reset-l791"></a>[`_Options.reset`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py#L791) (method) · [`pandas.plotting.plot_params.reset`](../objects/plotting/plot_params.md#plotting-plot-params-reset)
- [ ] <a id="misc-py-options-get-canonical-key-l802"></a>[`_Options._get_canonical_key`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py#L802) (method)
- [ ] <a id="misc-py-options-use-l806"></a>[`_Options.use`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/plotting/_misc.py#L806) (method) · [`pandas.plotting.plot_params.use`](../objects/plotting/plot_params.md#plotting-plot-params-use)
