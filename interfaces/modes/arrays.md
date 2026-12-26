# Parameter choices for pandas arrays, scalars, and data types

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

[Categorical](#section-pandas-categorical) · [Categorical.__array__](#section-pandas-categorical-array) · [Categorical.from_codes](#section-pandas-categorical-from-codes) · [Categorical.map](#section-pandas-categorical-map) · [Categorical.reorder_categories](#section-pandas-categorical-reorder-categories) · [Categorical.set_categories](#section-pandas-categorical-set-categories) · [CategoricalDtype](#section-pandas-categoricaldtype) · [DatetimeTZDtype](#section-pandas-datetimetzdtype) · [IntervalDtype](#section-pandas-intervaldtype) · [Period.asfreq](#section-pandas-period-asfreq) · [Period.to_timestamp](#section-pandas-period-to-timestamp) · [StringDtype](#section-pandas-stringdtype) · [Timedelta](#section-pandas-timedelta) · [Timedelta.as_unit](#section-pandas-timedelta-as-unit) · [Timedelta.to_numpy](#section-pandas-timedelta-to-numpy) · [Timestamp](#section-pandas-timestamp) · [Timestamp.as_unit](#section-pandas-timestamp-as-unit) · [Timestamp.ceil](#section-pandas-timestamp-ceil) · [Timestamp.floor](#section-pandas-timestamp-floor) · [Timestamp.round](#section-pandas-timestamp-round) · [Timestamp.to_numpy](#section-pandas-timestamp-to-numpy) · [Timestamp.to_pydatetime](#section-pandas-timestamp-to-pydatetime) · [Timestamp.tz_localize](#section-pandas-timestamp-tz-localize) · [api.types.infer_dtype](#section-pandas-api-types-infer-dtype) · [api.types.is_hashable](#section-pandas-api-types-is-hashable) · [api.types.is_list_like](#section-pandas-api-types-is-list-like) · [api.types.union_categoricals](#section-pandas-api-types-union-categoricals) · [array](#section-pandas-array) · [arrays.BooleanArray](#section-pandas-arrays-booleanarray) · [arrays.DatetimeArray](#section-pandas-arrays-datetimearray) · [arrays.FloatingArray](#section-pandas-arrays-floatingarray) · [arrays.IntegerArray](#section-pandas-arrays-integerarray) · [arrays.IntervalArray](#section-pandas-arrays-intervalarray) · [arrays.PeriodArray](#section-pandas-arrays-periodarray) · [arrays.SparseArray](#section-pandas-arrays-sparsearray) · [arrays.StringArray](#section-pandas-arrays-stringarray) · [arrays.TimedeltaArray](#section-pandas-arrays-timedeltaarray)

<a id="section-pandas-categorical"></a>

## [`pandas.Categorical`](../../reference/arrays.md#categorical)

- [ ] <a id="categorical-copy-false"></a>`pandas.Categorical(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="categorical-copy-true"></a>`pandas.Categorical(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="categorical-ordered-false"></a>`pandas.Categorical(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="categorical-ordered-true"></a>`pandas.Categorical(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual

<a id="section-pandas-categorical-array"></a>

## [`pandas.Categorical.__array__`](../../reference/arrays.md#categorical-array)

- [ ] <a id="categorical-array-copy-false"></a>`pandas.Categorical.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="categorical-array-copy-none"></a>`pandas.Categorical.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="categorical-array-copy-true"></a>`pandas.Categorical.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-categorical-from-codes"></a>

## [`pandas.Categorical.from_codes`](../../reference/arrays.md#categorical-from-codes)

- [ ] <a id="categorical-from-codes-dtype-category"></a>`pandas.Categorical.from_codes(dtype='category')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. docstring, manual
- [ ] <a id="categorical-from-codes-dtype-none"></a>`pandas.Categorical.from_codes(dtype=None)` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="categorical-from-codes-ordered-false"></a>`pandas.Categorical.from_codes(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="categorical-from-codes-ordered-true"></a>`pandas.Categorical.from_codes(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="categorical-from-codes-validate-false"></a>`pandas.Categorical.from_codes(validate=False)` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation, boolean default, manual
- [ ] <a id="categorical-from-codes-validate-true"></a>`pandas.Categorical.from_codes(validate=True)` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation, boolean default, manual

<a id="section-pandas-categorical-map"></a>

## [`pandas.Categorical.map`](../../reference/arrays.md#categorical-map)

- [ ] <a id="categorical-map-na-action-ignore"></a>`pandas.Categorical.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation, manual
- [ ] <a id="categorical-map-na-action-none"></a>`pandas.Categorical.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation, manual

<a id="section-pandas-categorical-reorder-categories"></a>

## [`pandas.Categorical.reorder_categories`](../../reference/arrays.md#categorical-reorder-categories)

- [ ] <a id="categorical-reorder-categories-ordered-false"></a>`pandas.Categorical.reorder_categories(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="categorical-reorder-categories-ordered-true"></a>`pandas.Categorical.reorder_categories(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual

<a id="section-pandas-categorical-set-categories"></a>

## [`pandas.Categorical.set_categories`](../../reference/arrays.md#categorical-set-categories)

- [ ] <a id="categorical-set-categories-ordered-false"></a>`pandas.Categorical.set_categories(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="categorical-set-categories-ordered-true"></a>`pandas.Categorical.set_categories(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="categorical-set-categories-rename-false"></a>`pandas.Categorical.set_categories(rename=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="categorical-set-categories-rename-true"></a>`pandas.Categorical.set_categories(rename=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-categoricaldtype"></a>

## [`pandas.CategoricalDtype`](../../reference/arrays.md#categoricaldtype)

- [ ] <a id="categoricaldtype-ordered-false"></a>`pandas.CategoricalDtype(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="categoricaldtype-ordered-true"></a>`pandas.CategoricalDtype(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-datetimetzdtype"></a>

## [`pandas.DatetimeTZDtype`](../../reference/arrays.md#datetimetzdtype)

- [ ] <a id="datetimetzdtype-unit-ms"></a>`pandas.DatetimeTZDtype(unit='ms')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="datetimetzdtype-unit-ns"></a>`pandas.DatetimeTZDtype(unit='ns')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="datetimetzdtype-unit-s"></a>`pandas.DatetimeTZDtype(unit='s')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="datetimetzdtype-unit-us"></a>`pandas.DatetimeTZDtype(unit='us')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation

<a id="section-pandas-intervaldtype"></a>

## [`pandas.IntervalDtype`](../../reference/arrays.md#intervaldtype)

- [ ] <a id="intervaldtype-closed-both"></a>`pandas.IntervalDtype(closed='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervaldtype-closed-left"></a>`pandas.IntervalDtype(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervaldtype-closed-neither"></a>`pandas.IntervalDtype(closed='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervaldtype-closed-right"></a>`pandas.IntervalDtype(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervaldtype-closed-none"></a>`pandas.IntervalDtype(closed=None)` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation

<a id="section-pandas-period-asfreq"></a>

## [`pandas.Period.asfreq`](../../reference/arrays.md#period-asfreq)

- [ ] <a id="period-asfreq-how-e"></a>`pandas.Period.asfreq(how='e')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring, manual
- [ ] <a id="period-asfreq-how-end"></a>`pandas.Period.asfreq(how='end')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring, manual
- [ ] <a id="period-asfreq-how-s"></a>`pandas.Period.asfreq(how='s')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring, manual
- [ ] <a id="period-asfreq-how-start"></a>`pandas.Period.asfreq(how='start')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring, manual

<a id="section-pandas-period-to-timestamp"></a>

## [`pandas.Period.to_timestamp`](../../reference/arrays.md#period-to-timestamp)

- [ ] <a id="period-to-timestamp-how-e"></a>`pandas.Period.to_timestamp(how='e')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring, manual
- [ ] <a id="period-to-timestamp-how-end"></a>`pandas.Period.to_timestamp(how='end')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring, manual
- [ ] <a id="period-to-timestamp-how-s"></a>`pandas.Period.to_timestamp(how='s')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring, manual
- [ ] <a id="period-to-timestamp-how-start"></a>`pandas.Period.to_timestamp(how='start')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring, manual

<a id="section-pandas-stringdtype"></a>

## [`pandas.StringDtype`](../../reference/arrays.md#stringdtype)

- [ ] <a id="stringdtype-storage-pyarrow"></a>`pandas.StringDtype(storage='pyarrow')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="stringdtype-storage-python"></a>`pandas.StringDtype(storage='python')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="stringdtype-storage-none"></a>`pandas.StringDtype(storage=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-timedelta"></a>

## [`pandas.Timedelta`](../../reference/arrays.md#timedelta)

- [ ] <a id="timedelta-unit-w"></a>`pandas.Timedelta(unit='W')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. manual list
- [ ] <a id="timedelta-unit-days"></a>`pandas.Timedelta(unit='days')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. manual list
- [ ] <a id="timedelta-unit-hours"></a>`pandas.Timedelta(unit='hours')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. manual list
- [ ] <a id="timedelta-unit-microseconds"></a>`pandas.Timedelta(unit='microseconds')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. manual list
- [ ] <a id="timedelta-unit-milliseconds"></a>`pandas.Timedelta(unit='milliseconds')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. manual list
- [ ] <a id="timedelta-unit-minutes"></a>`pandas.Timedelta(unit='minutes')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. manual list
- [ ] <a id="timedelta-unit-nanoseconds"></a>`pandas.Timedelta(unit='nanoseconds')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. manual list
- [ ] <a id="timedelta-unit-seconds"></a>`pandas.Timedelta(unit='seconds')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. manual list

<a id="section-pandas-timedelta-as-unit"></a>

## [`pandas.Timedelta.as_unit`](../../reference/arrays.md#timedelta-as-unit)

- [ ] <a id="timedelta-as-unit-round-ok-false"></a>`pandas.Timedelta.as_unit(round_ok=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default, declaration, manual
- [ ] <a id="timedelta-as-unit-round-ok-true"></a>`pandas.Timedelta.as_unit(round_ok=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default, declaration, manual
- [ ] <a id="timedelta-as-unit-unit-ms"></a>`pandas.Timedelta.as_unit(unit='ms')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. declaration, manual
- [ ] <a id="timedelta-as-unit-unit-ns"></a>`pandas.Timedelta.as_unit(unit='ns')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. declaration, manual
- [ ] <a id="timedelta-as-unit-unit-s"></a>`pandas.Timedelta.as_unit(unit='s')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. declaration, manual
- [ ] <a id="timedelta-as-unit-unit-us"></a>`pandas.Timedelta.as_unit(unit='us')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. declaration, manual

<a id="section-pandas-timedelta-to-numpy"></a>

## [`pandas.Timedelta.to_numpy`](../../reference/arrays.md#timedelta-to-numpy)

- [ ] <a id="timedelta-to-numpy-copy-false"></a>`pandas.Timedelta.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. boolean default, declaration, manual
- [ ] <a id="timedelta-to-numpy-copy-true"></a>`pandas.Timedelta.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. boolean default, declaration, manual

<a id="section-pandas-timestamp"></a>

## [`pandas.Timestamp`](../../reference/arrays.md#timestamp)

- [ ] <a id="timestamp-fold-0"></a>`pandas.Timestamp(fold=0)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="timestamp-fold-1"></a>`pandas.Timestamp(fold=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual

<a id="section-pandas-timestamp-as-unit"></a>

## [`pandas.Timestamp.as_unit`](../../reference/arrays.md#timestamp-as-unit)

- [ ] <a id="timestamp-as-unit-round-ok-false"></a>`pandas.Timestamp.as_unit(round_ok=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default, declaration, manual
- [ ] <a id="timestamp-as-unit-round-ok-true"></a>`pandas.Timestamp.as_unit(round_ok=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default, declaration, manual
- [ ] <a id="timestamp-as-unit-unit-ms"></a>`pandas.Timestamp.as_unit(unit='ms')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. declaration, manual
- [ ] <a id="timestamp-as-unit-unit-ns"></a>`pandas.Timestamp.as_unit(unit='ns')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. declaration, manual
- [ ] <a id="timestamp-as-unit-unit-s"></a>`pandas.Timestamp.as_unit(unit='s')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. declaration, manual
- [ ] <a id="timestamp-as-unit-unit-us"></a>`pandas.Timestamp.as_unit(unit='us')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. declaration, manual

<a id="section-pandas-timestamp-ceil"></a>

## [`pandas.Timestamp.ceil`](../../reference/arrays.md#timestamp-ceil)

- [ ] <a id="timestamp-ceil-ambiguous-nat"></a>`pandas.Timestamp.ceil(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list
- [ ] <a id="timestamp-ceil-ambiguous-raise"></a>`pandas.Timestamp.ceil(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list
- [ ] <a id="timestamp-ceil-ambiguous-false"></a>`pandas.Timestamp.ceil(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual
- [ ] <a id="timestamp-ceil-ambiguous-true"></a>`pandas.Timestamp.ceil(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual
- [ ] <a id="timestamp-ceil-nonexistent-nat"></a>`pandas.Timestamp.ceil(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list
- [ ] <a id="timestamp-ceil-nonexistent-raise"></a>`pandas.Timestamp.ceil(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list
- [ ] <a id="timestamp-ceil-nonexistent-shift-backward"></a>`pandas.Timestamp.ceil(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list
- [ ] <a id="timestamp-ceil-nonexistent-shift-forward"></a>`pandas.Timestamp.ceil(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list

<a id="section-pandas-timestamp-floor"></a>

## [`pandas.Timestamp.floor`](../../reference/arrays.md#timestamp-floor)

- [ ] <a id="timestamp-floor-ambiguous-nat"></a>`pandas.Timestamp.floor(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list
- [ ] <a id="timestamp-floor-ambiguous-raise"></a>`pandas.Timestamp.floor(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list
- [ ] <a id="timestamp-floor-ambiguous-false"></a>`pandas.Timestamp.floor(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual
- [ ] <a id="timestamp-floor-ambiguous-true"></a>`pandas.Timestamp.floor(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual
- [ ] <a id="timestamp-floor-nonexistent-nat"></a>`pandas.Timestamp.floor(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list
- [ ] <a id="timestamp-floor-nonexistent-raise"></a>`pandas.Timestamp.floor(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list
- [ ] <a id="timestamp-floor-nonexistent-shift-backward"></a>`pandas.Timestamp.floor(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list
- [ ] <a id="timestamp-floor-nonexistent-shift-forward"></a>`pandas.Timestamp.floor(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list

<a id="section-pandas-timestamp-round"></a>

## [`pandas.Timestamp.round`](../../reference/arrays.md#timestamp-round)

- [ ] <a id="timestamp-round-ambiguous-nat"></a>`pandas.Timestamp.round(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list
- [ ] <a id="timestamp-round-ambiguous-raise"></a>`pandas.Timestamp.round(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list
- [ ] <a id="timestamp-round-ambiguous-false"></a>`pandas.Timestamp.round(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual
- [ ] <a id="timestamp-round-ambiguous-true"></a>`pandas.Timestamp.round(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual
- [ ] <a id="timestamp-round-nonexistent-nat"></a>`pandas.Timestamp.round(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list
- [ ] <a id="timestamp-round-nonexistent-raise"></a>`pandas.Timestamp.round(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list
- [ ] <a id="timestamp-round-nonexistent-shift-backward"></a>`pandas.Timestamp.round(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list
- [ ] <a id="timestamp-round-nonexistent-shift-forward"></a>`pandas.Timestamp.round(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list

<a id="section-pandas-timestamp-to-numpy"></a>

## [`pandas.Timestamp.to_numpy`](../../reference/arrays.md#timestamp-to-numpy)

- [ ] <a id="timestamp-to-numpy-copy-false"></a>`pandas.Timestamp.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. boolean default, declaration, manual
- [ ] <a id="timestamp-to-numpy-copy-true"></a>`pandas.Timestamp.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. boolean default, declaration, manual

<a id="section-pandas-timestamp-to-pydatetime"></a>

## [`pandas.Timestamp.to_pydatetime`](../../reference/arrays.md#timestamp-to-pydatetime)

- [ ] <a id="timestamp-to-pydatetime-warn-false"></a>`pandas.Timestamp.to_pydatetime(warn=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default, declaration, manual
- [ ] <a id="timestamp-to-pydatetime-warn-true"></a>`pandas.Timestamp.to_pydatetime(warn=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default, declaration, manual

<a id="section-pandas-timestamp-tz-localize"></a>

## [`pandas.Timestamp.tz_localize`](../../reference/arrays.md#timestamp-tz-localize)

- [ ] <a id="timestamp-tz-localize-ambiguous-nat"></a>`pandas.Timestamp.tz_localize(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list
- [ ] <a id="timestamp-tz-localize-ambiguous-raise"></a>`pandas.Timestamp.tz_localize(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual list
- [ ] <a id="timestamp-tz-localize-ambiguous-false"></a>`pandas.Timestamp.tz_localize(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual
- [ ] <a id="timestamp-tz-localize-ambiguous-true"></a>`pandas.Timestamp.tz_localize(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual
- [ ] <a id="timestamp-tz-localize-nonexistent-nat"></a>`pandas.Timestamp.tz_localize(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list
- [ ] <a id="timestamp-tz-localize-nonexistent-raise"></a>`pandas.Timestamp.tz_localize(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual list
- [ ] <a id="timestamp-tz-localize-nonexistent-shift-backward"></a>`pandas.Timestamp.tz_localize(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list
- [ ] <a id="timestamp-tz-localize-nonexistent-shift-forward"></a>`pandas.Timestamp.tz_localize(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. declaration, manual, manual list

<a id="section-pandas-api-types-infer-dtype"></a>

## [`pandas.api.types.infer_dtype`](../../reference/arrays.md#api-types-infer-dtype)

- [ ] <a id="api-types-infer-dtype-skipna-false"></a>`pandas.api.types.infer_dtype(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual
- [ ] <a id="api-types-infer-dtype-skipna-true"></a>`pandas.api.types.infer_dtype(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual

<a id="section-pandas-api-types-is-hashable"></a>

## [`pandas.api.types.is_hashable`](../../reference/arrays.md#api-types-is-hashable)

- [ ] <a id="api-types-is-hashable-allow-slice-false"></a>`pandas.api.types.is_hashable(allow_slice=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-types-is-hashable-allow-slice-true"></a>`pandas.api.types.is_hashable(allow_slice=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-api-types-is-list-like"></a>

## [`pandas.api.types.is_list_like`](../../reference/arrays.md#api-types-is-list-like)

- [ ] <a id="api-types-is-list-like-allow-sets-false"></a>`pandas.api.types.is_list_like(allow_sets=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-types-is-list-like-allow-sets-true"></a>`pandas.api.types.is_list_like(allow_sets=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-api-types-union-categoricals"></a>

## [`pandas.api.types.union_categoricals`](../../reference/arrays.md#api-types-union-categoricals)

- [ ] <a id="api-types-union-categoricals-ignore-order-false"></a>`pandas.api.types.union_categoricals(ignore_order=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-types-union-categoricals-ignore-order-true"></a>`pandas.api.types.union_categoricals(ignore_order=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-types-union-categoricals-sort-categories-false"></a>`pandas.api.types.union_categoricals(sort_categories=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-types-union-categoricals-sort-categories-true"></a>`pandas.api.types.union_categoricals(sort_categories=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-array"></a>

## [`pandas.array`](../../reference/arrays.md#array)

- [ ] <a id="array-copy-false"></a>`pandas.array(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="array-copy-true"></a>`pandas.array(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-arrays-booleanarray"></a>

## [`pandas.arrays.BooleanArray`](../../reference/arrays.md#arrays-booleanarray)

- [ ] <a id="arrays-booleanarray-copy-false"></a>`pandas.arrays.BooleanArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="arrays-booleanarray-copy-true"></a>`pandas.arrays.BooleanArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-arrays-datetimearray"></a>

## [`pandas.arrays.DatetimeArray`](../../reference/arrays.md#arrays-datetimearray)

- [ ] <a id="arrays-datetimearray-copy-false"></a>`pandas.arrays.DatetimeArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="arrays-datetimearray-copy-true"></a>`pandas.arrays.DatetimeArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-arrays-floatingarray"></a>

## [`pandas.arrays.FloatingArray`](../../reference/arrays.md#arrays-floatingarray)

- [ ] <a id="arrays-floatingarray-copy-false"></a>`pandas.arrays.FloatingArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="arrays-floatingarray-copy-true"></a>`pandas.arrays.FloatingArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-arrays-integerarray"></a>

## [`pandas.arrays.IntegerArray`](../../reference/arrays.md#arrays-integerarray)

- [ ] <a id="arrays-integerarray-copy-false"></a>`pandas.arrays.IntegerArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="arrays-integerarray-copy-true"></a>`pandas.arrays.IntegerArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-arrays-intervalarray"></a>

## [`pandas.arrays.IntervalArray`](../../reference/arrays.md#arrays-intervalarray)

- [ ] <a id="arrays-intervalarray-closed-both"></a>`pandas.arrays.IntervalArray(closed='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="arrays-intervalarray-closed-left"></a>`pandas.arrays.IntervalArray(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="arrays-intervalarray-closed-neither"></a>`pandas.arrays.IntervalArray(closed='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="arrays-intervalarray-closed-right"></a>`pandas.arrays.IntervalArray(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="arrays-intervalarray-closed-none"></a>`pandas.arrays.IntervalArray(closed=None)` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="arrays-intervalarray-copy-false"></a>`pandas.arrays.IntervalArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="arrays-intervalarray-copy-true"></a>`pandas.arrays.IntervalArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="arrays-intervalarray-verify-integrity-false"></a>`pandas.arrays.IntervalArray(verify_integrity=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="arrays-intervalarray-verify-integrity-true"></a>`pandas.arrays.IntervalArray(verify_integrity=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-arrays-periodarray"></a>

## [`pandas.arrays.PeriodArray`](../../reference/arrays.md#arrays-periodarray)

- [ ] <a id="arrays-periodarray-copy-false"></a>`pandas.arrays.PeriodArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="arrays-periodarray-copy-true"></a>`pandas.arrays.PeriodArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-arrays-sparsearray"></a>

## [`pandas.arrays.SparseArray`](../../reference/arrays.md#arrays-sparsearray)

- [ ] <a id="arrays-sparsearray-copy-false"></a>`pandas.arrays.SparseArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="arrays-sparsearray-copy-true"></a>`pandas.arrays.SparseArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="arrays-sparsearray-kind-block"></a>`pandas.arrays.SparseArray(kind='block')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. manual list
- [ ] <a id="arrays-sparsearray-kind-integer"></a>`pandas.arrays.SparseArray(kind='integer')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. manual list

<a id="section-pandas-arrays-stringarray"></a>

## [`pandas.arrays.StringArray`](../../reference/arrays.md#arrays-stringarray)

- [ ] <a id="arrays-stringarray-copy-false"></a>`pandas.arrays.StringArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="arrays-stringarray-copy-true"></a>`pandas.arrays.StringArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-arrays-timedeltaarray"></a>

## [`pandas.arrays.TimedeltaArray`](../../reference/arrays.md#arrays-timedeltaarray)

- [ ] <a id="arrays-timedeltaarray-copy-false"></a>`pandas.arrays.TimedeltaArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="arrays-timedeltaarray-copy-true"></a>`pandas.arrays.TimedeltaArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
