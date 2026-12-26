# `pandas.api.typing.Window`

[All topics](../../README.md) · [Owner](../../modules/pandas.api.typing.md#api-typing-window) · [Object index](../README.md) · [Audit guide](../../guide.md)

Inspect the window weights given to the weighted rolling calculation. Compare normalization and boundary handling with a direct calculation.

[Methods](#section-methods) · [Properties and attributes](#section-properties-and-attributes) · [Manual entries](#section-manual-entries) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-methods"></a>

## Methods

- [ ] <a id="api-typing-window-agg"></a>[`pandas.api.typing.Window.agg`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1226) Enumerate eligible window members and minimum counts. Compare named and callable aggregations. Check output columns, repeated function names and the shape of each reduction. [Alias target](#api-typing-window-aggregate) · [Callbacks](../../interfaces/callbacks.md#api-typing-window-agg-func) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_win_type.py#L75)
- [ ] <a id="api-typing-window-aggregate"></a>[`pandas.api.typing.Window.aggregate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L1226) Enumerate eligible window members and minimum counts. Compare named and callable aggregations. Check output columns, repeated function names and the shape of each reduction. [Callbacks](../../interfaces/callbacks.md#api-typing-window-aggregate-func) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_win_type.py#L111)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="api-typing-window-center"></a>[`pandas.api.typing.Window.center`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L144) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_apply.py#L201)
- [ ] <a id="api-typing-window-closed"></a>[`pandas.api.typing.Window.closed`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L140) (observed) Test singleton intervals, included endpoints and large, signed or temporal bounds with exact arithmetic. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_groupby.py#L443)
- [ ] <a id="api-typing-window-exclusions"></a>[`pandas.api.typing.Window.exclusions`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L121) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_base_indexer.py#L19)
- [ ] <a id="api-typing-window-method"></a>[`pandas.api.typing.Window.method`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L146) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_numba.py#L431)
- [ ] <a id="api-typing-window-min-periods"></a>[`pandas.api.typing.Window.min_periods`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L143) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_api.py#L371)
- [ ] <a id="api-typing-window-ndim"></a>[`pandas.api.typing.Window.ndim`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L203) Compare dimensions with the axis lengths. Distinguish an empty axis from rows containing only missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/test_groupby_dropna.py#L633)
- [ ] <a id="api-typing-window-obj"></a>[`pandas.api.typing.Window.obj`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L138) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_groupby.py#L1303)
- [ ] <a id="api-typing-window-on"></a>[`pandas.api.typing.Window.on`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L139) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_groupby.py#L341)
- [ ] <a id="api-typing-window-step"></a>[`pandas.api.typing.Window.step`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L141) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_rolling.py#L97)
- [ ] <a id="api-typing-window-win-type"></a>[`pandas.api.typing.Window.win_type`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L145) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_win_type.py#L60)
- [ ] <a id="api-typing-window-window"></a>[`pandas.api.typing.Window.window`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L142) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_base_indexer.py#L19)

<a id="section-manual-entries"></a>

## Manual entries

- [`pandas.api.typing.Window.mean`](../../reference/window.md#api-typing-window-mean)
- [`pandas.api.typing.Window.std`](../../reference/window.md#api-typing-window-std)
- [`pandas.api.typing.Window.sum`](../../reference/window.md#api-typing-window-sum)
- [`pandas.api.typing.Window.var`](../../reference/window.md#api-typing-window-var)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="api-typing-window-getattr"></a>[`pandas.api.typing.Window.__getattr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L300) Check forwarding, name collisions and exceptions when an argument or attribute is absent. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_base_indexer.py#L19)
- [ ] <a id="api-typing-window-getitem"></a>[`pandas.api.typing.Window.__getitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L220) Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_base_indexer.py#L19)
- [ ] <a id="api-typing-window-iter"></a>[`pandas.api.typing.Window.__iter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L325) Compare iteration order, labels and values with direct indexing, including duplicates and empty input. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_base_indexer.py#L19)
- [ ] <a id="api-typing-window-repr"></a>[`pandas.api.typing.Window.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L313) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_base_indexer.py#L19)
- [ ] <a id="api-typing-window-internal-names"></a>[`pandas.api.typing.Window._internal_names`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L182) Exercise the hook through its caller. Check argument order, return type, ownership and fallback behavior. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_base_indexer.py#L19)
- [ ] <a id="api-typing-window-internal-names-set"></a>[`pandas.api.typing.Window._internal_names_set`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L183) Exercise the hook through its caller. Check argument order, return type, ownership and fallback behavior. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_base_indexer.py#L19)
