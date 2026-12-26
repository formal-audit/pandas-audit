# `pandas.Period`

[All topics](../../README.md) · [Owner](../../reference/arrays.md#period) · [Object index](../README.md) · [Audit guide](../../guide.md)

Rebuild periods from ordinals and frequency. Check pre-epoch dates, anchored quarters and conversion between resolutions.

[Manual entries](#section-manual-entries) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-manual-entries"></a>

## Manual entries

- [`pandas.Period.asfreq`](../../reference/arrays.md#period-asfreq)
- [`pandas.Period.day`](../../reference/arrays.md#period-day)
- [`pandas.Period.day_of_week`](../../reference/arrays.md#period-day-of-week)
- [`pandas.Period.day_of_year`](../../reference/arrays.md#period-day-of-year)
- [`pandas.Period.dayofweek`](../../reference/arrays.md#period-dayofweek)
- [`pandas.Period.dayofyear`](../../reference/arrays.md#period-dayofyear)
- [`pandas.Period.days_in_month`](../../reference/arrays.md#period-days-in-month)
- [`pandas.Period.daysinmonth`](../../reference/arrays.md#period-daysinmonth)
- [`pandas.Period.end_time`](../../reference/arrays.md#period-end-time)
- [`pandas.Period.freq`](../../reference/arrays.md#period-freq)
- [`pandas.Period.freqstr`](../../reference/arrays.md#period-freqstr)
- [`pandas.Period.hour`](../../reference/arrays.md#period-hour)
- [`pandas.Period.is_leap_year`](../../reference/arrays.md#period-is-leap-year)
- [`pandas.Period.minute`](../../reference/arrays.md#period-minute)
- [`pandas.Period.month`](../../reference/arrays.md#period-month)
- [`pandas.Period.now`](../../reference/arrays.md#period-now)
- [`pandas.Period.ordinal`](../../reference/arrays.md#period-ordinal)
- [`pandas.Period.quarter`](../../reference/arrays.md#period-quarter)
- [`pandas.Period.qyear`](../../reference/arrays.md#period-qyear)
- [`pandas.Period.second`](../../reference/arrays.md#period-second)
- [`pandas.Period.start_time`](../../reference/arrays.md#period-start-time)
- [`pandas.Period.strftime`](../../reference/arrays.md#period-strftime)
- [`pandas.Period.to_timestamp`](../../reference/arrays.md#period-to-timestamp)
- [`pandas.Period.week`](../../reference/arrays.md#period-week)
- [`pandas.Period.weekday`](../../reference/arrays.md#period-weekday)
- [`pandas.Period.weekofyear`](../../reference/arrays.md#period-weekofyear)
- [`pandas.Period.year`](../../reference/arrays.md#period-year)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="period-add"></a>[`pandas.Period.__add__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/period.pyx#L2259) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/period/test_arithmetic.py#L56)
- [ ] <a id="period-array-priority"></a>[`pandas.Period.__array_priority__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/period.pyx#L2109) Vary operand order and array priority. Check delegation, unsupported operands, label alignment and output dtype. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/period/test_arithmetic.py#L56)
- [ ] <a id="period-eq"></a>[`pandas.Period.__eq__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/period.pyx#L2185) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/period/test_arithmetic.py#L56)
- [ ] <a id="period-format"></a>[`pandas.Period.__format__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/period.pyx#L3143) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/period/test_arithmetic.py#L56)
- [ ] <a id="period-ge"></a>[`pandas.Period.__ge__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/period.pyx#L2185) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/period/test_arithmetic.py#L56)
- [ ] <a id="period-gt"></a>[`pandas.Period.__gt__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/period.pyx#L2185) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/period/test_arithmetic.py#L56)
- [ ] <a id="period-hash"></a>[`pandas.Period.__hash__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/period.pyx#L2205) Check the Python protocol on empty, missing and boundary inputs. Verify return type and exception behavior. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/period/test_arithmetic.py#L56)
- [ ] <a id="period-le"></a>[`pandas.Period.__le__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/period.pyx#L2185) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/period/test_arithmetic.py#L56)
- [ ] <a id="period-lt"></a>[`pandas.Period.__lt__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/period.pyx#L2185) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/period/test_arithmetic.py#L56)
- [ ] <a id="period-ne"></a>[`pandas.Period.__ne__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/period.pyx#L2185) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/period/test_arithmetic.py#L56)
- [ ] <a id="period-radd"></a>[`pandas.Period.__radd__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/period.pyx#L2288) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/period/test_arithmetic.py#L56)
- [ ] <a id="period-reduce"></a>[`pandas.Period.__reduce__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/period.pyx#L3155) Round trip a trusted fixture. Compare class, metadata, dtype and missing values across supported protocols. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/period/test_arithmetic.py#L56)
- [ ] <a id="period-repr"></a>[`pandas.Period.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/period.pyx#L3129) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/period/test_arithmetic.py#L56)
- [ ] <a id="period-rsub"></a>[`pandas.Period.__rsub__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/period.pyx#L2312) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/period/test_arithmetic.py#L56)
- [ ] <a id="period-setstate"></a>[`pandas.Period.__setstate__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/period.pyx#L3151) Round trip a trusted fixture. Compare class, metadata, dtype and missing values across supported protocols. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/period/test_arithmetic.py#L56)
- [ ] <a id="period-str"></a>[`pandas.Period.__str__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/period.pyx#L3134) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/period/test_arithmetic.py#L56)
- [ ] <a id="period-sub"></a>[`pandas.Period.__sub__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/period.pyx#L2291) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/period/test_arithmetic.py#L56)
