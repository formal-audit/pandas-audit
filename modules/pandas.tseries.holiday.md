# `pandas.tseries.holiday`

[All topics](../README.md) · [Module map](README.md) · [Objects](../objects/README.md) · [Audit guide](../guide.md)

Follow a linked name for its review. Import visibility alone does not establish a public guarantee.

[Access](#section-access) · [Classes](#section-classes) · [Other visible names](#section-other-visible-names) · [Data and attributes](#section-data-and-attributes) · [Functions](#section-functions)

<a id="section-access"></a>

## Access

- [ ] <a id="tseries-holiday"></a>[`pandas.tseries.holiday`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/index.html) Check fresh import, exported names, lazy attributes and optional dependency behavior. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L1)

<a id="section-classes"></a>

## Classes

- [`pandas.tseries.holiday.AbstractHolidayCalendar`](../reference/offset_frequency.md#tseries-holiday-abstractholidaycalendar)
- [`pandas.tseries.holiday.Holiday`](../reference/offset_frequency.md#tseries-holiday-holiday)
- [`pandas.tseries.holiday.USFederalHolidayCalendar`](../reference/offset_frequency.md#tseries-holiday-usfederalholidaycalendar)

<a id="section-other-visible-names"></a>

## Other visible names

- [ ] <a id="tseries-holiday-baseoffset"></a>[`pandas.tseries.holiday.BaseOffset`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/offsets.pyx#L399) (exposed) Distinguish calendar shifts from elapsed durations. Test singular replacement fields, plural increments and normalization. [Alias target](../reference/offset_frequency.md#tseries-offsets-baseoffset) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/arithmetic/test_timedelta64.py#L2265)
- [ ] <a id="tseries-holiday-dateoffset"></a>[`pandas.tseries.holiday.DateOffset`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/offsets.pyx#L2336) (exposed) Distinguish calendar shifts from elapsed durations. Test singular replacement fields, plural increments and normalization. [Alias target](../reference/offset_frequency.md#tseries-offsets-dateoffset) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/tseries/offsets/test_offsets.py#L565)
- [ ] <a id="tseries-holiday-datetimeindex"></a>[`pandas.tseries.holiday.DatetimeIndex`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexes/datetimes.py#L116) (exposed) Check unit, timezone, missing values and bounds. Round trip through UTC and compare instants and wall times separately. [Alias target](../reference/indexing.md#datetimeindex) · [Choices](../interfaces/modes/exposed.md#tseries-holiday-datetimeindex-ambiguous-nat) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/indexes/datetimelike_/test_sort_values.py#L98)
- [ ] <a id="tseries-holiday-day"></a>[`pandas.tseries.holiday.Day`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/offsets.pyx#L1519) (exposed) Check elapsed ticks against integer units for signed multipliers, timezone changes and overflow. [Alias target](../reference/offset_frequency.md#tseries-offsets-day) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/tseries/offsets/test_dst.py#L275)
- [ ] <a id="tseries-holiday-easter"></a>[`pandas.tseries.holiday.Easter`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/offsets.pyx#L6892) (exposed) Compare dates with a published calendar and check shifts before, at and after the holiday. [Alias target](../reference/offset_frequency.md#tseries-offsets-easter) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/tseries/offsets/test_easter.py#L43)
- [ ] <a id="tseries-holiday-holidaycalendarmetaclass"></a>[`pandas.tseries.holiday.HolidayCalendarMetaClass`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L848) (exposed) Check constructor defaults, invariants, representation and behavior on empty or incompatible input.
- [ ] <a id="tseries-holiday-literal"></a>[`pandas.tseries.holiday.Literal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L9) (exposed) Compare the value and type with the underlying state. Check availability, mutability and invalidation after a change.
- [ ] <a id="tseries-holiday-performancewarning"></a>[`pandas.tseries.holiday.PerformanceWarning`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/errors/__init__.py#L64) (exposed) Trigger the warning at a public call site. Check its category, message, stack level and behavior under warnings-as-errors. [Alias target](../reference/testing.md#errors-performancewarning) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_put.py#L274)
- [ ] <a id="tseries-holiday-series"></a>[`pandas.tseries.holiday.Series`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/series.py#L219) (exposed) Reconstruct the labeled data from the input. Check index alignment, ragged input, dtype inference and mutation through shared buffers. [Alias target](../reference/series.md#series) · [Choices](../interfaces/modes/exposed.md#tseries-holiday-series-copy-false) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/json/test_json_table_schema_ext_dtype.py#L113)
- [ ] <a id="tseries-holiday-timestamp"></a>[`pandas.tseries.holiday.Timestamp`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/timestamps.pyx#L2012) (exposed) Check unit, timezone, missing values and bounds. Round trip through UTC and compare instants and wall times separately. [Alias target](../reference/arrays.md#timestamp) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/tseries/holiday/test_calendar.py#L20)
- [ ] <a id="tseries-holiday-concat"></a>[`pandas.tseries.holiday.concat`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/reshape/concat.py#L163) (exposed) Track source labels through axis alignment, key levels and dtype promotion. Test empty pieces and integrity checks. [Alias target](../reference/general_functions.md#concat) · [Choices](../interfaces/modes/exposed.md#tseries-holiday-concat-axis-columns) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/reshape/concat/test_append_common.py#L454)
- [ ] <a id="tseries-holiday-date-range"></a>[`pandas.tseries.holiday.date_range`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexes/datetimes.py#L2499) (exposed) Generate expected positions from the step. Check endpoint inclusion, negative steps and requested resolution. [Alias target](../reference/general_functions.md#date-range) · [Choices](../interfaces/modes/exposed.md#tseries-holiday-date-range-ambiguous-nat) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/arrays/test_datetimes.py#L821)
- [ ] <a id="tseries-holiday-datetime"></a>[`pandas.tseries.holiday.datetime`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L4) (exposed) Compare with the linked spelling, including signature, warnings, return type and exception behavior. [Alias target](pandas.io.sql.md#io-sql-datetime)
- [ ] <a id="tseries-holiday-holiday-calendars"></a>[`pandas.tseries.holiday.holiday_calendars`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L756) (exposed) Compare the value and type with the underlying state. Check availability, mutability and invalidation after a change.
- [ ] <a id="tseries-holiday-np"></a>[`pandas.tseries.holiday.np`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L1) (exposed) Check attribute access and direct import independently. Record the providing module and its exports.
- [ ] <a id="tseries-holiday-overload"></a>[`pandas.tseries.holiday.overload`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L10) (exposed) Compare with the linked spelling, including signature, warnings, return type and exception behavior. [Alias target](pandas.io.sql.md#io-sql-overload)
- [ ] <a id="tseries-holiday-timedelta"></a>[`pandas.tseries.holiday.timedelta`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L5) (exposed) Compare with the linked spelling, including signature, warnings, return type and exception behavior. [Alias target](pandas.io.stata.md#io-stata-timedelta)
- [ ] <a id="tseries-holiday-warnings"></a>[`pandas.tseries.holiday.warnings`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L1) (exposed) Check attribute access and direct import independently. Record the providing module and its exports.

<a id="section-data-and-attributes"></a>

## Data and attributes

- [ ] <a id="tseries-holiday-eastermonday"></a>[`pandas.tseries.holiday.EasterMonday`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L1153) (observed) Compare the holiday with a known Easter date. Check the offset, weekend adjustment and inclusive date range across years. [Members](../objects/tseries.holiday/EasterMonday.md)
- [ ] <a id="tseries-holiday-fr"></a>[`pandas.tseries.holiday.FR`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L15) (exported) Build a holiday using the weekday rule. Check forward and backward occurrences from dates on either side of a month boundary. [Members](../objects/tseries.holiday/FR.md)
- [ ] <a id="tseries-holiday-goodfriday"></a>[`pandas.tseries.holiday.GoodFriday`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L1151) (observed) Compare the holiday with a known Easter date. Check the offset, weekend adjustment and inclusive date range across years. [Members](../objects/tseries.holiday/GoodFriday.md)
- [ ] <a id="tseries-holiday-mo"></a>[`pandas.tseries.holiday.MO`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L16) Build a holiday using the weekday rule. Check forward and backward occurrences from dates on either side of a month boundary. [Members](../objects/tseries.holiday/MO.md) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/tseries/holiday/test_holiday.py#L219)
- [ ] <a id="tseries-holiday-sa"></a>[`pandas.tseries.holiday.SA`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L17) (exported) Build a holiday using the weekday rule. Check forward and backward occurrences from dates on either side of a month boundary. [Members](../objects/tseries.holiday/SA.md) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/tseries/holiday/test_holiday.py#L264)
- [ ] <a id="tseries-holiday-su"></a>[`pandas.tseries.holiday.SU`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L18) (exported) Build a holiday using the weekday rule. Check forward and backward occurrences from dates on either side of a month boundary. [Members](../objects/tseries.holiday/SU.md)
- [ ] <a id="tseries-holiday-th"></a>[`pandas.tseries.holiday.TH`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L19) (exported) Build a holiday using the weekday rule. Check forward and backward occurrences from dates on either side of a month boundary. [Members](../objects/tseries.holiday/TH.md)
- [ ] <a id="tseries-holiday-tu"></a>[`pandas.tseries.holiday.TU`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L20) (exported) Build a holiday using the weekday rule. Check forward and backward occurrences from dates on either side of a month boundary. [Members](../objects/tseries.holiday/TU.md)
- [ ] <a id="tseries-holiday-uscolumbusday"></a>[`pandas.tseries.holiday.USColumbusDay`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L1135) (observed) Derive the requested weekday occurrence independently and check the holiday name, active years and inclusive bounds. [Members](../objects/tseries.holiday/USColumbusDay.md)
- [ ] <a id="tseries-holiday-uslaborday"></a>[`pandas.tseries.holiday.USLaborDay`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L1134) Compare the holiday dates with explicit weekday calculations in May and September. Check years with different numbers of matching weekdays. [Members](../objects/tseries.holiday/USLaborDay.md)
- [ ] <a id="tseries-holiday-usmartinlutherkingjr"></a>[`pandas.tseries.holiday.USMartinLutherKingJr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L1141) (observed) Derive the requested weekday occurrence independently and check the holiday name, active years and inclusive bounds. [Members](../objects/tseries.holiday/USMartinLutherKingJr.md)
- [ ] <a id="tseries-holiday-usmemorialday"></a>[`pandas.tseries.holiday.USMemorialDay`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L1131) Compare the holiday dates with explicit weekday calculations in May and September. Check years with different numbers of matching weekdays. [Members](../objects/tseries.holiday/USMemorialDay.md)
- [ ] <a id="tseries-holiday-uspresidentsday"></a>[`pandas.tseries.holiday.USPresidentsDay`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L1148) (observed) Derive the requested weekday occurrence independently and check the holiday name, active years and inclusive bounds. [Members](../objects/tseries.holiday/USPresidentsDay.md)
- [ ] <a id="tseries-holiday-usthanksgivingday"></a>[`pandas.tseries.holiday.USThanksgivingDay`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L1138) (observed) Derive the requested weekday occurrence independently and check the holiday name, active years and inclusive bounds. [Members](../objects/tseries.holiday/USThanksgivingDay.md)
- [ ] <a id="tseries-holiday-we"></a>[`pandas.tseries.holiday.WE`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L21) (exported) Build a holiday using the weekday rule. Check forward and backward occurrences from dates on either side of a month boundary. [Members](../objects/tseries.holiday/WE.md)

<a id="section-functions"></a>

## Functions

- [`pandas.tseries.holiday.HolidayCalendarFactory`](../reference/offset_frequency.md#tseries-holiday-holidaycalendarfactory)
- [`pandas.tseries.holiday.after_nearest_workday`](../reference/offset_frequency.md#tseries-holiday-after-nearest-workday)
- [`pandas.tseries.holiday.before_nearest_workday`](../reference/offset_frequency.md#tseries-holiday-before-nearest-workday)
- [`pandas.tseries.holiday.get_calendar`](../reference/offset_frequency.md#tseries-holiday-get-calendar)
- [`pandas.tseries.holiday.nearest_workday`](../reference/offset_frequency.md#tseries-holiday-nearest-workday)
- [`pandas.tseries.holiday.next_monday`](../reference/offset_frequency.md#tseries-holiday-next-monday)
- [`pandas.tseries.holiday.next_monday_or_tuesday`](../reference/offset_frequency.md#tseries-holiday-next-monday-or-tuesday)
- [`pandas.tseries.holiday.next_workday`](../reference/offset_frequency.md#tseries-holiday-next-workday)
- [`pandas.tseries.holiday.previous_friday`](../reference/offset_frequency.md#tseries-holiday-previous-friday)
- [`pandas.tseries.holiday.previous_workday`](../reference/offset_frequency.md#tseries-holiday-previous-workday)
- [`pandas.tseries.holiday.register`](../reference/offset_frequency.md#tseries-holiday-register)
- [`pandas.tseries.holiday.sunday_to_monday`](../reference/offset_frequency.md#tseries-holiday-sunday-to-monday)
- [`pandas.tseries.holiday.weekend_to_monday`](../reference/offset_frequency.md#tseries-holiday-weekend-to-monday)
