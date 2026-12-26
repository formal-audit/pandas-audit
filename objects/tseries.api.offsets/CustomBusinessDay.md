# `pandas.tseries.api.offsets.CustomBusinessDay`

[All topics](../../README.md) · [Owner](../../modules/pandas.tseries.api.offsets.md#tseries-api-offsets-custombusinessday) · [Object index](../README.md) · [Audit guide](../../guide.md)

Count eligible dates explicitly, including holidays, custom weekends, reverse steps and an off-calendar starting date.

[Properties and attributes](#section-properties-and-attributes) · [Methods](#section-methods) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [`pandas.tseries.api.offsets.CustomBusinessDay.base`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-base) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-base)
- [`pandas.tseries.api.offsets.CustomBusinessDay.calendar`](../../reference/offset_frequency.md#tseries-offsets-custombusinessday-calendar) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-custombusinessday-calendar)
- [`pandas.tseries.api.offsets.CustomBusinessDay.freqstr`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-freqstr) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-freqstr)
- [`pandas.tseries.api.offsets.CustomBusinessDay.holidays`](../../reference/offset_frequency.md#tseries-offsets-custombusinessday-holidays) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-custombusinessday-holidays)
- [`pandas.tseries.api.offsets.CustomBusinessDay.kwds`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-kwds) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-kwds)
- [`pandas.tseries.api.offsets.CustomBusinessDay.n`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-n) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-n)
- [`pandas.tseries.api.offsets.CustomBusinessDay.name`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-name) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-name)
- [`pandas.tseries.api.offsets.CustomBusinessDay.nanos`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-nanos) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-nanos)
- [`pandas.tseries.api.offsets.CustomBusinessDay.normalize`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-normalize) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-normalize)
- [`pandas.tseries.api.offsets.CustomBusinessDay.offset`](../../reference/offset_frequency.md#tseries-offsets-custombusinessday-offset) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-custombusinessday-offset)
- [`pandas.tseries.api.offsets.CustomBusinessDay.rule_code`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-rule-code) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-rule-code)
- [`pandas.tseries.api.offsets.CustomBusinessDay.weekmask`](../../reference/offset_frequency.md#tseries-offsets-custombusinessday-weekmask) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-custombusinessday-weekmask)

<a id="section-methods"></a>

## Methods

- [`pandas.tseries.api.offsets.CustomBusinessDay.copy`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-copy) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-copy)
- [`pandas.tseries.api.offsets.CustomBusinessDay.is_month_end`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-is-month-end) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-is-month-end)
- [`pandas.tseries.api.offsets.CustomBusinessDay.is_month_start`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-is-month-start) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-is-month-start)
- [`pandas.tseries.api.offsets.CustomBusinessDay.is_on_offset`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-is-on-offset) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-is-on-offset)
- [`pandas.tseries.api.offsets.CustomBusinessDay.is_quarter_end`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-is-quarter-end) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-is-quarter-end)
- [`pandas.tseries.api.offsets.CustomBusinessDay.is_quarter_start`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-is-quarter-start) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-is-quarter-start)
- [`pandas.tseries.api.offsets.CustomBusinessDay.is_year_end`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-is-year-end) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-is-year-end)
- [`pandas.tseries.api.offsets.CustomBusinessDay.is_year_start`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-is-year-start) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-is-year-start)
- [`pandas.tseries.api.offsets.CustomBusinessDay.rollback`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-rollback) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-rollback)
- [`pandas.tseries.api.offsets.CustomBusinessDay.rollforward`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-rollforward) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-rollforward)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [`pandas.tseries.api.offsets.CustomBusinessDay.__add__`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-add) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-add)
- [`pandas.tseries.api.offsets.CustomBusinessDay.__array_priority__`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-array-priority) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-array-priority)
- [`pandas.tseries.api.offsets.CustomBusinessDay.__eq__`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-eq) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-eq)
- [`pandas.tseries.api.offsets.CustomBusinessDay.__ge__`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-ge) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-ge)
- [`pandas.tseries.api.offsets.CustomBusinessDay.__getstate__`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-getstate) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-getstate)
- [`pandas.tseries.api.offsets.CustomBusinessDay.__gt__`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-gt) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-gt)
- [`pandas.tseries.api.offsets.CustomBusinessDay.__hash__`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-hash) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-hash)
- [`pandas.tseries.api.offsets.CustomBusinessDay.__le__`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-le) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-le)
- [`pandas.tseries.api.offsets.CustomBusinessDay.__lt__`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-lt) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-lt)
- [`pandas.tseries.api.offsets.CustomBusinessDay.__mul__`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-mul) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-mul)
- [`pandas.tseries.api.offsets.CustomBusinessDay.__ne__`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-ne) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-ne)
- [`pandas.tseries.api.offsets.CustomBusinessDay.__neg__`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-neg) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-neg)
- [`pandas.tseries.api.offsets.CustomBusinessDay.__radd__`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-radd) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-radd)
- [`pandas.tseries.api.offsets.CustomBusinessDay.__reduce__`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-reduce) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-reduce)
- [`pandas.tseries.api.offsets.CustomBusinessDay.__repr__`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-repr) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-repr)
- [`pandas.tseries.api.offsets.CustomBusinessDay.__rmul__`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-rmul) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-rmul)
- [`pandas.tseries.api.offsets.CustomBusinessDay.__rsub__`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-rsub) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-rsub)
- [`pandas.tseries.api.offsets.CustomBusinessDay.__setstate__`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-setstate) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-setstate)
- [`pandas.tseries.api.offsets.CustomBusinessDay.__sub__`](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-sub) · [Shared review](../tseries.offsets/CustomBusinessDay.md#tseries-offsets-custombusinessday-sub)
