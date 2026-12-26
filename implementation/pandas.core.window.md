# `pandas.core.window`

[All topics](../README.md) · [Source index](README.md) · [Locations](../interfaces/locations.csv) · [Audit guide](../guide.md)

Check inputs, return values, state, errors and callers. Follow a linked spelling to review its public behavior.

[pandas/core/window/__init__.py](#section-pandas-core-window-init-py) · [pandas/core/window/common.py](#section-pandas-core-window-common-py) · [pandas/core/window/ewm.py](#section-pandas-core-window-ewm-py) · [pandas/core/window/expanding.py](#section-pandas-core-window-expanding-py) · [pandas/core/window/numba_.py](#section-pandas-core-window-numba-py) · [pandas/core/window/online.py](#section-pandas-core-window-online-py) · [pandas/core/window/rolling.py](#section-pandas-core-window-rolling-py)

<a id="section-pandas-core-window-init-py"></a>

## `pandas/core/window/__init__.py`

<a id="file-pandas-core-window-init-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/__init__.py)


<a id="section-pandas-core-window-common-py"></a>

## `pandas/core/window/common.py`

<a id="file-pandas-core-window-common-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/common.py)

- [ ] <a id="common-py-flex-binary-moment-l18"></a>[`flex_binary_moment`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/common.py#L18) (function)
- [ ] <a id="common-py-flex-binary-moment-dataframe-from-int-dict-l26"></a>[`flex_binary_moment.dataframe_from_int_dict`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/common.py#L26) (nested)
- [ ] <a id="common-py-zsqrt-l152"></a>[`zsqrt`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/common.py#L152) (function)
- [ ] <a id="common-py-prep-binary-l166"></a>[`prep_binary`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/common.py#L166) (function)

<a id="section-pandas-core-window-ewm-py"></a>

## `pandas/core/window/ewm.py`

<a id="file-pandas-core-window-ewm-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py)

- [ ] <a id="ewm-py-get-center-of-mass-l63"></a>[`get_center_of_mass`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L63) (function)
- [ ] <a id="ewm-py-calculate-deltas-l96"></a>[`_calculate_deltas`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L96) (function)
- [ ] <a id="ewm-py-exponentialmovingwindow-l127"></a>[`ExponentialMovingWindow`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L127) (class) · [`pandas.api.typing.ExponentialMovingWindow`](../modules/pandas.api.typing.md#api-typing-exponentialmovingwindow)
- [ ] <a id="ewm-py-exponentialmovingwindow-init-l324"></a>[`ExponentialMovingWindow.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L324) (method)
- [ ] <a id="ewm-py-exponentialmovingwindow-check-window-bounds-l400"></a>[`ExponentialMovingWindow._check_window_bounds`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L400) (method)
- [ ] <a id="ewm-py-exponentialmovingwindow-get-window-indexer-l407"></a>[`ExponentialMovingWindow._get_window_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L407) (method)
- [ ] <a id="ewm-py-exponentialmovingwindow-online-l413"></a>[`ExponentialMovingWindow.online`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L413) (method) · [`pandas.api.typing.ExponentialMovingWindow.online`](../objects/api.typing/ExponentialMovingWindow.md#api-typing-exponentialmovingwindow-online) · [Other names](public.csv)
- [ ] <a id="ewm-py-exponentialmovingwindow-aggregate-l454"></a>[`ExponentialMovingWindow.aggregate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L454) (method) · [`pandas.api.typing.ExponentialMovingWindow.aggregate`](../objects/api.typing/ExponentialMovingWindow.md#api-typing-exponentialmovingwindow-aggregate) · [Other names](public.csv)
- [ ] <a id="ewm-py-exponentialmovingwindow-mean-l536"></a>[`ExponentialMovingWindow.mean`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L536) (method) · [`pandas.api.typing.ExponentialMovingWindow.mean`](../reference/window.md#api-typing-exponentialmovingwindow-mean) · [Other names](public.csv)
- [ ] <a id="ewm-py-exponentialmovingwindow-sum-l626"></a>[`ExponentialMovingWindow.sum`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L626) (method) · [`pandas.api.typing.ExponentialMovingWindow.sum`](../reference/window.md#api-typing-exponentialmovingwindow-sum) · [Other names](public.csv)
- [ ] <a id="ewm-py-exponentialmovingwindow-std-l718"></a>[`ExponentialMovingWindow.std`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L718) (method) · [`pandas.api.typing.ExponentialMovingWindow.std`](../reference/window.md#api-typing-exponentialmovingwindow-std) · [Other names](public.csv)
- [ ] <a id="ewm-py-exponentialmovingwindow-var-l768"></a>[`ExponentialMovingWindow.var`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L768) (method) · [`pandas.api.typing.ExponentialMovingWindow.var`](../reference/window.md#api-typing-exponentialmovingwindow-var) · [Other names](public.csv)
- [ ] <a id="ewm-py-exponentialmovingwindow-var-var-func-l816"></a>[`ExponentialMovingWindow.var.var_func`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L816) (nested)
- [ ] <a id="ewm-py-exponentialmovingwindow-cov-l821"></a>[`ExponentialMovingWindow.cov`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L821) (method) · [`pandas.api.typing.ExponentialMovingWindow.cov`](../reference/window.md#api-typing-exponentialmovingwindow-cov) · [Other names](public.csv)
- [ ] <a id="ewm-py-exponentialmovingwindow-cov-cov-func-l882"></a>[`ExponentialMovingWindow.cov.cov_func`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L882) (nested)
- [ ] <a id="ewm-py-exponentialmovingwindow-corr-l917"></a>[`ExponentialMovingWindow.corr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L917) (method) · [`pandas.api.typing.ExponentialMovingWindow.corr`](../reference/window.md#api-typing-exponentialmovingwindow-corr) · [Other names](public.csv)
- [ ] <a id="ewm-py-exponentialmovingwindow-corr-cov-func-l975"></a>[`ExponentialMovingWindow.corr.cov_func`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L975) (nested)
- [ ] <a id="ewm-py-exponentialmovingwindow-corr-cov-func-cov-l992"></a>[`ExponentialMovingWindow.corr.cov_func._cov`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L992) (nested)
- [ ] <a id="ewm-py-exponentialmovingwindowgroupby-l1018"></a>[`ExponentialMovingWindowGroupBy`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L1018) (class) · [`pandas.api.typing.ExponentialMovingWindowGroupBy`](../modules/pandas.api.typing.md#api-typing-exponentialmovingwindowgroupby)
- [ ] <a id="ewm-py-exponentialmovingwindowgroupby-init-l1025"></a>[`ExponentialMovingWindowGroupBy.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L1025) (method)
- [ ] <a id="ewm-py-exponentialmovingwindowgroupby-get-window-indexer-l1036"></a>[`ExponentialMovingWindowGroupBy._get_window_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L1036) (method)
- [ ] <a id="ewm-py-onlineexponentialmovingwindow-l1051"></a>[`OnlineExponentialMovingWindow`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L1051) (class)
- [ ] <a id="ewm-py-onlineexponentialmovingwindow-init-l1052"></a>[`OnlineExponentialMovingWindow.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L1052) (method)
- [ ] <a id="ewm-py-onlineexponentialmovingwindow-reset-l1091"></a>[`OnlineExponentialMovingWindow.reset`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L1091) (method)
- [ ] <a id="ewm-py-onlineexponentialmovingwindow-aggregate-l1097"></a>[`OnlineExponentialMovingWindow.aggregate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L1097) (method)
- [ ] <a id="ewm-py-onlineexponentialmovingwindow-std-l1100"></a>[`OnlineExponentialMovingWindow.std`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L1100) (method)
- [ ] <a id="ewm-py-onlineexponentialmovingwindow-corr-l1103"></a>[`OnlineExponentialMovingWindow.corr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L1103) (method)
- [ ] <a id="ewm-py-onlineexponentialmovingwindow-cov-l1111"></a>[`OnlineExponentialMovingWindow.cov`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L1111) (method)
- [ ] <a id="ewm-py-onlineexponentialmovingwindow-var-l1120"></a>[`OnlineExponentialMovingWindow.var`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L1120) (method)
- [ ] <a id="ewm-py-onlineexponentialmovingwindow-mean-l1123"></a>[`OnlineExponentialMovingWindow.mean`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/ewm.py#L1123) (method)

<a id="section-pandas-core-window-expanding-py"></a>

## `pandas/core/window/expanding.py`

<a id="file-pandas-core-window-expanding-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py)

- [ ] <a id="expanding-py-expanding-l43"></a>[`Expanding`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L43) (class) · [`pandas.api.typing.Expanding`](../modules/pandas.api.typing.md#api-typing-expanding)
- [ ] <a id="expanding-py-expanding-init-l112"></a>[`Expanding.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L112) (method)
- [ ] <a id="expanding-py-expanding-get-window-indexer-l126"></a>[`Expanding._get_window_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L126) (method)
- [ ] <a id="expanding-py-expanding-aggregate-l132"></a>[`Expanding.aggregate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L132) (method) · [`pandas.api.typing.Expanding.aggregate`](../reference/window.md#api-typing-expanding-aggregate) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-count-l217"></a>[`Expanding.count`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L217) (method) · [`pandas.api.typing.Expanding.count`](../reference/window.md#api-typing-expanding-count) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-apply-l254"></a>[`Expanding.apply`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L254) (method) · [`pandas.api.typing.Expanding.apply`](../reference/window.md#api-typing-expanding-apply) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-pipe-l339"></a>[`Expanding.pipe`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L339) (method)
- [ ] <a id="expanding-py-expanding-pipe-l347"></a>[`Expanding.pipe`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L347) (method)
- [ ] <a id="expanding-py-expanding-pipe-l355"></a>[`Expanding.pipe`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L355) (method) · [`pandas.api.typing.Expanding.pipe`](../reference/window.md#api-typing-expanding-pipe) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-sum-l440"></a>[`Expanding.sum`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L440) (method) · [`pandas.api.typing.Expanding.sum`](../reference/window.md#api-typing-expanding-sum) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-max-l503"></a>[`Expanding.max`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L503) (method) · [`pandas.api.typing.Expanding.max`](../reference/window.md#api-typing-expanding-max) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-min-l566"></a>[`Expanding.min`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L566) (method) · [`pandas.api.typing.Expanding.min`](../reference/window.md#api-typing-expanding-min) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-mean-l629"></a>[`Expanding.mean`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L629) (method) · [`pandas.api.typing.Expanding.mean`](../reference/window.md#api-typing-expanding-mean) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-median-l692"></a>[`Expanding.median`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L692) (method) · [`pandas.api.typing.Expanding.median`](../reference/window.md#api-typing-expanding-median) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-std-l755"></a>[`Expanding.std`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L755) (method) · [`pandas.api.typing.Expanding.std`](../reference/window.md#api-typing-expanding-std) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-var-l832"></a>[`Expanding.var`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L832) (method) · [`pandas.api.typing.Expanding.var`](../reference/window.md#api-typing-expanding-var) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-sem-l909"></a>[`Expanding.sem`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L909) (method) · [`pandas.api.typing.Expanding.sem`](../reference/window.md#api-typing-expanding-sem) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-skew-l954"></a>[`Expanding.skew`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L954) (method) · [`pandas.api.typing.Expanding.skew`](../reference/window.md#api-typing-expanding-skew) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-kurt-l996"></a>[`Expanding.kurt`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L996) (method) · [`pandas.api.typing.Expanding.kurt`](../reference/window.md#api-typing-expanding-kurt) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-first-l1047"></a>[`Expanding.first`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L1047) (method) · [`pandas.api.typing.Expanding.first`](../reference/window.md#api-typing-expanding-first) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-last-l1085"></a>[`Expanding.last`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L1085) (method) · [`pandas.api.typing.Expanding.last`](../reference/window.md#api-typing-expanding-last) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-quantile-l1123"></a>[`Expanding.quantile`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L1123) (method) · [`pandas.api.typing.Expanding.quantile`](../reference/window.md#api-typing-expanding-quantile) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-rank-l1185"></a>[`Expanding.rank`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L1185) (method) · [`pandas.api.typing.Expanding.rank`](../reference/window.md#api-typing-expanding-rank) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-nunique-l1264"></a>[`Expanding.nunique`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L1264) (method) · [`pandas.api.typing.Expanding.nunique`](../reference/window.md#api-typing-expanding-nunique) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-cov-l1306"></a>[`Expanding.cov`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L1306) (method) · [`pandas.api.typing.Expanding.cov`](../reference/window.md#api-typing-expanding-cov) · [Other names](public.csv)
- [ ] <a id="expanding-py-expanding-corr-l1368"></a>[`Expanding.corr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L1368) (method) · [`pandas.api.typing.Expanding.corr`](../reference/window.md#api-typing-expanding-corr) · [Other names](public.csv)
- [ ] <a id="expanding-py-expandinggroupby-l1456"></a>[`ExpandingGroupBy`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L1456) (class) · [`pandas.api.typing.ExpandingGroupBy`](../modules/pandas.api.typing.md#api-typing-expandinggroupby)
- [ ] <a id="expanding-py-expandinggroupby-get-window-indexer-l1463"></a>[`ExpandingGroupBy._get_window_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L1463) (method)

<a id="section-pandas-core-window-numba-py"></a>

## `pandas/core/window/numba_.py`

<a id="file-pandas-core-window-numba-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/numba_.py)

- [ ] <a id="numba-py-generate-numba-apply-func-l22"></a>[`generate_numba_apply_func`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/numba_.py#L22) (function)
- [ ] <a id="numba-py-generate-numba-apply-func-roll-apply-l56"></a>[`generate_numba_apply_func.roll_apply`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/numba_.py#L56) (nested)
- [ ] <a id="numba-py-generate-numba-ewm-func-l79"></a>[`generate_numba_ewm_func`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/numba_.py#L79) (function)
- [ ] <a id="numba-py-generate-numba-ewm-func-ewm-l117"></a>[`generate_numba_ewm_func.ewm`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/numba_.py#L117) (nested)
- [ ] <a id="numba-py-generate-numba-table-func-l180"></a>[`generate_numba_table_func`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/numba_.py#L180) (function)
- [ ] <a id="numba-py-generate-numba-table-func-roll-table-l214"></a>[`generate_numba_table_func.roll_table`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/numba_.py#L214) (nested)
- [ ] <a id="numba-py-generate-manual-numpy-nan-agg-with-axis-l242"></a>[`generate_manual_numpy_nan_agg_with_axis`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/numba_.py#L242) (function)
- [ ] <a id="numba-py-generate-manual-numpy-nan-agg-with-axis-nan-agg-with-axis-l253"></a>[`generate_manual_numpy_nan_agg_with_axis.nan_agg_with_axis`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/numba_.py#L253) (nested)
- [ ] <a id="numba-py-generate-numba-ewm-table-func-l264"></a>[`generate_numba_ewm_table_func`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/numba_.py#L264) (function)
- [ ] <a id="numba-py-generate-numba-ewm-table-func-ewm-table-l302"></a>[`generate_numba_ewm_table_func.ewm_table`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/numba_.py#L302) (nested)

<a id="section-pandas-core-window-online-py"></a>

## `pandas/core/window/online.py`

<a id="file-pandas-core-window-online-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/online.py)

- [ ] <a id="online-py-generate-online-numba-ewma-func-l15"></a>[`generate_online_numba_ewma_func`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/online.py#L15) (function)
- [ ] <a id="online-py-generate-online-numba-ewma-func-online-ewma-l43"></a>[`generate_online_numba_ewma_func.online_ewma`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/online.py#L43) (nested)
- [ ] <a id="online-py-ewmmeanstate-l94"></a>[`EWMMeanState`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/online.py#L94) (class)
- [ ] <a id="online-py-ewmmeanstate-init-l95"></a>[`EWMMeanState.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/online.py#L95) (method)
- [ ] <a id="online-py-ewmmeanstate-run-ewm-l111"></a>[`EWMMeanState.run_ewm`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/online.py#L111) (method)
- [ ] <a id="online-py-ewmmeanstate-reset-l135"></a>[`EWMMeanState.reset`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/online.py#L135) (method)

<a id="section-pandas-core-window-rolling-py"></a>

## `pandas/core/window/rolling.py`

<a id="file-pandas-core-window-rolling-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py)

- [ ] <a id="rolling-py-basewindow-l117"></a>[`BaseWindow`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L117) (class)
- [ ] <a id="rolling-py-basewindow-init-l124"></a>[`BaseWindow.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L124) (method)
- [ ] <a id="rolling-py-basewindow-validate-l163"></a>[`BaseWindow._validate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L163) (method)
- [ ] <a id="rolling-py-basewindow-check-window-bounds-l206"></a>[`BaseWindow._check_window_bounds`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L206) (method)
- [ ] <a id="rolling-py-basewindow-slice-axis-for-step-l221"></a>[`BaseWindow._slice_axis_for_step`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L221) (method)
- [ ] <a id="rolling-py-basewindow-validate-numeric-only-l231"></a>[`BaseWindow._validate_numeric_only`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L231) (method)
- [ ] <a id="rolling-py-basewindow-make-numeric-only-l251"></a>[`BaseWindow._make_numeric_only`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L251) (method)
- [ ] <a id="rolling-py-basewindow-create-data-l265"></a>[`BaseWindow._create_data`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L265) (method)
- [ ] <a id="rolling-py-basewindow-gotitem-l276"></a>[`BaseWindow._gotitem`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L276) (method)
- [ ] <a id="rolling-py-basewindow-getattr-l300"></a>[`BaseWindow.__getattr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L300) (method) · [`pandas.api.typing.Window.__getattr__`](../objects/api.typing/Window.md#api-typing-window-getattr) · [Other names](public.csv)
- [ ] <a id="rolling-py-basewindow-dir-additions-l310"></a>[`BaseWindow._dir_additions`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L310) (method)
- [ ] <a id="rolling-py-basewindow-repr-l313"></a>[`BaseWindow.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L313) (method) · [`pandas.api.typing.Window.__repr__`](../objects/api.typing/Window.md#api-typing-window-repr) · [Other names](public.csv)
- [ ] <a id="rolling-py-basewindow-iter-l325"></a>[`BaseWindow.__iter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L325) (method) · [`pandas.api.typing.Window.__iter__`](../objects/api.typing/Window.md#api-typing-window-iter) · [Other names](public.csv)
- [ ] <a id="rolling-py-basewindow-prep-values-l343"></a>[`BaseWindow._prep_values`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L343) (method)
- [ ] <a id="rolling-py-basewindow-insert-on-column-l371"></a>[`BaseWindow._insert_on_column`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L371) (method)
- [ ] <a id="rolling-py-basewindow-index-array-l397"></a>[`BaseWindow._index_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L397) (method)
- [ ] <a id="rolling-py-basewindow-resolve-output-l405"></a>[`BaseWindow._resolve_output`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L405) (method)
- [ ] <a id="rolling-py-basewindow-get-window-indexer-l415"></a>[`BaseWindow._get_window_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L415) (method)
- [ ] <a id="rolling-py-basewindow-apply-series-l429"></a>[`BaseWindow._apply_series`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L429) (method)
- [ ] <a id="rolling-py-basewindow-apply-columnwise-l449"></a>[`BaseWindow._apply_columnwise`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L449) (method)
- [ ] <a id="rolling-py-basewindow-apply-tablewise-l496"></a>[`BaseWindow._apply_tablewise`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L496) (method)
- [ ] <a id="rolling-py-basewindow-apply-pairwise-l520"></a>[`BaseWindow._apply_pairwise`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L520) (method)
- [ ] <a id="rolling-py-basewindow-apply-l543"></a>[`BaseWindow._apply`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L543) (method)
- [ ] <a id="rolling-py-basewindow-apply-homogeneous-func-l576"></a>[`BaseWindow._apply.homogeneous_func`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L576) (nested)
- [ ] <a id="rolling-py-basewindow-apply-homogeneous-func-calc-l582"></a>[`BaseWindow._apply.homogeneous_func.calc`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L582) (nested)
- [ ] <a id="rolling-py-basewindow-numba-apply-l604"></a>[`BaseWindow._numba_apply`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L604) (method)
- [ ] <a id="rolling-py-basewindow-aggregate-l652"></a>[`BaseWindow.aggregate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L652) (method)
- [ ] <a id="rolling-py-basewindowgroupby-l665"></a>[`BaseWindowGroupBy`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L665) (class)
- [ ] <a id="rolling-py-basewindowgroupby-init-l674"></a>[`BaseWindowGroupBy.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L674) (method)
- [ ] <a id="rolling-py-basewindowgroupby-apply-l697"></a>[`BaseWindowGroupBy._apply`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L697) (method)
- [ ] <a id="rolling-py-basewindowgroupby-apply-pairwise-l758"></a>[`BaseWindowGroupBy._apply_pairwise`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L758) (method)
- [ ] <a id="rolling-py-basewindowgroupby-create-data-l842"></a>[`BaseWindowGroupBy._create_data`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L842) (method)
- [ ] <a id="rolling-py-basewindowgroupby-gotitem-l856"></a>[`BaseWindowGroupBy._gotitem`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L856) (method)
- [ ] <a id="rolling-py-window-l867"></a>[`Window`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L867) (class) · [`pandas.api.typing.Window`](../modules/pandas.api.typing.md#api-typing-window)
- [ ] <a id="rolling-py-window-validate-l1133"></a>[`Window._validate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1133) (method)
- [ ] <a id="rolling-py-window-center-window-l1155"></a>[`Window._center_window`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1155) (method)
- [ ] <a id="rolling-py-window-apply-l1164"></a>[`Window._apply`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1164) (method)
- [ ] <a id="rolling-py-window-apply-homogeneous-func-l1198"></a>[`Window._apply.homogeneous_func`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1198) (nested)
- [ ] <a id="rolling-py-window-apply-homogeneous-func-calc-l1204"></a>[`Window._apply.homogeneous_func.calc`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1204) (nested)
- [ ] <a id="rolling-py-window-aggregate-l1226"></a>[`Window.aggregate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1226) (method) · [`pandas.api.typing.Window.aggregate`](../objects/api.typing/Window.md#api-typing-window-aggregate) · [Other names](public.csv)
- [ ] <a id="rolling-py-window-sum-l1307"></a>[`Window.sum`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1307) (method) · [`pandas.api.typing.Window.sum`](../reference/window.md#api-typing-window-sum)
- [ ] <a id="rolling-py-window-mean-l1369"></a>[`Window.mean`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1369) (method) · [`pandas.api.typing.Window.mean`](../reference/window.md#api-typing-window-mean)
- [ ] <a id="rolling-py-window-var-l1430"></a>[`Window.var`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1430) (method) · [`pandas.api.typing.Window.var`](../reference/window.md#api-typing-window-var)
- [ ] <a id="rolling-py-window-std-l1487"></a>[`Window.std`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1487) (method) · [`pandas.api.typing.Window.std`](../reference/window.md#api-typing-window-std)
- [ ] <a id="rolling-py-rollingandexpandingmixin-l1545"></a>[`RollingAndExpandingMixin`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1545) (class)
- [ ] <a id="rolling-py-rollingandexpandingmixin-count-l1546"></a>[`RollingAndExpandingMixin.count`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1546) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-apply-l1550"></a>[`RollingAndExpandingMixin.apply`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1550) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-generate-cython-apply-func-l1595"></a>[`RollingAndExpandingMixin._generate_cython_apply_func`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1595) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-generate-cython-apply-func-apply-func-l1612"></a>[`RollingAndExpandingMixin._generate_cython_apply_func.apply_func`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1612) (nested)
- [ ] <a id="rolling-py-rollingandexpandingmixin-pipe-l1621"></a>[`RollingAndExpandingMixin.pipe`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1621) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-pipe-l1629"></a>[`RollingAndExpandingMixin.pipe`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1629) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-pipe-l1636"></a>[`RollingAndExpandingMixin.pipe`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1636) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-sum-l1644"></a>[`RollingAndExpandingMixin.sum`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1644) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-max-l1666"></a>[`RollingAndExpandingMixin.max`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1666) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-min-l1688"></a>[`RollingAndExpandingMixin.min`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1688) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-mean-l1710"></a>[`RollingAndExpandingMixin.mean`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1710) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-median-l1732"></a>[`RollingAndExpandingMixin.median`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1732) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-std-l1753"></a>[`RollingAndExpandingMixin.std`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1753) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-std-zsqrt-func-l1768"></a>[`RollingAndExpandingMixin.std.zsqrt_func`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1768) (nested)
- [ ] <a id="rolling-py-rollingandexpandingmixin-var-l1777"></a>[`RollingAndExpandingMixin.var`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1777) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-skew-l1797"></a>[`RollingAndExpandingMixin.skew`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1797) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-sem-l1805"></a>[`RollingAndExpandingMixin.sem`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1805) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-kurt-l1812"></a>[`RollingAndExpandingMixin.kurt`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1812) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-first-l1820"></a>[`RollingAndExpandingMixin.first`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1820) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-last-l1828"></a>[`RollingAndExpandingMixin.last`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1828) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-quantile-l1836"></a>[`RollingAndExpandingMixin.quantile`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1836) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-rank-l1855"></a>[`RollingAndExpandingMixin.rank`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1855) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-nunique-l1871"></a>[`RollingAndExpandingMixin.nunique`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1871) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-cov-l1881"></a>[`RollingAndExpandingMixin.cov`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1881) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-cov-cov-func-l1894"></a>[`RollingAndExpandingMixin.cov.cov_func`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1894) (nested)
- [ ] <a id="rolling-py-rollingandexpandingmixin-corr-l1921"></a>[`RollingAndExpandingMixin.corr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1921) (method)
- [ ] <a id="rolling-py-rollingandexpandingmixin-corr-corr-func-l1934"></a>[`RollingAndExpandingMixin.corr.corr_func`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1934) (nested)
- [ ] <a id="rolling-py-rolling-l1963"></a>[`Rolling`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1963) (class) · [`pandas.api.typing.Rolling`](../modules/pandas.api.typing.md#api-typing-rolling)
- [ ] <a id="rolling-py-rolling-validate-l1975"></a>[`Rolling._validate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1975) (method)
- [ ] <a id="rolling-py-rolling-validate-datetimelike-monotonic-l2024"></a>[`Rolling._validate_datetimelike_monotonic`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L2024) (method)
- [ ] <a id="rolling-py-rolling-raise-monotonic-error-l2034"></a>[`Rolling._raise_monotonic_error`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L2034) (method)
- [ ] <a id="rolling-py-rolling-aggregate-l2040"></a>[`Rolling.aggregate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L2040) (method) · [`pandas.api.typing.Rolling.aggregate`](../reference/window.md#api-typing-rolling-aggregate) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-count-l2126"></a>[`Rolling.count`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L2126) (method) · [`pandas.api.typing.Rolling.count`](../reference/window.md#api-typing-rolling-count) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-apply-l2174"></a>[`Rolling.apply`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L2174) (method) · [`pandas.api.typing.Rolling.apply`](../reference/window.md#api-typing-rolling-apply) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-pipe-l2291"></a>[`Rolling.pipe`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L2291) (method)
- [ ] <a id="rolling-py-rolling-pipe-l2299"></a>[`Rolling.pipe`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L2299) (method)
- [ ] <a id="rolling-py-rolling-pipe-l2307"></a>[`Rolling.pipe`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L2307) (method) · [`pandas.api.typing.Rolling.pipe`](../reference/window.md#api-typing-rolling-pipe) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-sum-l2393"></a>[`Rolling.sum`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L2393) (method) · [`pandas.api.typing.Rolling.sum`](../reference/window.md#api-typing-rolling-sum) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-max-l2493"></a>[`Rolling.max`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L2493) (method) · [`pandas.api.typing.Rolling.max`](../reference/window.md#api-typing-rolling-max) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-min-l2566"></a>[`Rolling.min`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L2566) (method) · [`pandas.api.typing.Rolling.min`](../reference/window.md#api-typing-rolling-min) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-mean-l2634"></a>[`Rolling.mean`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L2634) (method) · [`pandas.api.typing.Rolling.mean`](../reference/window.md#api-typing-rolling-mean) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-median-l2709"></a>[`Rolling.median`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L2709) (method) · [`pandas.api.typing.Rolling.median`](../reference/window.md#api-typing-rolling-median) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-std-l2778"></a>[`Rolling.std`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L2778) (method) · [`pandas.api.typing.Rolling.std`](../reference/window.md#api-typing-rolling-std) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-var-l2855"></a>[`Rolling.var`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L2855) (method) · [`pandas.api.typing.Rolling.var`](../reference/window.md#api-typing-rolling-var) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-skew-l2932"></a>[`Rolling.skew`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L2932) (method) · [`pandas.api.typing.Rolling.skew`](../reference/window.md#api-typing-rolling-skew) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-sem-l2976"></a>[`Rolling.sem`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L2976) (method) · [`pandas.api.typing.Rolling.sem`](../reference/window.md#api-typing-rolling-sem) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-kurt-l3024"></a>[`Rolling.kurt`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L3024) (method) · [`pandas.api.typing.Rolling.kurt`](../reference/window.md#api-typing-rolling-kurt) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-first-l3076"></a>[`Rolling.first`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L3076) (method) · [`pandas.api.typing.Rolling.first`](../reference/window.md#api-typing-rolling-first) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-last-l3114"></a>[`Rolling.last`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L3114) (method) · [`pandas.api.typing.Rolling.last`](../reference/window.md#api-typing-rolling-last) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-quantile-l3152"></a>[`Rolling.quantile`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L3152) (method) · [`pandas.api.typing.Rolling.quantile`](../reference/window.md#api-typing-rolling-quantile) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-rank-l3219"></a>[`Rolling.rank`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L3219) (method) · [`pandas.api.typing.Rolling.rank`](../reference/window.md#api-typing-rolling-rank) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-nunique-l3300"></a>[`Rolling.nunique`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L3300) (method) · [`pandas.api.typing.Rolling.nunique`](../reference/window.md#api-typing-rolling-nunique) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-cov-l3344"></a>[`Rolling.cov`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L3344) (method) · [`pandas.api.typing.Rolling.cov`](../reference/window.md#api-typing-rolling-cov) · [Other names](public.csv)
- [ ] <a id="rolling-py-rolling-corr-l3409"></a>[`Rolling.corr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L3409) (method) · [`pandas.api.typing.Rolling.corr`](../reference/window.md#api-typing-rolling-corr) · [Other names](public.csv)
- [ ] <a id="rolling-py-rollinggroupby-l3548"></a>[`RollingGroupBy`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L3548) (class) · [`pandas.api.typing.RollingGroupBy`](../modules/pandas.api.typing.md#api-typing-rollinggroupby)
- [ ] <a id="rolling-py-rollinggroupby-get-window-indexer-l3555"></a>[`RollingGroupBy._get_window_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L3555) (method)
- [ ] <a id="rolling-py-rollinggroupby-validate-datetimelike-monotonic-l3590"></a>[`RollingGroupBy._validate_datetimelike_monotonic`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L3590) (method)
