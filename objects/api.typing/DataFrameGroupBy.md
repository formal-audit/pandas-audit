# `pandas.api.typing.DataFrameGroupBy`

[All topics](../../README.md) · [Owner](../../modules/pandas.api.typing.md#api-typing-dataframegroupby) · [Object index](../README.md) · [Audit guide](../../guide.md)

Form groups with repeated and missing keys and unused categories. Compare iteration, group positions and selected columns with a hand partition.

[Manual entries](#section-manual-entries) · [Properties and attributes](#section-properties-and-attributes) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-manual-entries"></a>

## Manual entries

- [`pandas.api.typing.DataFrameGroupBy.agg`](../../reference/groupby.md#api-typing-dataframegroupby-agg)
- [`pandas.api.typing.DataFrameGroupBy.aggregate`](../../reference/groupby.md#api-typing-dataframegroupby-aggregate)
- [`pandas.api.typing.DataFrameGroupBy.all`](../../reference/groupby.md#api-typing-dataframegroupby-all)
- [`pandas.api.typing.DataFrameGroupBy.any`](../../reference/groupby.md#api-typing-dataframegroupby-any)
- [`pandas.api.typing.DataFrameGroupBy.apply`](../../reference/groupby.md#api-typing-dataframegroupby-apply)
- [`pandas.api.typing.DataFrameGroupBy.bfill`](../../reference/groupby.md#api-typing-dataframegroupby-bfill)
- [`pandas.api.typing.DataFrameGroupBy.boxplot`](../../reference/groupby.md#api-typing-dataframegroupby-boxplot)
- [`pandas.api.typing.DataFrameGroupBy.corr`](../../reference/groupby.md#api-typing-dataframegroupby-corr)
- [`pandas.api.typing.DataFrameGroupBy.corrwith`](../../reference/groupby.md#api-typing-dataframegroupby-corrwith)
- [`pandas.api.typing.DataFrameGroupBy.count`](../../reference/groupby.md#api-typing-dataframegroupby-count)
- [`pandas.api.typing.DataFrameGroupBy.cov`](../../reference/groupby.md#api-typing-dataframegroupby-cov)
- [`pandas.api.typing.DataFrameGroupBy.cumcount`](../../reference/groupby.md#api-typing-dataframegroupby-cumcount)
- [`pandas.api.typing.DataFrameGroupBy.cummax`](../../reference/groupby.md#api-typing-dataframegroupby-cummax)
- [`pandas.api.typing.DataFrameGroupBy.cummin`](../../reference/groupby.md#api-typing-dataframegroupby-cummin)
- [`pandas.api.typing.DataFrameGroupBy.cumprod`](../../reference/groupby.md#api-typing-dataframegroupby-cumprod)
- [`pandas.api.typing.DataFrameGroupBy.cumsum`](../../reference/groupby.md#api-typing-dataframegroupby-cumsum)
- [`pandas.api.typing.DataFrameGroupBy.describe`](../../reference/groupby.md#api-typing-dataframegroupby-describe)
- [`pandas.api.typing.DataFrameGroupBy.diff`](../../reference/groupby.md#api-typing-dataframegroupby-diff)
- [`pandas.api.typing.DataFrameGroupBy.ewm`](../../reference/groupby.md#api-typing-dataframegroupby-ewm)
- [`pandas.api.typing.DataFrameGroupBy.expanding`](../../reference/groupby.md#api-typing-dataframegroupby-expanding)
- [`pandas.api.typing.DataFrameGroupBy.ffill`](../../reference/groupby.md#api-typing-dataframegroupby-ffill)
- [`pandas.api.typing.DataFrameGroupBy.filter`](../../reference/groupby.md#api-typing-dataframegroupby-filter)
- [`pandas.api.typing.DataFrameGroupBy.first`](../../reference/groupby.md#api-typing-dataframegroupby-first)
- [`pandas.api.typing.DataFrameGroupBy.get_group`](../../reference/groupby.md#api-typing-dataframegroupby-get-group)
- [`pandas.api.typing.DataFrameGroupBy.groups`](../../reference/groupby.md#api-typing-dataframegroupby-groups)
- [`pandas.api.typing.DataFrameGroupBy.head`](../../reference/groupby.md#api-typing-dataframegroupby-head)
- [`pandas.api.typing.DataFrameGroupBy.hist`](../../reference/groupby.md#api-typing-dataframegroupby-hist)
- [`pandas.api.typing.DataFrameGroupBy.idxmax`](../../reference/groupby.md#api-typing-dataframegroupby-idxmax)
- [`pandas.api.typing.DataFrameGroupBy.idxmin`](../../reference/groupby.md#api-typing-dataframegroupby-idxmin)
- [`pandas.api.typing.DataFrameGroupBy.indices`](../../reference/groupby.md#api-typing-dataframegroupby-indices)
- [`pandas.api.typing.DataFrameGroupBy.kurt`](../../reference/groupby.md#api-typing-dataframegroupby-kurt)
- [`pandas.api.typing.DataFrameGroupBy.last`](../../reference/groupby.md#api-typing-dataframegroupby-last)
- [`pandas.api.typing.DataFrameGroupBy.max`](../../reference/groupby.md#api-typing-dataframegroupby-max)
- [`pandas.api.typing.DataFrameGroupBy.mean`](../../reference/groupby.md#api-typing-dataframegroupby-mean)
- [`pandas.api.typing.DataFrameGroupBy.median`](../../reference/groupby.md#api-typing-dataframegroupby-median)
- [`pandas.api.typing.DataFrameGroupBy.min`](../../reference/groupby.md#api-typing-dataframegroupby-min)
- [`pandas.api.typing.DataFrameGroupBy.ngroup`](../../reference/groupby.md#api-typing-dataframegroupby-ngroup)
- [`pandas.api.typing.DataFrameGroupBy.nth`](../../reference/groupby.md#api-typing-dataframegroupby-nth)
- [`pandas.api.typing.DataFrameGroupBy.nunique`](../../reference/groupby.md#api-typing-dataframegroupby-nunique)
- [`pandas.api.typing.DataFrameGroupBy.ohlc`](../../reference/groupby.md#api-typing-dataframegroupby-ohlc)
- [`pandas.api.typing.DataFrameGroupBy.pct_change`](../../reference/groupby.md#api-typing-dataframegroupby-pct-change)
- [`pandas.api.typing.DataFrameGroupBy.pipe`](../../reference/groupby.md#api-typing-dataframegroupby-pipe)
- [`pandas.api.typing.DataFrameGroupBy.plot`](../../reference/groupby.md#api-typing-dataframegroupby-plot)
- [`pandas.api.typing.DataFrameGroupBy.prod`](../../reference/groupby.md#api-typing-dataframegroupby-prod)
- [`pandas.api.typing.DataFrameGroupBy.quantile`](../../reference/groupby.md#api-typing-dataframegroupby-quantile)
- [`pandas.api.typing.DataFrameGroupBy.rank`](../../reference/groupby.md#api-typing-dataframegroupby-rank)
- [`pandas.api.typing.DataFrameGroupBy.resample`](../../reference/groupby.md#api-typing-dataframegroupby-resample)
- [`pandas.api.typing.DataFrameGroupBy.rolling`](../../reference/groupby.md#api-typing-dataframegroupby-rolling)
- [`pandas.api.typing.DataFrameGroupBy.sample`](../../reference/groupby.md#api-typing-dataframegroupby-sample)
- [`pandas.api.typing.DataFrameGroupBy.sem`](../../reference/groupby.md#api-typing-dataframegroupby-sem)
- [`pandas.api.typing.DataFrameGroupBy.shift`](../../reference/groupby.md#api-typing-dataframegroupby-shift)
- [`pandas.api.typing.DataFrameGroupBy.size`](../../reference/groupby.md#api-typing-dataframegroupby-size)
- [`pandas.api.typing.DataFrameGroupBy.skew`](../../reference/groupby.md#api-typing-dataframegroupby-skew)
- [`pandas.api.typing.DataFrameGroupBy.std`](../../reference/groupby.md#api-typing-dataframegroupby-std)
- [`pandas.api.typing.DataFrameGroupBy.sum`](../../reference/groupby.md#api-typing-dataframegroupby-sum)
- [`pandas.api.typing.DataFrameGroupBy.tail`](../../reference/groupby.md#api-typing-dataframegroupby-tail)
- [`pandas.api.typing.DataFrameGroupBy.take`](../../reference/groupby.md#api-typing-dataframegroupby-take)
- [`pandas.api.typing.DataFrameGroupBy.transform`](../../reference/groupby.md#api-typing-dataframegroupby-transform)
- [`pandas.api.typing.DataFrameGroupBy.value_counts`](../../reference/groupby.md#api-typing-dataframegroupby-value-counts)
- [`pandas.api.typing.DataFrameGroupBy.var`](../../reference/groupby.md#api-typing-dataframegroupby-var)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="api-typing-dataframegroupby-as-index"></a>[`pandas.api.typing.DataFrameGroupBy.as_index`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/groupby.py#L820) (observed) Compare the effective grouping settings with iteration and output labels. Check unsorted keys, missing entries, unused categories and index levels. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/aggregate/test_aggregate.py#L1092)
- [ ] <a id="api-typing-dataframegroupby-dropna"></a>[`pandas.api.typing.DataFrameGroupBy.dropna`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/groupby.py#L846) (observed) Count valid entries over the selected subset and compare threshold, axis and label retention rules. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/methods/test_nth.py#L783)
- [ ] <a id="api-typing-dataframegroupby-exclusions"></a>[`pandas.api.typing.DataFrameGroupBy.exclusions`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/groupby.py#L861) (observed) Enumerate partitions, keys and labels. Compare missing-key membership, empty groups, row counts and input order. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/test_groupby.py#L2718)
- [ ] <a id="api-typing-dataframegroupby-group-keys"></a>[`pandas.api.typing.DataFrameGroupBy.group_keys`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/groupby.py#L845) (observed) Compare the effective grouping settings with iteration and output labels. Check unsorted keys, missing entries, unused categories and index levels. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/test_timegrouper.py#L152)
- [ ] <a id="api-typing-dataframegroupby-keys"></a>[`pandas.api.typing.DataFrameGroupBy.keys`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/groupby.py#L213) Enumerate partitions, keys and labels. Compare missing-key membership, empty groups, row counts and input order. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/test_apply.py#L1069)
- [ ] <a id="api-typing-dataframegroupby-level"></a>[`pandas.api.typing.DataFrameGroupBy.level`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/groupby.py#L214) Enumerate partitions, keys and labels. Compare missing-key membership, empty groups, row counts and input order. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/aggregate/test_aggregate.py#L865)
- [ ] <a id="api-typing-dataframegroupby-ndim"></a>[`pandas.api.typing.DataFrameGroupBy.ndim`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L203) Enumerate partitions, keys and labels. Compare missing-key membership, empty groups, row counts and input order. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/test_groupby_dropna.py#L633)
- [ ] <a id="api-typing-dataframegroupby-ngroups"></a>[`pandas.api.typing.DataFrameGroupBy.ngroups`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/groupby.py#L305) Enumerate partitions, keys and labels. Compare missing-key membership, empty groups, row counts and input order. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/test_counting.py#L150)
- [ ] <a id="api-typing-dataframegroupby-obj"></a>[`pandas.api.typing.DataFrameGroupBy.obj`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/groupby.py#L859) (observed) Enumerate partitions, keys and labels. Compare missing-key membership, empty groups, row counts and input order. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/test_timegrouper.py#L890)
- [ ] <a id="api-typing-dataframegroupby-observed"></a>[`pandas.api.typing.DataFrameGroupBy.observed`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/groupby.py#L858) (observed) Compare the effective grouping settings with iteration and output labels. Check unsorted keys, missing entries, unused categories and index levels. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/methods/test_value_counts.py#L547)
- [ ] <a id="api-typing-dataframegroupby-sort"></a>[`pandas.api.typing.DataFrameGroupBy.sort`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/groupby.py#L844) (observed) Compare the effective grouping settings with iteration and output labels. Check unsorted keys, missing entries, unused categories and index levels. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/methods/test_quantile.py#L99)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="api-typing-dataframegroupby-dir"></a>[`pandas.api.typing.DataFrameGroupBy.__dir__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/accessor.py#L49) Inspect label and attribute collisions, assignment behavior and invalidation of cached metadata.
- [ ] <a id="api-typing-dataframegroupby-getattr"></a>[`pandas.api.typing.DataFrameGroupBy.__getattr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/groupby.py#L863) Check forwarding, name collisions and exceptions when an argument or attribute is absent.
- [ ] <a id="api-typing-dataframegroupby-getitem"></a>[`pandas.api.typing.DataFrameGroupBy.__getitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/generic.py#L2993) Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data. [Indexing](../../interfaces/indexing.md#api-typing-dataframegroupby-key)
- [`pandas.api.typing.DataFrameGroupBy.__iter__`](../../reference/groupby.md#api-typing-dataframegroupby-iter)
- [ ] <a id="api-typing-dataframegroupby-len"></a>[`pandas.api.typing.DataFrameGroupBy.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/groupby.py#L218) Check the Python protocol on empty, missing and boundary inputs. Verify return type and exception behavior.
- [ ] <a id="api-typing-dataframegroupby-repr"></a>[`pandas.api.typing.DataFrameGroupBy.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/groupby.py#L222) Check truncation, escaping, Unicode labels, missing values and the influence of display settings.
- [ ] <a id="api-typing-dataframegroupby-sizeof"></a>[`pandas.api.typing.DataFrameGroupBy.__sizeof__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L125) Compare memory reporting across empty and shared buffers, including deep object storage.
- [ ] <a id="api-typing-dataframegroupby-constructor"></a>[`pandas.api.typing.DataFrameGroupBy._constructor`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L101) Exercise a subclass across slicing and reshaping. Inspect the constructed type, metadata propagation and sharing.
- [ ] <a id="api-typing-dataframegroupby-internal-names"></a>[`pandas.api.typing.DataFrameGroupBy._internal_names`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L182) Exercise the hook through its caller. Check argument order, return type, ownership and fallback behavior.
- [ ] <a id="api-typing-dataframegroupby-internal-names-set"></a>[`pandas.api.typing.DataFrameGroupBy._internal_names_set`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L183) Exercise the hook through its caller. Check argument order, return type, ownership and fallback behavior.
