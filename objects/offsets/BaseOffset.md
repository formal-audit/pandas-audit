# `pandas.offsets.BaseOffset`

[All topics](../../README.md) · [Owner](../../modules/pandas.offsets.md#offsets-baseoffset) · [Object index](../README.md) · [Audit guide](../../guide.md)

Distinguish calendar shifts from elapsed durations. Test singular replacement fields, plural increments and normalization.

[Properties and attributes](#section-properties-and-attributes) · [Methods](#section-methods) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [`pandas.offsets.BaseOffset.base`](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-base) · [Shared review](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-base)
- [`pandas.offsets.BaseOffset.freqstr`](../../reference/offset_frequency.md#tseries-offsets-baseoffset-freqstr) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-baseoffset-freqstr)
- [`pandas.offsets.BaseOffset.kwds`](../../reference/offset_frequency.md#tseries-offsets-baseoffset-kwds) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-baseoffset-kwds)
- [`pandas.offsets.BaseOffset.n`](../../reference/offset_frequency.md#tseries-offsets-baseoffset-n) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-baseoffset-n)
- [`pandas.offsets.BaseOffset.name`](../../reference/offset_frequency.md#tseries-offsets-baseoffset-name) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-baseoffset-name)
- [`pandas.offsets.BaseOffset.nanos`](../../reference/offset_frequency.md#tseries-offsets-baseoffset-nanos) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-baseoffset-nanos)
- [`pandas.offsets.BaseOffset.normalize`](../../reference/offset_frequency.md#tseries-offsets-baseoffset-normalize) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-baseoffset-normalize)
- [`pandas.offsets.BaseOffset.rule_code`](../../reference/offset_frequency.md#tseries-offsets-baseoffset-rule-code) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-baseoffset-rule-code)

<a id="section-methods"></a>

## Methods

- [`pandas.offsets.BaseOffset.copy`](../../reference/offset_frequency.md#tseries-offsets-baseoffset-copy) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-baseoffset-copy)
- [`pandas.offsets.BaseOffset.is_month_end`](../../reference/offset_frequency.md#tseries-offsets-baseoffset-is-month-end) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-baseoffset-is-month-end)
- [`pandas.offsets.BaseOffset.is_month_start`](../../reference/offset_frequency.md#tseries-offsets-baseoffset-is-month-start) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-baseoffset-is-month-start)
- [`pandas.offsets.BaseOffset.is_on_offset`](../../reference/offset_frequency.md#tseries-offsets-baseoffset-is-on-offset) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-baseoffset-is-on-offset)
- [`pandas.offsets.BaseOffset.is_quarter_end`](../../reference/offset_frequency.md#tseries-offsets-baseoffset-is-quarter-end) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-baseoffset-is-quarter-end)
- [`pandas.offsets.BaseOffset.is_quarter_start`](../../reference/offset_frequency.md#tseries-offsets-baseoffset-is-quarter-start) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-baseoffset-is-quarter-start)
- [`pandas.offsets.BaseOffset.is_year_end`](../../reference/offset_frequency.md#tseries-offsets-baseoffset-is-year-end) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-baseoffset-is-year-end)
- [`pandas.offsets.BaseOffset.is_year_start`](../../reference/offset_frequency.md#tseries-offsets-baseoffset-is-year-start) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-baseoffset-is-year-start)
- [`pandas.offsets.BaseOffset.rollback`](../../reference/offset_frequency.md#tseries-offsets-baseoffset-rollback) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-baseoffset-rollback)
- [`pandas.offsets.BaseOffset.rollforward`](../../reference/offset_frequency.md#tseries-offsets-baseoffset-rollforward) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-baseoffset-rollforward)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [`pandas.offsets.BaseOffset.__add__`](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-add) · [Shared review](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-add)
- [`pandas.offsets.BaseOffset.__array_priority__`](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-array-priority) · [Shared review](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-array-priority)
- [`pandas.offsets.BaseOffset.__eq__`](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-eq) · [Shared review](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-eq)
- [`pandas.offsets.BaseOffset.__ge__`](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-ge) · [Shared review](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-ge)
- [`pandas.offsets.BaseOffset.__getstate__`](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-getstate) · [Shared review](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-getstate)
- [`pandas.offsets.BaseOffset.__gt__`](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-gt) · [Shared review](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-gt)
- [`pandas.offsets.BaseOffset.__hash__`](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-hash) · [Shared review](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-hash)
- [`pandas.offsets.BaseOffset.__le__`](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-le) · [Shared review](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-le)
- [`pandas.offsets.BaseOffset.__lt__`](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-lt) · [Shared review](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-lt)
- [`pandas.offsets.BaseOffset.__mul__`](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-mul) · [Shared review](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-mul)
- [`pandas.offsets.BaseOffset.__ne__`](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-ne) · [Shared review](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-ne)
- [`pandas.offsets.BaseOffset.__neg__`](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-neg) · [Shared review](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-neg)
- [`pandas.offsets.BaseOffset.__radd__`](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-radd) · [Shared review](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-radd)
- [`pandas.offsets.BaseOffset.__repr__`](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-repr) · [Shared review](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-repr)
- [`pandas.offsets.BaseOffset.__rmul__`](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-rmul) · [Shared review](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-rmul)
- [`pandas.offsets.BaseOffset.__rsub__`](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-rsub) · [Shared review](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-rsub)
- [`pandas.offsets.BaseOffset.__setstate__`](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-setstate) · [Shared review](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-setstate)
- [`pandas.offsets.BaseOffset.__sub__`](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-sub) · [Shared review](../tseries.offsets/BaseOffset.md#tseries-offsets-baseoffset-sub)
