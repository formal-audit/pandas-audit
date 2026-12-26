# `pandas.api.typing.Resampler`

[All topics](../../README.md) · [Owner](../../modules/pandas.api.typing.md#api-typing-resampler) · [Object index](../README.md) · [Audit guide](../../guide.md)

Derive time bin edges from the anchor, offset and closure. Check output labels, empty bins and missing times.

[Methods](#section-methods) · [Manual entries](#section-manual-entries) · [Properties and attributes](#section-properties-and-attributes) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-methods"></a>

## Methods

- [ ] <a id="api-typing-resampler-agg"></a>[`pandas.api.typing.Resampler.agg`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L346) Assign observations to time bins by hand, including exact boundaries. Compare named and callable aggregations. Check output columns, repeated function names and the shape of each reduction. [Alias target](../../reference/resampling.md#api-typing-resampler-aggregate) · [Callbacks](../../interfaces/callbacks.md#api-typing-resampler-agg-func) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_datetime_index.py#L1007)

<a id="section-manual-entries"></a>

## Manual entries

- [`pandas.api.typing.Resampler.aggregate`](../../reference/resampling.md#api-typing-resampler-aggregate)
- [`pandas.api.typing.Resampler.apply`](../../reference/resampling.md#api-typing-resampler-apply)
- [`pandas.api.typing.Resampler.asfreq`](../../reference/resampling.md#api-typing-resampler-asfreq)
- [`pandas.api.typing.Resampler.bfill`](../../reference/resampling.md#api-typing-resampler-bfill)
- [`pandas.api.typing.Resampler.count`](../../reference/resampling.md#api-typing-resampler-count)
- [`pandas.api.typing.Resampler.ffill`](../../reference/resampling.md#api-typing-resampler-ffill)
- [`pandas.api.typing.Resampler.first`](../../reference/resampling.md#api-typing-resampler-first)
- [`pandas.api.typing.Resampler.get_group`](../../reference/resampling.md#api-typing-resampler-get-group)
- [`pandas.api.typing.Resampler.groups`](../../reference/resampling.md#api-typing-resampler-groups)
- [`pandas.api.typing.Resampler.indices`](../../reference/resampling.md#api-typing-resampler-indices)
- [`pandas.api.typing.Resampler.interpolate`](../../reference/resampling.md#api-typing-resampler-interpolate)
- [`pandas.api.typing.Resampler.last`](../../reference/resampling.md#api-typing-resampler-last)
- [`pandas.api.typing.Resampler.max`](../../reference/resampling.md#api-typing-resampler-max)
- [`pandas.api.typing.Resampler.mean`](../../reference/resampling.md#api-typing-resampler-mean)
- [`pandas.api.typing.Resampler.median`](../../reference/resampling.md#api-typing-resampler-median)
- [`pandas.api.typing.Resampler.min`](../../reference/resampling.md#api-typing-resampler-min)
- [`pandas.api.typing.Resampler.nearest`](../../reference/resampling.md#api-typing-resampler-nearest)
- [`pandas.api.typing.Resampler.nunique`](../../reference/resampling.md#api-typing-resampler-nunique)
- [`pandas.api.typing.Resampler.ohlc`](../../reference/resampling.md#api-typing-resampler-ohlc)
- [`pandas.api.typing.Resampler.pipe`](../../reference/resampling.md#api-typing-resampler-pipe)
- [`pandas.api.typing.Resampler.prod`](../../reference/resampling.md#api-typing-resampler-prod)
- [`pandas.api.typing.Resampler.quantile`](../../reference/resampling.md#api-typing-resampler-quantile)
- [`pandas.api.typing.Resampler.sem`](../../reference/resampling.md#api-typing-resampler-sem)
- [`pandas.api.typing.Resampler.size`](../../reference/resampling.md#api-typing-resampler-size)
- [`pandas.api.typing.Resampler.std`](../../reference/resampling.md#api-typing-resampler-std)
- [`pandas.api.typing.Resampler.sum`](../../reference/resampling.md#api-typing-resampler-sum)
- [`pandas.api.typing.Resampler.transform`](../../reference/resampling.md#api-typing-resampler-transform)
- [`pandas.api.typing.Resampler.var`](../../reference/resampling.md#api-typing-resampler-var)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="api-typing-resampler-as-index"></a>[`pandas.api.typing.Resampler.as_index`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L172) (observed) Mark boundary rows by hand and compare bin membership, order, labels and empty bins with the effective resampling configuration. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_resampler_grouper.py#L691)
- [ ] <a id="api-typing-resampler-ax"></a>[`pandas.api.typing.Resampler.ax`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L174) (observed) Mark boundary rows by hand and compare bin membership, order, labels and empty bins with the effective resampling configuration. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_base.py#L491)
- [ ] <a id="api-typing-resampler-binner"></a>[`pandas.api.typing.Resampler.binner`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L142) (observed) Mark boundary rows by hand and compare bin membership, order, labels and empty bins with the effective resampling configuration. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_base.py#L491)
- [ ] <a id="api-typing-resampler-exclusions"></a>[`pandas.api.typing.Resampler.exclusions`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L143) Enumerate partitions, keys and labels. Compare missing-key membership, empty groups, row counts and input order. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/test_groupby.py#L2718)
- [ ] <a id="api-typing-resampler-group-keys"></a>[`pandas.api.typing.Resampler.group_keys`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L171) (observed) Mark boundary rows by hand and compare bin membership, order, labels and empty bins with the effective resampling configuration. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_resample_api.py#L99)
- [ ] <a id="api-typing-resampler-keys"></a>[`pandas.api.typing.Resampler.keys`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/groupby.py#L213) Enumerate partitions, keys and labels. Compare missing-key membership, empty groups, row counts and input order. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_resample_api.py#L99)
- [ ] <a id="api-typing-resampler-level"></a>[`pandas.api.typing.Resampler.level`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/groupby.py#L214) Enumerate partitions, keys and labels. Compare missing-key membership, empty groups, row counts and input order. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_datetime_index.py#L1412)
- [ ] <a id="api-typing-resampler-ndim"></a>[`pandas.api.typing.Resampler.ndim`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L203) Enumerate partitions, keys and labels. Compare missing-key membership, empty groups, row counts and input order. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/test_groupby_dropna.py#L633)
- [ ] <a id="api-typing-resampler-ngroups"></a>[`pandas.api.typing.Resampler.ngroups`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/groupby.py#L305) Enumerate partitions, keys and labels. Compare missing-key membership, empty groups, row counts and input order. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/test_counting.py#L150)
- [ ] <a id="api-typing-resampler-obj"></a>[`pandas.api.typing.Resampler.obj`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L174) (observed) Enumerate partitions, keys and labels. Compare missing-key membership, empty groups, row counts and input order. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_base.py#L491)
- [ ] <a id="api-typing-resampler-sort"></a>[`pandas.api.typing.Resampler.sort`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L170) (observed) Mark boundary rows by hand and compare bin membership, order, labels and empty bins with the effective resampling configuration. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_base.py#L491)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="api-typing-resampler-dir"></a>[`pandas.api.typing.Resampler.__dir__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/accessor.py#L49) Inspect label and attribute collisions, assignment behavior and invalidation of cached metadata. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_base.py#L491)
- [ ] <a id="api-typing-resampler-getattr"></a>[`pandas.api.typing.Resampler.__getattr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L197) Check forwarding, name collisions and exceptions when an argument or attribute is absent. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_base.py#L491)
- [ ] <a id="api-typing-resampler-getitem"></a>[`pandas.api.typing.Resampler.__getitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L220) Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data. [Indexing](../../interfaces/indexing.md#api-typing-resampler-key) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_base.py#L491)
- [`pandas.api.typing.Resampler.__iter__`](../../reference/resampling.md#api-typing-resampler-iter)
- [ ] <a id="api-typing-resampler-len"></a>[`pandas.api.typing.Resampler.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/groupby.py#L218) Check the Python protocol on empty, missing and boundary inputs. Verify return type and exception behavior. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_base.py#L491)
- [ ] <a id="api-typing-resampler-repr"></a>[`pandas.api.typing.Resampler.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/groupby.py#L222) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_base.py#L491)
- [ ] <a id="api-typing-resampler-sizeof"></a>[`pandas.api.typing.Resampler.__sizeof__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L125) Compare memory reporting across empty and shared buffers, including deep object storage. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_base.py#L491)
- [ ] <a id="api-typing-resampler-str"></a>[`pandas.api.typing.Resampler.__str__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L185) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_base.py#L491)
- [ ] <a id="api-typing-resampler-constructor"></a>[`pandas.api.typing.Resampler._constructor`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L101) Exercise a subclass across slicing and reshaping. Inspect the constructed type, metadata propagation and sharing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_base.py#L491)
- [ ] <a id="api-typing-resampler-internal-names"></a>[`pandas.api.typing.Resampler._internal_names`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L182) Exercise the hook through its caller. Check argument order, return type, ownership and fallback behavior. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_base.py#L491)
- [ ] <a id="api-typing-resampler-internal-names-set"></a>[`pandas.api.typing.Resampler._internal_names_set`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L144) Exercise the hook through its caller. Check argument order, return type, ownership and fallback behavior. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_base.py#L491)
