# `pandas.Series.dt`

[All topics](../../README.md) · [Owner](../../reference/series.md#series-dt) · [Object index](../README.md) · [Audit guide](../../guide.md)

Compare descriptor availability and failures on compatible, mixed and empty dtypes. Check preservation of the parent index.

[Manual entries](#section-manual-entries) · [Methods](#section-methods) · [Properties and attributes](#section-properties-and-attributes) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-manual-entries"></a>

## Manual entries

- [`pandas.Series.dt.as_unit`](../../reference/series.md#series-dt-as-unit)
- [`pandas.Series.dt.ceil`](../../reference/series.md#series-dt-ceil)
- [`pandas.Series.dt.components`](../../reference/series.md#series-dt-components)
- [`pandas.Series.dt.date`](../../reference/series.md#series-dt-date)
- [`pandas.Series.dt.day`](../../reference/series.md#series-dt-day)
- [`pandas.Series.dt.day_name`](../../reference/series.md#series-dt-day-name)
- [`pandas.Series.dt.day_of_week`](../../reference/series.md#series-dt-day-of-week)
- [`pandas.Series.dt.day_of_year`](../../reference/series.md#series-dt-day-of-year)
- [`pandas.Series.dt.dayofweek`](../../reference/series.md#series-dt-dayofweek)
- [`pandas.Series.dt.dayofyear`](../../reference/series.md#series-dt-dayofyear)
- [`pandas.Series.dt.days`](../../reference/series.md#series-dt-days)
- [`pandas.Series.dt.days_in_month`](../../reference/series.md#series-dt-days-in-month)
- [`pandas.Series.dt.daysinmonth`](../../reference/series.md#series-dt-daysinmonth)
- [`pandas.Series.dt.end_time`](../../reference/series.md#series-dt-end-time)
- [`pandas.Series.dt.floor`](../../reference/series.md#series-dt-floor)
- [`pandas.Series.dt.freq`](../../reference/series.md#series-dt-freq)
- [`pandas.Series.dt.hour`](../../reference/series.md#series-dt-hour)
- [`pandas.Series.dt.is_leap_year`](../../reference/series.md#series-dt-is-leap-year)
- [`pandas.Series.dt.is_month_end`](../../reference/series.md#series-dt-is-month-end)
- [`pandas.Series.dt.is_month_start`](../../reference/series.md#series-dt-is-month-start)
- [`pandas.Series.dt.is_quarter_end`](../../reference/series.md#series-dt-is-quarter-end)
- [`pandas.Series.dt.is_quarter_start`](../../reference/series.md#series-dt-is-quarter-start)
- [`pandas.Series.dt.is_year_end`](../../reference/series.md#series-dt-is-year-end)
- [`pandas.Series.dt.is_year_start`](../../reference/series.md#series-dt-is-year-start)
- [`pandas.Series.dt.isocalendar`](../../reference/series.md#series-dt-isocalendar)
- [`pandas.Series.dt.microsecond`](../../reference/series.md#series-dt-microsecond)
- [`pandas.Series.dt.microseconds`](../../reference/series.md#series-dt-microseconds)
- [`pandas.Series.dt.minute`](../../reference/series.md#series-dt-minute)
- [`pandas.Series.dt.month`](../../reference/series.md#series-dt-month)
- [`pandas.Series.dt.month_name`](../../reference/series.md#series-dt-month-name)
- [`pandas.Series.dt.nanosecond`](../../reference/series.md#series-dt-nanosecond)
- [`pandas.Series.dt.nanoseconds`](../../reference/series.md#series-dt-nanoseconds)
- [`pandas.Series.dt.normalize`](../../reference/series.md#series-dt-normalize)
- [`pandas.Series.dt.quarter`](../../reference/series.md#series-dt-quarter)
- [`pandas.Series.dt.qyear`](../../reference/series.md#series-dt-qyear)
- [`pandas.Series.dt.round`](../../reference/series.md#series-dt-round)
- [`pandas.Series.dt.second`](../../reference/series.md#series-dt-second)
- [`pandas.Series.dt.seconds`](../../reference/series.md#series-dt-seconds)
- [`pandas.Series.dt.start_time`](../../reference/series.md#series-dt-start-time)
- [`pandas.Series.dt.strftime`](../../reference/series.md#series-dt-strftime)
- [`pandas.Series.dt.time`](../../reference/series.md#series-dt-time)
- [`pandas.Series.dt.timetz`](../../reference/series.md#series-dt-timetz)
- [`pandas.Series.dt.to_period`](../../reference/series.md#series-dt-to-period)
- [`pandas.Series.dt.to_pydatetime`](../../reference/series.md#series-dt-to-pydatetime)
- [`pandas.Series.dt.to_pytimedelta`](../../reference/series.md#series-dt-to-pytimedelta)
- [`pandas.Series.dt.total_seconds`](../../reference/series.md#series-dt-total-seconds)
- [`pandas.Series.dt.tz`](../../reference/series.md#series-dt-tz)
- [`pandas.Series.dt.tz_convert`](../../reference/series.md#series-dt-tz-convert)
- [`pandas.Series.dt.tz_localize`](../../reference/series.md#series-dt-tz-localize)
- [`pandas.Series.dt.unit`](../../reference/series.md#series-dt-unit)
- [`pandas.Series.dt.weekday`](../../reference/series.md#series-dt-weekday)
- [`pandas.Series.dt.year`](../../reference/series.md#series-dt-year)

<a id="section-methods"></a>

## Methods

- [ ] <a id="series-dt-asfreq"></a>[`pandas.Series.dt.asfreq`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/period.py#L1050) Trace the selected timestamps and distinguish existing missing values from gaps introduced by alignment. [Choices](../../interfaces/modes/members.series.md#series-dt-asfreq-how-e) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/accessors/test_dt_accessor.py#L854)
- [ ] <a id="series-dt-to-timestamp"></a>[`pandas.Series.dt.to_timestamp`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/period.py#L910) Compare instants exactly on and just inside a boundary, including anchored periods, timezone loss and missing values. [Choices](../../interfaces/modes/members.series.md#series-dt-to-timestamp-how-e) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/timestamp/test_formats.py#L251)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="series-dt-name"></a>[`pandas.Series.dt.name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexes/accessors.py#L72) (observed) Verify name propagation through selection, arithmetic and reconstruction. Include unnamed and tuple labels. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/accessors/test_dt_accessor.py#L854)
- [ ] <a id="series-dt-orig"></a>[`pandas.Series.dt.orig`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexes/accessors.py#L71) (observed) Compare the value and type with the underlying state. Check availability, mutability and invalidation after a change. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/accessors/test_dt_accessor.py#L854)
- [ ] <a id="series-dt-week"></a>[`pandas.Series.dt.week`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/accessor.py#L108) Check weekday numbering, leap years, ISO week years and missing entries near New Year. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/accessors/test_dt_accessor.py#L854)
- [ ] <a id="series-dt-weekofyear"></a>[`pandas.Series.dt.weekofyear`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/accessor.py#L108) Check weekday numbering, leap years, ISO week years and missing entries near New Year. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/accessors/test_dt_accessor.py#L854)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="series-dt-dir"></a>[`pandas.Series.dt.__dir__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/accessor.py#L49) Inspect label and attribute collisions, assignment behavior and invalidation of cached metadata. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/accessors/test_dt_accessor.py#L66)
- [ ] <a id="series-dt-repr"></a>[`pandas.Series.dt.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L107) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/accessors/test_dt_accessor.py#L854)
- [ ] <a id="series-dt-setattr"></a>[`pandas.Series.dt.__setattr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L158) Inspect label and attribute collisions, assignment behavior and invalidation of cached metadata. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/accessors/test_dt_accessor.py#L854)
- [ ] <a id="series-dt-sizeof"></a>[`pandas.Series.dt.__sizeof__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L125) Compare memory reporting across empty and shared buffers, including deep object storage. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/accessors/test_dt_accessor.py#L854)
- [ ] <a id="series-dt-constructor"></a>[`pandas.Series.dt._constructor`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L101) Exercise a subclass across slicing and reshaping. Inspect the constructed type, metadata propagation and sharing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/accessors/test_dt_accessor.py#L854)
