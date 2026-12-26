# `pandas.Grouper`

[All topics](../../README.md) · [Owner](../../reference/groupby.md#grouper) · [Object index](../README.md) · [Audit guide](../../guide.md)

Check level or column selection, bin origin, interval closure, timezones and label placement.

[Properties and attributes](#section-properties-and-attributes) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="grouper-binner"></a>[`pandas.Grouper.binner`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/grouper.py#L292) (observed) Compare the effective grouping settings with iteration and output labels. Check unsorted keys, missing entries, unused categories and index levels. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_datetime_index.py#L51)
- [ ] <a id="grouper-dropna"></a>[`pandas.Grouper.dropna`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/grouper.py#L265) (observed) Count valid entries over the selected subset and compare threshold, axis and label retention rules. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_datetime_index.py#L51)
- [ ] <a id="grouper-freq"></a>[`pandas.Grouper.freq`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/grouper.py#L287) (observed) Compare metadata with stored ticks, timezone and inferred spacing. Check slicing, gaps and missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_datetime_index.py#L51)
- [ ] <a id="grouper-key"></a>[`pandas.Grouper.key`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/grouper.py#L285) (observed) Compare the effective grouping settings with iteration and output labels. Check unsorted keys, missing entries, unused categories and index levels. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_datetime_index.py#L51)
- [ ] <a id="grouper-level"></a>[`pandas.Grouper.level`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/grouper.py#L286) (observed) Compare the effective grouping settings with iteration and output labels. Check unsorted keys, missing entries, unused categories and index levels. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_datetime_index.py#L51)
- [ ] <a id="grouper-sort"></a>[`pandas.Grouper.sort`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/grouper.py#L264) (observed) Compare the effective grouping settings with iteration and output labels. Check unsorted keys, missing entries, unused categories and index levels. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_datetime_index.py#L51)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="grouper-repr"></a>[`pandas.Grouper.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/grouper.py#L407) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_datetime_index.py#L51)
