# `pandas._libs.src.vendored.numpy.datetime`

[All topics](../README.md) · [Source index](README.md) · [Locations](../interfaces/locations.csv) · [Audit guide](../guide.md)

Check inputs, return values, state, errors and callers. Follow a linked spelling to review its public behavior.

[pandas/_libs/src/vendored/numpy/datetime/np_datetime.c](#section-pandas-libs-src-vendored-numpy-datetime-np-datetime-c) · [pandas/_libs/src/vendored/numpy/datetime/np_datetime_strings.c](#section-pandas-libs-src-vendored-numpy-datetime-np-datetime-strings-c)

<a id="section-pandas-libs-src-vendored-numpy-datetime-np-datetime-c"></a>

## `pandas/_libs/src/vendored/numpy/datetime/np_datetime.c`

<a id="file-pandas-libs-src-vendored-numpy-datetime-np-datetime-c"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c)

- [ ] <a id="np-datetime-c-xstr-l34"></a>[`XSTR`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L34) (macro)
- [ ] <a id="np-datetime-c-str-l35"></a>[`STR`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L35) (macro)
- [ ] <a id="np-datetime-c-pd-check-overflow-l37"></a>[`PD_CHECK_OVERFLOW`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L37) (macro)
- [ ] <a id="np-datetime-c-is-leapyear-l55"></a>[`is_leapyear`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L55) (c)
- [ ] <a id="np-datetime-c-add-minutes-to-datetimestruct-l64"></a>[`add_minutes_to_datetimestruct`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L64) (c)
- [ ] <a id="np-datetime-c-get-datetimestruct-days-l121"></a>[`get_datetimestruct_days`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L121) (c)
- [ ] <a id="np-datetime-c-days-to-yearsdays-l142"></a>[`days_to_yearsdays`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L142) (c)
- [ ] <a id="np-datetime-c-set-datetimestruct-days-l208"></a>[`set_datetimestruct_days`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L208) (c)
- [ ] <a id="np-datetime-c-cmp-npy-datetimestruct-l264"></a>[`cmp_npy_datetimestruct`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L264) (c)
- [ ] <a id="np-datetime-c-extract-utc-offset-l332"></a>[`extract_utc_offset`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L332) (c)
- [ ] <a id="np-datetime-c-scaleyeartoepoch-l345"></a>[`scaleYearToEpoch`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L345) (c)
- [ ] <a id="np-datetime-c-scaleyearstomonths-l349"></a>[`scaleYearsToMonths`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L349) (c)
- [ ] <a id="np-datetime-c-scaledaystoweeks-l353"></a>[`scaleDaysToWeeks`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L353) (c)
- [ ] <a id="np-datetime-c-scaledaystohours-l369"></a>[`scaleDaysToHours`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L369) (c)
- [ ] <a id="np-datetime-c-scalehourstominutes-l373"></a>[`scaleHoursToMinutes`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L373) (c)
- [ ] <a id="np-datetime-c-scaleminutestoseconds-l377"></a>[`scaleMinutesToSeconds`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L377) (c)
- [ ] <a id="np-datetime-c-scalemicrosecondstopicoseconds-l381"></a>[`scaleMicrosecondsToPicoseconds`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L381) (c)
- [ ] <a id="np-datetime-c-scalepicosecondstofemtoseconds-l386"></a>[`scalePicosecondsToFemtoseconds`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L386) (c)
- [ ] <a id="np-datetime-c-scalepicosecondstoattoseconds-l391"></a>[`scalePicosecondsToAttoseconds`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L391) (c)
- [ ] <a id="np-datetime-c-scale-time-with-underflow-check-l404"></a>[`scale_time_with_underflow_check`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L404) (c)
- [ ] <a id="np-datetime-c-npy-datetimestruct-to-datetime-l425"></a>[`npy_datetimestruct_to_datetime`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L425) (c)
- [ ] <a id="np-datetime-c-extract-unit-l557"></a>[`extract_unit`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L557) (c)
- [ ] <a id="np-datetime-c-pandas-datetime-to-datetimestruct-l573"></a>[`pandas_datetime_to_datetimestruct`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L573) (c)
- [ ] <a id="np-datetime-c-pandas-timedelta-to-timedeltastruct-l723"></a>[`pandas_timedelta_to_timedeltastruct`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L723) (c)
- [ ] <a id="np-datetime-c-get-datetime-metadata-from-dtype-l849"></a>[`get_datetime_metadata_from_dtype`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L849) (c)
- [ ] <a id="np-datetime-c-pydatatype-c-metadata-l852"></a>[`PyDataType_C_METADATA`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime.c#L852) (macro)

<a id="section-pandas-libs-src-vendored-numpy-datetime-np-datetime-strings-c"></a>

## `pandas/_libs/src/vendored/numpy/datetime/np_datetime_strings.c`

<a id="file-pandas-libs-src-vendored-numpy-datetime-np-datetime-strings-c"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime_strings.c)

- [ ] <a id="np-datetime-strings-c-compare-format-l81"></a>[`compare_format`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime_strings.c#L81) (c)
- [ ] <a id="np-datetime-strings-c-parse-iso-8601-datetime-l110"></a>[`parse_iso_8601_datetime`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime_strings.c#L110) (c)
- [ ] <a id="np-datetime-strings-c-get-datetime-iso-8601-strlen-l777"></a>[`get_datetime_iso_8601_strlen`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime_strings.c#L777) (c)
- [ ] <a id="np-datetime-strings-c-make-iso-8601-datetime-l852"></a>[`make_iso_8601_datetime`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime_strings.c#L852) (c)
- [ ] <a id="np-datetime-strings-c-make-iso-8601-timedelta-l1155"></a>[`make_iso_8601_timedelta`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/vendored/numpy/datetime/np_datetime_strings.c#L1155) (c)
