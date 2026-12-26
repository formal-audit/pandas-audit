# `pandas.tseries.api.offsets.BusinessHour`

[All topics](../../README.md) · [Owner](../../modules/pandas.tseries.api.offsets.md#tseries-api-offsets-businesshour) · [Object index](../README.md) · [Audit guide](../../guide.md)

Walk valid sessions across lunch breaks, closing times, overnight hours, holidays and timezone transitions.

[Properties and attributes](#section-properties-and-attributes) · [Methods](#section-methods) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [`pandas.tseries.api.offsets.BusinessHour.base`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-base) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-base)
- [`pandas.tseries.api.offsets.BusinessHour.calendar`](../../reference/offset_frequency.md#tseries-offsets-businesshour-calendar) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-businesshour-calendar)
- [`pandas.tseries.api.offsets.BusinessHour.end`](../../reference/offset_frequency.md#tseries-offsets-businesshour-end) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-businesshour-end)
- [`pandas.tseries.api.offsets.BusinessHour.freqstr`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-freqstr) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-freqstr)
- [`pandas.tseries.api.offsets.BusinessHour.holidays`](../../reference/offset_frequency.md#tseries-offsets-businesshour-holidays) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-businesshour-holidays)
- [`pandas.tseries.api.offsets.BusinessHour.kwds`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-kwds) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-kwds)
- [`pandas.tseries.api.offsets.BusinessHour.n`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-n) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-n)
- [`pandas.tseries.api.offsets.BusinessHour.name`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-name) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-name)
- [`pandas.tseries.api.offsets.BusinessHour.nanos`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-nanos) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-nanos)
- [`pandas.tseries.api.offsets.BusinessHour.normalize`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-normalize) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-normalize)
- [`pandas.tseries.api.offsets.BusinessHour.offset`](../../reference/offset_frequency.md#tseries-offsets-businesshour-offset) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-businesshour-offset)
- [`pandas.tseries.api.offsets.BusinessHour.rule_code`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-rule-code) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-rule-code)
- [`pandas.tseries.api.offsets.BusinessHour.start`](../../reference/offset_frequency.md#tseries-offsets-businesshour-start) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-businesshour-start)
- [`pandas.tseries.api.offsets.BusinessHour.weekmask`](../../reference/offset_frequency.md#tseries-offsets-businesshour-weekmask) · [Shared review](../../reference/offset_frequency.md#tseries-offsets-businesshour-weekmask)

<a id="section-methods"></a>

## Methods

- [`pandas.tseries.api.offsets.BusinessHour.copy`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-copy) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-copy)
- [`pandas.tseries.api.offsets.BusinessHour.is_month_end`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-is-month-end) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-is-month-end)
- [`pandas.tseries.api.offsets.BusinessHour.is_month_start`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-is-month-start) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-is-month-start)
- [`pandas.tseries.api.offsets.BusinessHour.is_on_offset`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-is-on-offset) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-is-on-offset)
- [`pandas.tseries.api.offsets.BusinessHour.is_quarter_end`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-is-quarter-end) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-is-quarter-end)
- [`pandas.tseries.api.offsets.BusinessHour.is_quarter_start`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-is-quarter-start) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-is-quarter-start)
- [`pandas.tseries.api.offsets.BusinessHour.is_year_end`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-is-year-end) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-is-year-end)
- [`pandas.tseries.api.offsets.BusinessHour.is_year_start`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-is-year-start) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-is-year-start)
- [`pandas.tseries.api.offsets.BusinessHour.rollback`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-rollback) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-rollback)
- [`pandas.tseries.api.offsets.BusinessHour.rollforward`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-rollforward) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-rollforward)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [`pandas.tseries.api.offsets.BusinessHour.__add__`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-add) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-add)
- [`pandas.tseries.api.offsets.BusinessHour.__array_priority__`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-array-priority) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-array-priority)
- [`pandas.tseries.api.offsets.BusinessHour.__eq__`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-eq) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-eq)
- [`pandas.tseries.api.offsets.BusinessHour.__ge__`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-ge) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-ge)
- [`pandas.tseries.api.offsets.BusinessHour.__getstate__`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-getstate) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-getstate)
- [`pandas.tseries.api.offsets.BusinessHour.__gt__`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-gt) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-gt)
- [`pandas.tseries.api.offsets.BusinessHour.__hash__`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-hash) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-hash)
- [`pandas.tseries.api.offsets.BusinessHour.__le__`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-le) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-le)
- [`pandas.tseries.api.offsets.BusinessHour.__lt__`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-lt) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-lt)
- [`pandas.tseries.api.offsets.BusinessHour.__mul__`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-mul) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-mul)
- [`pandas.tseries.api.offsets.BusinessHour.__ne__`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-ne) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-ne)
- [`pandas.tseries.api.offsets.BusinessHour.__neg__`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-neg) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-neg)
- [`pandas.tseries.api.offsets.BusinessHour.__radd__`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-radd) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-radd)
- [`pandas.tseries.api.offsets.BusinessHour.__reduce__`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-reduce) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-reduce)
- [`pandas.tseries.api.offsets.BusinessHour.__repr__`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-repr) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-repr)
- [`pandas.tseries.api.offsets.BusinessHour.__rmul__`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-rmul) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-rmul)
- [`pandas.tseries.api.offsets.BusinessHour.__rsub__`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-rsub) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-rsub)
- [`pandas.tseries.api.offsets.BusinessHour.__setstate__`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-setstate) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-setstate)
- [`pandas.tseries.api.offsets.BusinessHour.__sub__`](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-sub) · [Shared review](../tseries.offsets/BusinessHour.md#tseries-offsets-businesshour-sub)
