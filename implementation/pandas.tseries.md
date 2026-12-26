# `pandas.tseries`

[All topics](../README.md) · [Source index](README.md) · [Locations](../interfaces/locations.csv) · [Audit guide](../guide.md)

Check inputs, return values, state, errors and callers. Follow a linked spelling to review its public behavior.

[pandas/tseries/__init__.py](#section-pandas-tseries-init-py) · [pandas/tseries/api.py](#section-pandas-tseries-api-py) · [pandas/tseries/frequencies.py](#section-pandas-tseries-frequencies-py) · [pandas/tseries/holiday.py](#section-pandas-tseries-holiday-py) · [pandas/tseries/offsets.py](#section-pandas-tseries-offsets-py)

<a id="section-pandas-tseries-init-py"></a>

## `pandas/tseries/__init__.py`

<a id="file-pandas-tseries-init-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/__init__.py)


<a id="section-pandas-tseries-api-py"></a>

## `pandas/tseries/api.py`

<a id="file-pandas-tseries-api-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/api.py)


<a id="section-pandas-tseries-frequencies-py"></a>

## `pandas/tseries/frequencies.py`

<a id="file-pandas-tseries-frequencies-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py)

- [ ] <a id="frequencies-py-get-period-alias-l65"></a>[`get_period_alias`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L65) (function) · [`pandas.tseries.frequencies.get_period_alias`](../modules/pandas.tseries.frequencies.md#tseries-frequencies-get-period-alias)
- [ ] <a id="frequencies-py-maybe-convert-inferred-freq-l72"></a>[`maybe_convert_inferred_freq`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L72) (function)
- [ ] <a id="frequencies-py-infer-freq-str-l120"></a>[`infer_freq_str`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L120) (function)
- [ ] <a id="frequencies-py-infer-freq-l176"></a>[`infer_freq`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L176) (function) · [`pandas.infer_freq`](../reference/general_functions.md#infer-freq) · [Other names](public.csv)
- [ ] <a id="frequencies-py-frequencyinferer-l228"></a>[`_FrequencyInferer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L228) (class)
- [ ] <a id="frequencies-py-frequencyinferer-init-l233"></a>[`_FrequencyInferer.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L233) (method)
- [ ] <a id="frequencies-py-frequencyinferer-deltas-l265"></a>[`_FrequencyInferer.deltas`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L265) (method)
- [ ] <a id="frequencies-py-frequencyinferer-deltas-asi8-l269"></a>[`_FrequencyInferer.deltas_asi8`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L269) (method)
- [ ] <a id="frequencies-py-frequencyinferer-is-unique-l275"></a>[`_FrequencyInferer.is_unique`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L275) (method)
- [ ] <a id="frequencies-py-frequencyinferer-is-unique-asi8-l279"></a>[`_FrequencyInferer.is_unique_asi8`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L279) (method)
- [ ] <a id="frequencies-py-frequencyinferer-get-freq-l282"></a>[`_FrequencyInferer.get_freq`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L282) (method)
- [ ] <a id="frequencies-py-frequencyinferer-day-deltas-l333"></a>[`_FrequencyInferer.day_deltas`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L333) (method)
- [ ] <a id="frequencies-py-frequencyinferer-hour-deltas-l340"></a>[`_FrequencyInferer.hour_deltas`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L340) (method)
- [ ] <a id="frequencies-py-frequencyinferer-fields-l347"></a>[`_FrequencyInferer.fields`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L347) (method)
- [ ] <a id="frequencies-py-frequencyinferer-rep-stamp-l351"></a>[`_FrequencyInferer.rep_stamp`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L351) (method)
- [ ] <a id="frequencies-py-frequencyinferer-month-position-check-l355"></a>[`_FrequencyInferer.month_position_check`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L355) (method)
- [ ] <a id="frequencies-py-frequencyinferer-mdiffs-l359"></a>[`_FrequencyInferer.mdiffs`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L359) (method)
- [ ] <a id="frequencies-py-frequencyinferer-ydiffs-l364"></a>[`_FrequencyInferer.ydiffs`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L364) (method)
- [ ] <a id="frequencies-py-frequencyinferer-infer-daily-rule-l367"></a>[`_FrequencyInferer._infer_daily_rule`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L367) (method)
- [ ] <a id="frequencies-py-frequencyinferer-get-daily-rule-l406"></a>[`_FrequencyInferer._get_daily_rule`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L406) (method)
- [ ] <a id="frequencies-py-frequencyinferer-get-annual-rule-l417"></a>[`_FrequencyInferer._get_annual_rule`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L417) (method)
- [ ] <a id="frequencies-py-frequencyinferer-get-quarterly-rule-l431"></a>[`_FrequencyInferer._get_quarterly_rule`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L431) (method)
- [ ] <a id="frequencies-py-frequencyinferer-get-monthly-rule-l445"></a>[`_FrequencyInferer._get_monthly_rule`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L445) (method)
- [ ] <a id="frequencies-py-frequencyinferer-is-business-daily-l455"></a>[`_FrequencyInferer._is_business_daily`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L455) (method)
- [ ] <a id="frequencies-py-frequencyinferer-get-wom-rule-l474"></a>[`_FrequencyInferer._get_wom_rule`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L474) (method)
- [ ] <a id="frequencies-py-timedeltafrequencyinferer-l492"></a>[`_TimedeltaFrequencyInferer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L492) (class)
- [ ] <a id="frequencies-py-timedeltafrequencyinferer-infer-daily-rule-l493"></a>[`_TimedeltaFrequencyInferer._infer_daily_rule`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L493) (method)
- [ ] <a id="frequencies-py-is-multiple-l498"></a>[`_is_multiple`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L498) (function)
- [ ] <a id="frequencies-py-maybe-add-count-l502"></a>[`_maybe_add_count`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L502) (function)
- [ ] <a id="frequencies-py-is-subperiod-l515"></a>[`is_subperiod`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L515) (function) · [`pandas.tseries.frequencies.is_subperiod`](../modules/pandas.tseries.frequencies.md#tseries-frequencies-is-subperiod)
- [ ] <a id="frequencies-py-is-superperiod-l576"></a>[`is_superperiod`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L576) (function) · [`pandas.tseries.frequencies.is_superperiod`](../modules/pandas.tseries.frequencies.md#tseries-frequencies-is-superperiod)
- [ ] <a id="frequencies-py-maybe-coerce-freq-l638"></a>[`_maybe_coerce_freq`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L638) (function)
- [ ] <a id="frequencies-py-quarter-months-conform-l663"></a>[`_quarter_months_conform`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L663) (function)
- [ ] <a id="frequencies-py-is-annual-l669"></a>[`_is_annual`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L669) (function)
- [ ] <a id="frequencies-py-is-quarterly-l674"></a>[`_is_quarterly`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L674) (function)
- [ ] <a id="frequencies-py-is-monthly-l679"></a>[`_is_monthly`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L679) (function)
- [ ] <a id="frequencies-py-is-weekly-l684"></a>[`_is_weekly`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/frequencies.py#L684) (function)

<a id="section-pandas-tseries-holiday-py"></a>

## `pandas/tseries/holiday.py`

<a id="file-pandas-tseries-holiday-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py)

- [ ] <a id="holiday-py-next-monday-l46"></a>[`next_monday`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L46) (function) · [`pandas.tseries.holiday.next_monday`](../reference/offset_frequency.md#tseries-holiday-next-monday)
- [ ] <a id="holiday-py-next-monday-or-tuesday-l87"></a>[`next_monday_or_tuesday`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L87) (function) · [`pandas.tseries.holiday.next_monday_or_tuesday`](../reference/offset_frequency.md#tseries-holiday-next-monday-or-tuesday)
- [ ] <a id="holiday-py-previous-friday-l132"></a>[`previous_friday`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L132) (function) · [`pandas.tseries.holiday.previous_friday`](../reference/offset_frequency.md#tseries-holiday-previous-friday)
- [ ] <a id="holiday-py-sunday-to-monday-l172"></a>[`sunday_to_monday`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L172) (function) · [`pandas.tseries.holiday.sunday_to_monday`](../reference/offset_frequency.md#tseries-holiday-sunday-to-monday)
- [ ] <a id="holiday-py-weekend-to-monday-l211"></a>[`weekend_to_monday`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L211) (function) · [`pandas.tseries.holiday.weekend_to_monday`](../reference/offset_frequency.md#tseries-holiday-weekend-to-monday)
- [ ] <a id="holiday-py-nearest-workday-l252"></a>[`nearest_workday`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L252) (function) · [`pandas.tseries.holiday.nearest_workday`](../reference/offset_frequency.md#tseries-holiday-nearest-workday)
- [ ] <a id="holiday-py-next-workday-l293"></a>[`next_workday`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L293) (function) · [`pandas.tseries.holiday.next_workday`](../reference/offset_frequency.md#tseries-holiday-next-workday)
- [ ] <a id="holiday-py-previous-workday-l335"></a>[`previous_workday`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L335) (function) · [`pandas.tseries.holiday.previous_workday`](../reference/offset_frequency.md#tseries-holiday-previous-workday)
- [ ] <a id="holiday-py-before-nearest-workday-l377"></a>[`before_nearest_workday`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L377) (function) · [`pandas.tseries.holiday.before_nearest_workday`](../reference/offset_frequency.md#tseries-holiday-before-nearest-workday)
- [ ] <a id="holiday-py-after-nearest-workday-l414"></a>[`after_nearest_workday`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L414) (function) · [`pandas.tseries.holiday.after_nearest_workday`](../reference/offset_frequency.md#tseries-holiday-after-nearest-workday)
- [ ] <a id="holiday-py-holiday-l450"></a>[`Holiday`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L450) (class) · [`pandas.tseries.holiday.Holiday`](../reference/offset_frequency.md#tseries-holiday-holiday)
- [ ] <a id="holiday-py-holiday-init-l535"></a>[`Holiday.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L535) (method)
- [ ] <a id="holiday-py-holiday-repr-l579"></a>[`Holiday.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L579) (method) · [`pandas.tseries.holiday.Holiday.__repr__`](../objects/tseries.holiday/Holiday.md#tseries-holiday-holiday-repr)
- [ ] <a id="holiday-py-holiday-dates-l595"></a>[`Holiday.dates`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L595) (method)
- [ ] <a id="holiday-py-holiday-dates-l598"></a>[`Holiday.dates`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L598) (method)
- [ ] <a id="holiday-py-holiday-dates-l603"></a>[`Holiday.dates`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L603) (method)
- [ ] <a id="holiday-py-holiday-dates-l605"></a>[`Holiday.dates`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L605) (method) · [`pandas.tseries.holiday.Holiday.dates`](../reference/offset_frequency.md#tseries-holiday-holiday-dates)
- [ ] <a id="holiday-py-holiday-reference-dates-l688"></a>[`Holiday._reference_dates`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L688) (method)
- [ ] <a id="holiday-py-holiday-apply-rule-l723"></a>[`Holiday._apply_rule`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L723) (method)
- [ ] <a id="holiday-py-holiday-apply-rule-lambda-30-l740"></a>[`Holiday._apply_rule.<lambda:30>`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L740) (lambda)
- [ ] <a id="holiday-py-register-l759"></a>[`register`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L759) (function) · [`pandas.tseries.holiday.register`](../reference/offset_frequency.md#tseries-holiday-register)
- [ ] <a id="holiday-py-get-calendar-l800"></a>[`get_calendar`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L800) (function) · [`pandas.tseries.holiday.get_calendar`](../reference/offset_frequency.md#tseries-holiday-get-calendar)
- [ ] <a id="holiday-py-holidaycalendarmetaclass-l848"></a>[`HolidayCalendarMetaClass`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L848) (class)
- [ ] <a id="holiday-py-holidaycalendarmetaclass-new-l849"></a>[`HolidayCalendarMetaClass.__new__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L849) (method)
- [ ] <a id="holiday-py-abstractholidaycalendar-l855"></a>[`AbstractHolidayCalendar`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L855) (class) · [`pandas.tseries.holiday.AbstractHolidayCalendar`](../reference/offset_frequency.md#tseries-holiday-abstractholidaycalendar)
- [ ] <a id="holiday-py-abstractholidaycalendar-init-l894"></a>[`AbstractHolidayCalendar.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L894) (method)
- [ ] <a id="holiday-py-abstractholidaycalendar-rule-from-name-l903"></a>[`AbstractHolidayCalendar.rule_from_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L903) (method) · [`pandas.tseries.holiday.AbstractHolidayCalendar.rule_from_name`](../reference/offset_frequency.md#tseries-holiday-abstractholidaycalendar-rule-from-name) · [Other names](public.csv)
- [ ] <a id="holiday-py-abstractholidaycalendar-holidays-l940"></a>[`AbstractHolidayCalendar.holidays`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L940) (method) · [`pandas.tseries.holiday.AbstractHolidayCalendar.holidays`](../reference/offset_frequency.md#tseries-holiday-abstractholidaycalendar-holidays) · [Other names](public.csv)
- [ ] <a id="holiday-py-abstractholidaycalendar-merge-class-l1020"></a>[`AbstractHolidayCalendar.merge_class`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L1020) (method) · [`pandas.tseries.holiday.AbstractHolidayCalendar.merge_class`](../reference/offset_frequency.md#tseries-holiday-abstractholidaycalendar-merge-class) · [Other names](public.csv)
- [ ] <a id="holiday-py-abstractholidaycalendar-merge-l1082"></a>[`AbstractHolidayCalendar.merge`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L1082) (method) · [`pandas.tseries.holiday.AbstractHolidayCalendar.merge`](../reference/offset_frequency.md#tseries-holiday-abstractholidaycalendar-merge) · [Other names](public.csv)
- [ ] <a id="holiday-py-usfederalholidaycalendar-l1156"></a>[`USFederalHolidayCalendar`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L1156) (class) · [`pandas.tseries.holiday.USFederalHolidayCalendar`](../reference/offset_frequency.md#tseries-holiday-usfederalholidaycalendar)
- [ ] <a id="holiday-py-holidaycalendarfactory-l1213"></a>[`HolidayCalendarFactory`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/holiday.py#L1213) (function) · [`pandas.tseries.holiday.HolidayCalendarFactory`](../reference/offset_frequency.md#tseries-holiday-holidaycalendarfactory)

<a id="section-pandas-tseries-offsets-py"></a>

## `pandas/tseries/offsets.py`

<a id="file-pandas-tseries-offsets-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tseries/offsets.py)
