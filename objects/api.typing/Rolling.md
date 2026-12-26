# `pandas.api.typing.Rolling`

[All topics](../../README.md) · [Owner](../../modules/pandas.api.typing.md#api-typing-rolling) · [Object index](../README.md) · [Audit guide](../../guide.md)

Build through rolling and list the rows in each window. Verify group boundaries, index labels, minimum counts and custom bounds.

[Methods](#section-methods) · [Manual entries](#section-manual-entries) · [Properties and attributes](#section-properties-and-attributes) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-methods"></a>

## Methods

- [ ] <a id="api-typing-rolling-agg"></a>[`pandas.api.typing.Rolling.agg`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L2040) Enumerate eligible window members and minimum counts. Compare named and callable aggregations. Check output columns, repeated function names and the shape of each reduction. [Alias target](../../reference/window.md#api-typing-rolling-aggregate) · [Callbacks](../../interfaces/callbacks.md#api-typing-rolling-agg-func) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_api.py#L134)

<a id="section-manual-entries"></a>

## Manual entries

- [`pandas.api.typing.Rolling.aggregate`](../../reference/window.md#api-typing-rolling-aggregate)
- [`pandas.api.typing.Rolling.apply`](../../reference/window.md#api-typing-rolling-apply)
- [`pandas.api.typing.Rolling.corr`](../../reference/window.md#api-typing-rolling-corr)
- [`pandas.api.typing.Rolling.count`](../../reference/window.md#api-typing-rolling-count)
- [`pandas.api.typing.Rolling.cov`](../../reference/window.md#api-typing-rolling-cov)
- [`pandas.api.typing.Rolling.first`](../../reference/window.md#api-typing-rolling-first)
- [`pandas.api.typing.Rolling.kurt`](../../reference/window.md#api-typing-rolling-kurt)
- [`pandas.api.typing.Rolling.last`](../../reference/window.md#api-typing-rolling-last)
- [`pandas.api.typing.Rolling.max`](../../reference/window.md#api-typing-rolling-max)
- [`pandas.api.typing.Rolling.mean`](../../reference/window.md#api-typing-rolling-mean)
- [`pandas.api.typing.Rolling.median`](../../reference/window.md#api-typing-rolling-median)
- [`pandas.api.typing.Rolling.min`](../../reference/window.md#api-typing-rolling-min)
- [`pandas.api.typing.Rolling.nunique`](../../reference/window.md#api-typing-rolling-nunique)
- [`pandas.api.typing.Rolling.pipe`](../../reference/window.md#api-typing-rolling-pipe)
- [`pandas.api.typing.Rolling.quantile`](../../reference/window.md#api-typing-rolling-quantile)
- [`pandas.api.typing.Rolling.rank`](../../reference/window.md#api-typing-rolling-rank)
- [`pandas.api.typing.Rolling.sem`](../../reference/window.md#api-typing-rolling-sem)
- [`pandas.api.typing.Rolling.skew`](../../reference/window.md#api-typing-rolling-skew)
- [`pandas.api.typing.Rolling.std`](../../reference/window.md#api-typing-rolling-std)
- [`pandas.api.typing.Rolling.sum`](../../reference/window.md#api-typing-rolling-sum)
- [`pandas.api.typing.Rolling.var`](../../reference/window.md#api-typing-rolling-var)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="api-typing-rolling-center"></a>[`pandas.api.typing.Rolling.center`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L144) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_apply.py#L201)
- [ ] <a id="api-typing-rolling-closed"></a>[`pandas.api.typing.Rolling.closed`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L140) (observed) Test singleton intervals, included endpoints and large, signed or temporal bounds with exact arithmetic. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_groupby.py#L443)
- [ ] <a id="api-typing-rolling-exclusions"></a>[`pandas.api.typing.Rolling.exclusions`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L121) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/moments/test_moments_consistency_rolling.py#L15)
- [ ] <a id="api-typing-rolling-method"></a>[`pandas.api.typing.Rolling.method`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L146) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_numba.py#L431)
- [ ] <a id="api-typing-rolling-min-periods"></a>[`pandas.api.typing.Rolling.min_periods`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L2011) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_api.py#L371)
- [ ] <a id="api-typing-rolling-ndim"></a>[`pandas.api.typing.Rolling.ndim`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L203) Compare dimensions with the axis lengths. Distinguish an empty axis from rows containing only missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/test_groupby_dropna.py#L633)
- [ ] <a id="api-typing-rolling-obj"></a>[`pandas.api.typing.Rolling.obj`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L138) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_groupby.py#L1303)
- [ ] <a id="api-typing-rolling-on"></a>[`pandas.api.typing.Rolling.on`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L139) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_groupby.py#L341)
- [ ] <a id="api-typing-rolling-step"></a>[`pandas.api.typing.Rolling.step`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L141) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_rolling.py#L97)
- [ ] <a id="api-typing-rolling-win-type"></a>[`pandas.api.typing.Rolling.win_type`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L145) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_win_type.py#L148)
- [ ] <a id="api-typing-rolling-window"></a>[`pandas.api.typing.Rolling.window`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L142) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_base_indexer.py#L19)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="api-typing-rolling-getattr"></a>[`pandas.api.typing.Rolling.__getattr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L300) Check forwarding, name collisions and exceptions when an argument or attribute is absent. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/moments/test_moments_consistency_rolling.py#L15)
- [ ] <a id="api-typing-rolling-getitem"></a>[`pandas.api.typing.Rolling.__getitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L220) Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data. [Indexing](../../interfaces/indexing.md#api-typing-rolling-key) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/moments/test_moments_consistency_rolling.py#L15)
- [ ] <a id="api-typing-rolling-iter"></a>[`pandas.api.typing.Rolling.__iter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L325) Compare iteration order, labels and values with direct indexing, including duplicates and empty input. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/moments/test_moments_consistency_rolling.py#L15)
- [ ] <a id="api-typing-rolling-repr"></a>[`pandas.api.typing.Rolling.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L313) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/moments/test_moments_consistency_rolling.py#L15)
- [ ] <a id="api-typing-rolling-internal-names"></a>[`pandas.api.typing.Rolling._internal_names`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L182) Exercise the hook through its caller. Check argument order, return type, ownership and fallback behavior. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/moments/test_moments_consistency_rolling.py#L15)
- [ ] <a id="api-typing-rolling-internal-names-set"></a>[`pandas.api.typing.Rolling._internal_names_set`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L183) Exercise the hook through its caller. Check argument order, return type, ownership and fallback behavior. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/moments/test_moments_consistency_rolling.py#L15)
