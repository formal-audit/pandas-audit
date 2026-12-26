# `pandas.Series.list`

[All topics](../../README.md) · [Owner](Series.md#series-list) · [Object index](../README.md) · [Audit guide](../../guide.md)

Compare descriptor availability and failures on compatible, mixed and empty dtypes. Check preservation of the parent index.

[Manual entries](#section-manual-entries) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-manual-entries"></a>

## Manual entries

- [`pandas.Series.list.flatten`](../../reference/series.md#series-list-flatten)
- [`pandas.Series.list.len`](../../reference/series.md#series-list-len)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [`pandas.Series.list.__getitem__`](../../reference/series.md#series-list-getitem)
- [ ] <a id="series-list-iter"></a>[`pandas.Series.list.__iter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/arrow/accessors.py#L213) Compare iteration order, labels and values with direct indexing, including duplicates and empty input. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/accessors/test_list_accessor.py#L25)
