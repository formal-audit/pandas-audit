# `pandas.api.typing.Expanding`

[All topics](../../README.md) · [Owner](../../modules/pandas.api.typing.md#api-typing-expanding) · [Object index](../README.md) · [Audit guide](../../guide.md)

Enumerate valid prefix values and check that accumulation starts over at each group boundary. Vary minimum counts.

[Methods](#section-methods) · [Manual entries](#section-manual-entries) · [Properties and attributes](#section-properties-and-attributes) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-methods"></a>

## Methods

- [ ] <a id="api-typing-expanding-agg"></a>[`pandas.api.typing.Expanding.agg`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/expanding.py#L132) Enumerate eligible window members and minimum counts. Compare named and callable aggregations. Check output columns, repeated function names and the shape of each reduction. [Alias target](../../reference/window.md#api-typing-expanding-aggregate) · [Callbacks](../../interfaces/callbacks.md#api-typing-expanding-agg-func) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_api.py#L79)

<a id="section-manual-entries"></a>

## Manual entries

- [`pandas.api.typing.Expanding.aggregate`](../../reference/window.md#api-typing-expanding-aggregate)
- [`pandas.api.typing.Expanding.apply`](../../reference/window.md#api-typing-expanding-apply)
- [`pandas.api.typing.Expanding.corr`](../../reference/window.md#api-typing-expanding-corr)
- [`pandas.api.typing.Expanding.count`](../../reference/window.md#api-typing-expanding-count)
- [`pandas.api.typing.Expanding.cov`](../../reference/window.md#api-typing-expanding-cov)
- [`pandas.api.typing.Expanding.first`](../../reference/window.md#api-typing-expanding-first)
- [`pandas.api.typing.Expanding.kurt`](../../reference/window.md#api-typing-expanding-kurt)
- [`pandas.api.typing.Expanding.last`](../../reference/window.md#api-typing-expanding-last)
- [`pandas.api.typing.Expanding.max`](../../reference/window.md#api-typing-expanding-max)
- [`pandas.api.typing.Expanding.mean`](../../reference/window.md#api-typing-expanding-mean)
- [`pandas.api.typing.Expanding.median`](../../reference/window.md#api-typing-expanding-median)
- [`pandas.api.typing.Expanding.min`](../../reference/window.md#api-typing-expanding-min)
- [`pandas.api.typing.Expanding.nunique`](../../reference/window.md#api-typing-expanding-nunique)
- [`pandas.api.typing.Expanding.pipe`](../../reference/window.md#api-typing-expanding-pipe)
- [`pandas.api.typing.Expanding.quantile`](../../reference/window.md#api-typing-expanding-quantile)
- [`pandas.api.typing.Expanding.rank`](../../reference/window.md#api-typing-expanding-rank)
- [`pandas.api.typing.Expanding.sem`](../../reference/window.md#api-typing-expanding-sem)
- [`pandas.api.typing.Expanding.skew`](../../reference/window.md#api-typing-expanding-skew)
- [`pandas.api.typing.Expanding.std`](../../reference/window.md#api-typing-expanding-std)
- [`pandas.api.typing.Expanding.sum`](../../reference/window.md#api-typing-expanding-sum)
- [`pandas.api.typing.Expanding.var`](../../reference/window.md#api-typing-expanding-var)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="api-typing-expanding-center"></a>[`pandas.api.typing.Expanding.center`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L144) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_apply.py#L201)
- [ ] <a id="api-typing-expanding-closed"></a>[`pandas.api.typing.Expanding.closed`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L140) (observed) Test singleton intervals, included endpoints and large, signed or temporal bounds with exact arithmetic. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_groupby.py#L443)
- [ ] <a id="api-typing-expanding-exclusions"></a>[`pandas.api.typing.Expanding.exclusions`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L121) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/moments/test_moments_consistency_expanding.py#L9)
- [ ] <a id="api-typing-expanding-method"></a>[`pandas.api.typing.Expanding.method`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L146) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_numba.py#L431)
- [ ] <a id="api-typing-expanding-min-periods"></a>[`pandas.api.typing.Expanding.min_periods`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L143) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_api.py#L371)
- [ ] <a id="api-typing-expanding-ndim"></a>[`pandas.api.typing.Expanding.ndim`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L203) Compare dimensions with the axis lengths. Distinguish an empty axis from rows containing only missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/test_groupby_dropna.py#L633)
- [ ] <a id="api-typing-expanding-obj"></a>[`pandas.api.typing.Expanding.obj`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L138) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_groupby.py#L1303)
- [ ] <a id="api-typing-expanding-on"></a>[`pandas.api.typing.Expanding.on`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L139) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_groupby.py#L341)
- [ ] <a id="api-typing-expanding-step"></a>[`pandas.api.typing.Expanding.step`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L141) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_rolling.py#L97)
- [ ] <a id="api-typing-expanding-win-type"></a>[`pandas.api.typing.Expanding.win_type`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L145) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_win_type.py#L60)
- [ ] <a id="api-typing-expanding-window"></a>[`pandas.api.typing.Expanding.window`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L142) (observed) Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_base_indexer.py#L19)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="api-typing-expanding-getattr"></a>[`pandas.api.typing.Expanding.__getattr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L300) Check forwarding, name collisions and exceptions when an argument or attribute is absent. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/moments/test_moments_consistency_expanding.py#L9)
- [ ] <a id="api-typing-expanding-getitem"></a>[`pandas.api.typing.Expanding.__getitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L220) Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data. [Indexing](../../interfaces/indexing.md#api-typing-expanding-key) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/moments/test_moments_consistency_expanding.py#L9)
- [ ] <a id="api-typing-expanding-iter"></a>[`pandas.api.typing.Expanding.__iter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L325) Compare iteration order, labels and values with direct indexing, including duplicates and empty input. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/moments/test_moments_consistency_expanding.py#L9)
- [ ] <a id="api-typing-expanding-repr"></a>[`pandas.api.typing.Expanding.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/window/rolling.py#L313) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/moments/test_moments_consistency_expanding.py#L9)
- [ ] <a id="api-typing-expanding-internal-names"></a>[`pandas.api.typing.Expanding._internal_names`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L182) Exercise the hook through its caller. Check argument order, return type, ownership and fallback behavior. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/moments/test_moments_consistency_expanding.py#L9)
- [ ] <a id="api-typing-expanding-internal-names-set"></a>[`pandas.api.typing.Expanding._internal_names_set`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L183) Exercise the hook through its caller. Check argument order, return type, ownership and fallback behavior. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/moments/test_moments_consistency_expanding.py#L9)
