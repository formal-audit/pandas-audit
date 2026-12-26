# Parameter choices for Date offsets / Frequencies / Holiday calendars

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

[tseries.frequencies.to_offset](#section-pandas-tseries-frequencies-to-offset) · [tseries.holiday.AbstractHolidayCalendar.holidays](#section-pandas-tseries-holiday-abstractholidaycalendar-holidays) · [tseries.holiday.AbstractHolidayCalendar.merge](#section-pandas-tseries-holiday-abstractholidaycalendar-merge) · [tseries.holiday.Holiday.dates](#section-pandas-tseries-holiday-holiday-dates) · [tseries.offsets.BDay](#section-pandas-tseries-offsets-bday) · [tseries.offsets.BHalfYearBegin](#section-pandas-tseries-offsets-bhalfyearbegin) · [tseries.offsets.BHalfYearEnd](#section-pandas-tseries-offsets-bhalfyearend) · [tseries.offsets.BMonthBegin](#section-pandas-tseries-offsets-bmonthbegin) · [tseries.offsets.BMonthEnd](#section-pandas-tseries-offsets-bmonthend) · [tseries.offsets.BQuarterBegin](#section-pandas-tseries-offsets-bquarterbegin) · [tseries.offsets.BQuarterEnd](#section-pandas-tseries-offsets-bquarterend) · [tseries.offsets.BYearBegin](#section-pandas-tseries-offsets-byearbegin) · [tseries.offsets.BYearEnd](#section-pandas-tseries-offsets-byearend) · [tseries.offsets.BusinessDay](#section-pandas-tseries-offsets-businessday) · [tseries.offsets.BusinessHour](#section-pandas-tseries-offsets-businesshour) · [tseries.offsets.BusinessMonthBegin](#section-pandas-tseries-offsets-businessmonthbegin) · [tseries.offsets.BusinessMonthEnd](#section-pandas-tseries-offsets-businessmonthend) · [tseries.offsets.CBMonthBegin](#section-pandas-tseries-offsets-cbmonthbegin) · [tseries.offsets.CBMonthEnd](#section-pandas-tseries-offsets-cbmonthend) · [tseries.offsets.CDay](#section-pandas-tseries-offsets-cday) · [tseries.offsets.CustomBusinessDay](#section-pandas-tseries-offsets-custombusinessday) · [tseries.offsets.CustomBusinessHour](#section-pandas-tseries-offsets-custombusinesshour) · [tseries.offsets.CustomBusinessMonthBegin](#section-pandas-tseries-offsets-custombusinessmonthbegin) · [tseries.offsets.CustomBusinessMonthEnd](#section-pandas-tseries-offsets-custombusinessmonthend) · [tseries.offsets.DateOffset](#section-pandas-tseries-offsets-dateoffset) · [tseries.offsets.Easter](#section-pandas-tseries-offsets-easter) · [tseries.offsets.FY5253](#section-pandas-tseries-offsets-fy5253) · [tseries.offsets.FY5253Quarter](#section-pandas-tseries-offsets-fy5253quarter) · [tseries.offsets.HalfYearBegin](#section-pandas-tseries-offsets-halfyearbegin) · [tseries.offsets.HalfYearEnd](#section-pandas-tseries-offsets-halfyearend) · [tseries.offsets.LastWeekOfMonth](#section-pandas-tseries-offsets-lastweekofmonth) · [tseries.offsets.MonthBegin](#section-pandas-tseries-offsets-monthbegin) · [tseries.offsets.MonthEnd](#section-pandas-tseries-offsets-monthend) · [tseries.offsets.QuarterBegin](#section-pandas-tseries-offsets-quarterbegin) · [tseries.offsets.QuarterEnd](#section-pandas-tseries-offsets-quarterend) · [tseries.offsets.SemiMonthBegin](#section-pandas-tseries-offsets-semimonthbegin) · [tseries.offsets.SemiMonthEnd](#section-pandas-tseries-offsets-semimonthend) · [tseries.offsets.Week](#section-pandas-tseries-offsets-week) · [tseries.offsets.WeekOfMonth](#section-pandas-tseries-offsets-weekofmonth) · [tseries.offsets.YearBegin](#section-pandas-tseries-offsets-yearbegin) · [tseries.offsets.YearEnd](#section-pandas-tseries-offsets-yearend)

<a id="section-pandas-tseries-frequencies-to-offset"></a>

## [`pandas.tseries.frequencies.to_offset`](../../reference/offset_frequency.md#tseries-frequencies-to-offset)

- [ ] <a id="tseries-frequencies-to-offset-is-period-false"></a>`pandas.tseries.frequencies.to_offset(is_period=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default, declaration, manual
- [ ] <a id="tseries-frequencies-to-offset-is-period-true"></a>`pandas.tseries.frequencies.to_offset(is_period=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default, declaration, manual

<a id="section-pandas-tseries-holiday-abstractholidaycalendar-holidays"></a>

## [`pandas.tseries.holiday.AbstractHolidayCalendar.holidays`](../../reference/offset_frequency.md#tseries-holiday-abstractholidaycalendar-holidays)

- [ ] <a id="tseries-holiday-abstractholidaycalendar-holidays-return-name-false"></a>`pandas.tseries.holiday.AbstractHolidayCalendar.holidays(return_name=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="tseries-holiday-abstractholidaycalendar-holidays-return-name-true"></a>`pandas.tseries.holiday.AbstractHolidayCalendar.holidays(return_name=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-tseries-holiday-abstractholidaycalendar-merge"></a>

## [`pandas.tseries.holiday.AbstractHolidayCalendar.merge`](../../reference/offset_frequency.md#tseries-holiday-abstractholidaycalendar-merge)

- [ ] <a id="tseries-holiday-abstractholidaycalendar-merge-inplace-false"></a>`pandas.tseries.holiday.AbstractHolidayCalendar.merge(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="tseries-holiday-abstractholidaycalendar-merge-inplace-true"></a>`pandas.tseries.holiday.AbstractHolidayCalendar.merge(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual

<a id="section-pandas-tseries-holiday-holiday-dates"></a>

## [`pandas.tseries.holiday.Holiday.dates`](../../reference/offset_frequency.md#tseries-holiday-holiday-dates)

- [ ] <a id="tseries-holiday-holiday-dates-return-name-false"></a>`pandas.tseries.holiday.Holiday.dates(return_name=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="tseries-holiday-holiday-dates-return-name-true"></a>`pandas.tseries.holiday.Holiday.dates(return_name=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual

<a id="section-pandas-tseries-offsets-bday"></a>

## [`pandas.tseries.offsets.BDay`](../../reference/offset_frequency.md#tseries-offsets-bday)

- [ ] <a id="tseries-offsets-bday-normalize-false"></a>`pandas.tseries.offsets.BDay(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring
- [ ] <a id="tseries-offsets-bday-normalize-true"></a>`pandas.tseries.offsets.BDay(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring

<a id="section-pandas-tseries-offsets-bhalfyearbegin"></a>

## [`pandas.tseries.offsets.BHalfYearBegin`](../../reference/offset_frequency.md#tseries-offsets-bhalfyearbegin)

- [ ] <a id="tseries-offsets-bhalfyearbegin-normalize-false"></a>`pandas.tseries.offsets.BHalfYearBegin(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-bhalfyearbegin-normalize-true"></a>`pandas.tseries.offsets.BHalfYearBegin(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-bhalfyearend"></a>

## [`pandas.tseries.offsets.BHalfYearEnd`](../../reference/offset_frequency.md#tseries-offsets-bhalfyearend)

- [ ] <a id="tseries-offsets-bhalfyearend-normalize-false"></a>`pandas.tseries.offsets.BHalfYearEnd(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-bhalfyearend-normalize-true"></a>`pandas.tseries.offsets.BHalfYearEnd(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-bmonthbegin"></a>

## [`pandas.tseries.offsets.BMonthBegin`](../../reference/offset_frequency.md#tseries-offsets-bmonthbegin)

- [ ] <a id="tseries-offsets-bmonthbegin-normalize-false"></a>`pandas.tseries.offsets.BMonthBegin(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring
- [ ] <a id="tseries-offsets-bmonthbegin-normalize-true"></a>`pandas.tseries.offsets.BMonthBegin(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring

<a id="section-pandas-tseries-offsets-bmonthend"></a>

## [`pandas.tseries.offsets.BMonthEnd`](../../reference/offset_frequency.md#tseries-offsets-bmonthend)

- [ ] <a id="tseries-offsets-bmonthend-normalize-false"></a>`pandas.tseries.offsets.BMonthEnd(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring
- [ ] <a id="tseries-offsets-bmonthend-normalize-true"></a>`pandas.tseries.offsets.BMonthEnd(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring

<a id="section-pandas-tseries-offsets-bquarterbegin"></a>

## [`pandas.tseries.offsets.BQuarterBegin`](../../reference/offset_frequency.md#tseries-offsets-bquarterbegin)

- [ ] <a id="tseries-offsets-bquarterbegin-normalize-false"></a>`pandas.tseries.offsets.BQuarterBegin(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-bquarterbegin-normalize-true"></a>`pandas.tseries.offsets.BQuarterBegin(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-bquarterend"></a>

## [`pandas.tseries.offsets.BQuarterEnd`](../../reference/offset_frequency.md#tseries-offsets-bquarterend)

- [ ] <a id="tseries-offsets-bquarterend-normalize-false"></a>`pandas.tseries.offsets.BQuarterEnd(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-bquarterend-normalize-true"></a>`pandas.tseries.offsets.BQuarterEnd(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-byearbegin"></a>

## [`pandas.tseries.offsets.BYearBegin`](../../reference/offset_frequency.md#tseries-offsets-byearbegin)

- [ ] <a id="tseries-offsets-byearbegin-normalize-false"></a>`pandas.tseries.offsets.BYearBegin(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-byearbegin-normalize-true"></a>`pandas.tseries.offsets.BYearBegin(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-byearend"></a>

## [`pandas.tseries.offsets.BYearEnd`](../../reference/offset_frequency.md#tseries-offsets-byearend)

- [ ] <a id="tseries-offsets-byearend-normalize-false"></a>`pandas.tseries.offsets.BYearEnd(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-byearend-normalize-true"></a>`pandas.tseries.offsets.BYearEnd(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-businessday"></a>

## [`pandas.tseries.offsets.BusinessDay`](../../reference/offset_frequency.md#tseries-offsets-businessday)

- [ ] <a id="tseries-offsets-businessday-normalize-false"></a>`pandas.tseries.offsets.BusinessDay(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-businessday-normalize-true"></a>`pandas.tseries.offsets.BusinessDay(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-businesshour"></a>

## [`pandas.tseries.offsets.BusinessHour`](../../reference/offset_frequency.md#tseries-offsets-businesshour)

- [ ] <a id="tseries-offsets-businesshour-normalize-false"></a>`pandas.tseries.offsets.BusinessHour(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-businesshour-normalize-true"></a>`pandas.tseries.offsets.BusinessHour(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-businessmonthbegin"></a>

## [`pandas.tseries.offsets.BusinessMonthBegin`](../../reference/offset_frequency.md#tseries-offsets-businessmonthbegin)

- [ ] <a id="tseries-offsets-businessmonthbegin-normalize-false"></a>`pandas.tseries.offsets.BusinessMonthBegin(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-businessmonthbegin-normalize-true"></a>`pandas.tseries.offsets.BusinessMonthBegin(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-businessmonthend"></a>

## [`pandas.tseries.offsets.BusinessMonthEnd`](../../reference/offset_frequency.md#tseries-offsets-businessmonthend)

- [ ] <a id="tseries-offsets-businessmonthend-normalize-false"></a>`pandas.tseries.offsets.BusinessMonthEnd(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-businessmonthend-normalize-true"></a>`pandas.tseries.offsets.BusinessMonthEnd(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-cbmonthbegin"></a>

## [`pandas.tseries.offsets.CBMonthBegin`](../../reference/offset_frequency.md#tseries-offsets-cbmonthbegin)

- [ ] <a id="tseries-offsets-cbmonthbegin-normalize-false"></a>`pandas.tseries.offsets.CBMonthBegin(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. boolean default, declaration
- [ ] <a id="tseries-offsets-cbmonthbegin-normalize-true"></a>`pandas.tseries.offsets.CBMonthBegin(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. boolean default, declaration

<a id="section-pandas-tseries-offsets-cbmonthend"></a>

## [`pandas.tseries.offsets.CBMonthEnd`](../../reference/offset_frequency.md#tseries-offsets-cbmonthend)

- [ ] <a id="tseries-offsets-cbmonthend-normalize-false"></a>`pandas.tseries.offsets.CBMonthEnd(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. boolean default, declaration
- [ ] <a id="tseries-offsets-cbmonthend-normalize-true"></a>`pandas.tseries.offsets.CBMonthEnd(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. boolean default, declaration

<a id="section-pandas-tseries-offsets-cday"></a>

## [`pandas.tseries.offsets.CDay`](../../reference/offset_frequency.md#tseries-offsets-cday)

- [ ] <a id="tseries-offsets-cday-normalize-false"></a>`pandas.tseries.offsets.CDay(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring
- [ ] <a id="tseries-offsets-cday-normalize-true"></a>`pandas.tseries.offsets.CDay(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring

<a id="section-pandas-tseries-offsets-custombusinessday"></a>

## [`pandas.tseries.offsets.CustomBusinessDay`](../../reference/offset_frequency.md#tseries-offsets-custombusinessday)

- [ ] <a id="tseries-offsets-custombusinessday-normalize-false"></a>`pandas.tseries.offsets.CustomBusinessDay(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-custombusinessday-normalize-true"></a>`pandas.tseries.offsets.CustomBusinessDay(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-custombusinesshour"></a>

## [`pandas.tseries.offsets.CustomBusinessHour`](../../reference/offset_frequency.md#tseries-offsets-custombusinesshour)

- [ ] <a id="tseries-offsets-custombusinesshour-normalize-false"></a>`pandas.tseries.offsets.CustomBusinessHour(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-custombusinesshour-normalize-true"></a>`pandas.tseries.offsets.CustomBusinessHour(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-custombusinessmonthbegin"></a>

## [`pandas.tseries.offsets.CustomBusinessMonthBegin`](../../reference/offset_frequency.md#tseries-offsets-custombusinessmonthbegin)

- [ ] <a id="tseries-offsets-custombusinessmonthbegin-normalize-false"></a>`pandas.tseries.offsets.CustomBusinessMonthBegin(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. boolean default, declaration, manual
- [ ] <a id="tseries-offsets-custombusinessmonthbegin-normalize-true"></a>`pandas.tseries.offsets.CustomBusinessMonthBegin(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. boolean default, declaration, manual

<a id="section-pandas-tseries-offsets-custombusinessmonthend"></a>

## [`pandas.tseries.offsets.CustomBusinessMonthEnd`](../../reference/offset_frequency.md#tseries-offsets-custombusinessmonthend)

- [ ] <a id="tseries-offsets-custombusinessmonthend-normalize-false"></a>`pandas.tseries.offsets.CustomBusinessMonthEnd(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. boolean default, declaration, manual
- [ ] <a id="tseries-offsets-custombusinessmonthend-normalize-true"></a>`pandas.tseries.offsets.CustomBusinessMonthEnd(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. boolean default, declaration, manual

<a id="section-pandas-tseries-offsets-dateoffset"></a>

## [`pandas.tseries.offsets.DateOffset`](../../reference/offset_frequency.md#tseries-offsets-dateoffset)

- [ ] <a id="tseries-offsets-dateoffset-normalize-false"></a>`pandas.tseries.offsets.DateOffset(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-dateoffset-normalize-true"></a>`pandas.tseries.offsets.DateOffset(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-dateoffset-weekday-0"></a>`pandas.tseries.offsets.DateOffset(weekday=0)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-dateoffset-weekday-1"></a>`pandas.tseries.offsets.DateOffset(weekday=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-dateoffset-weekday-6"></a>`pandas.tseries.offsets.DateOffset(weekday=6)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual

<a id="section-pandas-tseries-offsets-easter"></a>

## [`pandas.tseries.offsets.Easter`](../../reference/offset_frequency.md#tseries-offsets-easter)

- [ ] <a id="tseries-offsets-easter-normalize-false"></a>`pandas.tseries.offsets.Easter(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-easter-normalize-true"></a>`pandas.tseries.offsets.Easter(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-fy5253"></a>

## [`pandas.tseries.offsets.FY5253`](../../reference/offset_frequency.md#tseries-offsets-fy5253)

- [ ] <a id="tseries-offsets-fy5253-normalize-false"></a>`pandas.tseries.offsets.FY5253(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-fy5253-normalize-true"></a>`pandas.tseries.offsets.FY5253(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-fy5253-startingmonth-1"></a>`pandas.tseries.offsets.FY5253(startingMonth=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-fy5253-startingmonth-2"></a>`pandas.tseries.offsets.FY5253(startingMonth=2)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-fy5253-variation-last"></a>`pandas.tseries.offsets.FY5253(variation='last')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="tseries-offsets-fy5253-variation-nearest"></a>`pandas.tseries.offsets.FY5253(variation='nearest')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="tseries-offsets-fy5253-weekday-0"></a>`pandas.tseries.offsets.FY5253(weekday=0)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-fy5253-weekday-1"></a>`pandas.tseries.offsets.FY5253(weekday=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-fy5253-weekday-6"></a>`pandas.tseries.offsets.FY5253(weekday=6)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual

<a id="section-pandas-tseries-offsets-fy5253quarter"></a>

## [`pandas.tseries.offsets.FY5253Quarter`](../../reference/offset_frequency.md#tseries-offsets-fy5253quarter)

- [ ] <a id="tseries-offsets-fy5253quarter-normalize-false"></a>`pandas.tseries.offsets.FY5253Quarter(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-fy5253quarter-normalize-true"></a>`pandas.tseries.offsets.FY5253Quarter(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-fy5253quarter-qtr-with-extra-week-1"></a>`pandas.tseries.offsets.FY5253Quarter(qtr_with_extra_week=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-fy5253quarter-qtr-with-extra-week-2"></a>`pandas.tseries.offsets.FY5253Quarter(qtr_with_extra_week=2)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-fy5253quarter-qtr-with-extra-week-3"></a>`pandas.tseries.offsets.FY5253Quarter(qtr_with_extra_week=3)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-fy5253quarter-qtr-with-extra-week-4"></a>`pandas.tseries.offsets.FY5253Quarter(qtr_with_extra_week=4)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-fy5253quarter-startingmonth-1"></a>`pandas.tseries.offsets.FY5253Quarter(startingMonth=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-fy5253quarter-startingmonth-12"></a>`pandas.tseries.offsets.FY5253Quarter(startingMonth=12)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-fy5253quarter-startingmonth-2"></a>`pandas.tseries.offsets.FY5253Quarter(startingMonth=2)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-fy5253quarter-variation-last"></a>`pandas.tseries.offsets.FY5253Quarter(variation='last')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="tseries-offsets-fy5253quarter-variation-nearest"></a>`pandas.tseries.offsets.FY5253Quarter(variation='nearest')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="tseries-offsets-fy5253quarter-weekday-0"></a>`pandas.tseries.offsets.FY5253Quarter(weekday=0)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-fy5253quarter-weekday-1"></a>`pandas.tseries.offsets.FY5253Quarter(weekday=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-fy5253quarter-weekday-6"></a>`pandas.tseries.offsets.FY5253Quarter(weekday=6)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual

<a id="section-pandas-tseries-offsets-halfyearbegin"></a>

## [`pandas.tseries.offsets.HalfYearBegin`](../../reference/offset_frequency.md#tseries-offsets-halfyearbegin)

- [ ] <a id="tseries-offsets-halfyearbegin-normalize-false"></a>`pandas.tseries.offsets.HalfYearBegin(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-halfyearbegin-normalize-true"></a>`pandas.tseries.offsets.HalfYearBegin(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-halfyearend"></a>

## [`pandas.tseries.offsets.HalfYearEnd`](../../reference/offset_frequency.md#tseries-offsets-halfyearend)

- [ ] <a id="tseries-offsets-halfyearend-normalize-false"></a>`pandas.tseries.offsets.HalfYearEnd(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-halfyearend-normalize-true"></a>`pandas.tseries.offsets.HalfYearEnd(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-lastweekofmonth"></a>

## [`pandas.tseries.offsets.LastWeekOfMonth`](../../reference/offset_frequency.md#tseries-offsets-lastweekofmonth)

- [ ] <a id="tseries-offsets-lastweekofmonth-normalize-false"></a>`pandas.tseries.offsets.LastWeekOfMonth(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-lastweekofmonth-normalize-true"></a>`pandas.tseries.offsets.LastWeekOfMonth(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-lastweekofmonth-weekday-0"></a>`pandas.tseries.offsets.LastWeekOfMonth(weekday=0)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-lastweekofmonth-weekday-1"></a>`pandas.tseries.offsets.LastWeekOfMonth(weekday=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-lastweekofmonth-weekday-6"></a>`pandas.tseries.offsets.LastWeekOfMonth(weekday=6)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual

<a id="section-pandas-tseries-offsets-monthbegin"></a>

## [`pandas.tseries.offsets.MonthBegin`](../../reference/offset_frequency.md#tseries-offsets-monthbegin)

- [ ] <a id="tseries-offsets-monthbegin-normalize-false"></a>`pandas.tseries.offsets.MonthBegin(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-monthbegin-normalize-true"></a>`pandas.tseries.offsets.MonthBegin(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-monthend"></a>

## [`pandas.tseries.offsets.MonthEnd`](../../reference/offset_frequency.md#tseries-offsets-monthend)

- [ ] <a id="tseries-offsets-monthend-normalize-false"></a>`pandas.tseries.offsets.MonthEnd(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-monthend-normalize-true"></a>`pandas.tseries.offsets.MonthEnd(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-quarterbegin"></a>

## [`pandas.tseries.offsets.QuarterBegin`](../../reference/offset_frequency.md#tseries-offsets-quarterbegin)

- [ ] <a id="tseries-offsets-quarterbegin-normalize-false"></a>`pandas.tseries.offsets.QuarterBegin(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-quarterbegin-normalize-true"></a>`pandas.tseries.offsets.QuarterBegin(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-quarterend"></a>

## [`pandas.tseries.offsets.QuarterEnd`](../../reference/offset_frequency.md#tseries-offsets-quarterend)

- [ ] <a id="tseries-offsets-quarterend-normalize-false"></a>`pandas.tseries.offsets.QuarterEnd(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-quarterend-normalize-true"></a>`pandas.tseries.offsets.QuarterEnd(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-semimonthbegin"></a>

## [`pandas.tseries.offsets.SemiMonthBegin`](../../reference/offset_frequency.md#tseries-offsets-semimonthbegin)

- [ ] <a id="tseries-offsets-semimonthbegin-day-of-month-1"></a>`pandas.tseries.offsets.SemiMonthBegin(day_of_month=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-semimonthbegin-day-of-month-27"></a>`pandas.tseries.offsets.SemiMonthBegin(day_of_month=27)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-semimonthbegin-day-of-month-3"></a>`pandas.tseries.offsets.SemiMonthBegin(day_of_month=3)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-semimonthbegin-normalize-false"></a>`pandas.tseries.offsets.SemiMonthBegin(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-semimonthbegin-normalize-true"></a>`pandas.tseries.offsets.SemiMonthBegin(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-semimonthend"></a>

## [`pandas.tseries.offsets.SemiMonthEnd`](../../reference/offset_frequency.md#tseries-offsets-semimonthend)

- [ ] <a id="tseries-offsets-semimonthend-day-of-month-1"></a>`pandas.tseries.offsets.SemiMonthEnd(day_of_month=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-semimonthend-day-of-month-27"></a>`pandas.tseries.offsets.SemiMonthEnd(day_of_month=27)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-semimonthend-day-of-month-3"></a>`pandas.tseries.offsets.SemiMonthEnd(day_of_month=3)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-semimonthend-normalize-false"></a>`pandas.tseries.offsets.SemiMonthEnd(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-semimonthend-normalize-true"></a>`pandas.tseries.offsets.SemiMonthEnd(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-week"></a>

## [`pandas.tseries.offsets.Week`](../../reference/offset_frequency.md#tseries-offsets-week)

- [ ] <a id="tseries-offsets-week-normalize-false"></a>`pandas.tseries.offsets.Week(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-week-normalize-true"></a>`pandas.tseries.offsets.Week(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-weekofmonth"></a>

## [`pandas.tseries.offsets.WeekOfMonth`](../../reference/offset_frequency.md#tseries-offsets-weekofmonth)

- [ ] <a id="tseries-offsets-weekofmonth-normalize-false"></a>`pandas.tseries.offsets.WeekOfMonth(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-weekofmonth-normalize-true"></a>`pandas.tseries.offsets.WeekOfMonth(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-weekofmonth-week-0"></a>`pandas.tseries.offsets.WeekOfMonth(week=0)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-weekofmonth-week-1"></a>`pandas.tseries.offsets.WeekOfMonth(week=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-weekofmonth-week-2"></a>`pandas.tseries.offsets.WeekOfMonth(week=2)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-weekofmonth-week-3"></a>`pandas.tseries.offsets.WeekOfMonth(week=3)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-weekofmonth-weekday-0"></a>`pandas.tseries.offsets.WeekOfMonth(weekday=0)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-weekofmonth-weekday-1"></a>`pandas.tseries.offsets.WeekOfMonth(weekday=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="tseries-offsets-weekofmonth-weekday-6"></a>`pandas.tseries.offsets.WeekOfMonth(weekday=6)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual

<a id="section-pandas-tseries-offsets-yearbegin"></a>

## [`pandas.tseries.offsets.YearBegin`](../../reference/offset_frequency.md#tseries-offsets-yearbegin)

- [ ] <a id="tseries-offsets-yearbegin-normalize-false"></a>`pandas.tseries.offsets.YearBegin(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual
- [ ] <a id="tseries-offsets-yearbegin-normalize-true"></a>`pandas.tseries.offsets.YearBegin(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring, manual

<a id="section-pandas-tseries-offsets-yearend"></a>

## [`pandas.tseries.offsets.YearEnd`](../../reference/offset_frequency.md#tseries-offsets-yearend)

- [ ] <a id="tseries-offsets-yearend-normalize-false"></a>`pandas.tseries.offsets.YearEnd(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. boolean default, declaration, manual
- [ ] <a id="tseries-offsets-yearend-normalize-true"></a>`pandas.tseries.offsets.YearEnd(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. boolean default, declaration, manual
