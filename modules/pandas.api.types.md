# `pandas.api.types`

[All topics](../README.md) · [Module map](README.md) · [Objects](../objects/README.md) · [Audit guide](../guide.md)

Follow a linked name for its review. Import visibility alone does not establish a public guarantee.

[Access](#section-access) · [Classes](#section-classes) · [Functions](#section-functions)

<a id="section-access"></a>

## Access

- [ ] <a id="api-types"></a>[`pandas.api.types`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/index.html) Check fresh import, exported names, lazy attributes and optional dependency behavior. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/api/types/__init__.py#L1)

<a id="section-classes"></a>

## Classes

- [ ] <a id="api-types-categoricaldtype"></a>[`pandas.api.types.CategoricalDtype`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/dtypes/dtypes.py#L166) Reconstruct values from categories and codes. Check missing codes, duplicate categories, order and invalid codes. [Members](../objects/api.types/CategoricalDtype.md) · [Alias target](../reference/arrays.md#categoricaldtype) · [Choices](../interfaces/modes/members.api.types.md#api-types-categoricaldtype-ordered-false) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/test_categorical.py#L111)
- [ ] <a id="api-types-datetimetzdtype"></a>[`pandas.api.types.DatetimeTZDtype`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/dtypes/dtypes.py#L724) Check unit, timezone, missing values and bounds. Round trip through UTC and compare instants and wall times separately. [Members](../objects/api.types/DatetimeTZDtype.md) · [Alias target](../reference/arrays.md#datetimetzdtype) · [Choices](../interfaces/modes/members.api.types.md#api-types-datetimetzdtype-unit-ms) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/methods/test_astype.py#L465)
- [ ] <a id="api-types-intervaldtype"></a>[`pandas.api.types.IntervalDtype`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/dtypes/dtypes.py#L1244) Check paired endpoints, ordering, closure, empty intervals and invalid reversed endpoints. [Members](../objects/api.types/IntervalDtype.md) · [Alias target](../reference/arrays.md#intervaldtype) · [Choices](../interfaces/modes/members.api.types.md#api-types-intervaldtype-closed-both) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/dtypes/cast/test_find_common_type.py#L156)
- [ ] <a id="api-types-perioddtype"></a>[`pandas.api.types.PeriodDtype`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/dtypes/dtypes.py#L1002) Rebuild periods from ordinals and frequency. Check pre-epoch dates, anchored quarters and conversion between resolutions. [Members](../objects/api.types/PeriodDtype.md) · [Alias target](../reference/arrays.md#perioddtype) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/dtypes/test_dtypes.py#L568)

<a id="section-functions"></a>

## Functions

- [`pandas.api.types.infer_dtype`](../reference/arrays.md#api-types-infer-dtype)
- [`pandas.api.types.is_any_real_numeric_dtype`](../reference/arrays.md#api-types-is-any-real-numeric-dtype)
- [ ] <a id="api-types-is-array-like"></a>[`pandas.api.types.is_array_like`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/dtypes/inference.py#L227) Check the predicate on scalars, arrays, dtype objects and nullable variants. Include empty input and a near miss. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/dtypes/test_inference.py#L265)
- [`pandas.api.types.is_bool`](../reference/arrays.md#api-types-is-bool)
- [`pandas.api.types.is_bool_dtype`](../reference/arrays.md#api-types-is-bool-dtype)
- [`pandas.api.types.is_categorical_dtype`](../reference/arrays.md#api-types-is-categorical-dtype)
- [`pandas.api.types.is_complex`](../reference/arrays.md#api-types-is-complex)
- [`pandas.api.types.is_complex_dtype`](../reference/arrays.md#api-types-is-complex-dtype)
- [`pandas.api.types.is_datetime64_any_dtype`](../reference/arrays.md#api-types-is-datetime64-any-dtype)
- [`pandas.api.types.is_datetime64_dtype`](../reference/arrays.md#api-types-is-datetime64-dtype)
- [`pandas.api.types.is_datetime64_ns_dtype`](../reference/arrays.md#api-types-is-datetime64-ns-dtype)
- [`pandas.api.types.is_datetime64tz_dtype`](../reference/arrays.md#api-types-is-datetime64tz-dtype)
- [`pandas.api.types.is_dict_like`](../reference/arrays.md#api-types-is-dict-like)
- [`pandas.api.types.is_dtype_equal`](../reference/arrays.md#api-types-is-dtype-equal)
- [`pandas.api.types.is_extension_array_dtype`](../reference/arrays.md#api-types-is-extension-array-dtype)
- [`pandas.api.types.is_file_like`](../reference/arrays.md#api-types-is-file-like)
- [`pandas.api.types.is_float`](../reference/arrays.md#api-types-is-float)
- [`pandas.api.types.is_float_dtype`](../reference/arrays.md#api-types-is-float-dtype)
- [`pandas.api.types.is_hashable`](../reference/arrays.md#api-types-is-hashable)
- [`pandas.api.types.is_int64_dtype`](../reference/arrays.md#api-types-is-int64-dtype)
- [`pandas.api.types.is_integer`](../reference/arrays.md#api-types-is-integer)
- [`pandas.api.types.is_integer_dtype`](../reference/arrays.md#api-types-is-integer-dtype)
- [`pandas.api.types.is_interval_dtype`](../reference/arrays.md#api-types-is-interval-dtype)
- [`pandas.api.types.is_iterator`](../reference/arrays.md#api-types-is-iterator)
- [`pandas.api.types.is_list_like`](../reference/arrays.md#api-types-is-list-like)
- [`pandas.api.types.is_named_tuple`](../reference/arrays.md#api-types-is-named-tuple)
- [`pandas.api.types.is_number`](../reference/arrays.md#api-types-is-number)
- [`pandas.api.types.is_numeric_dtype`](../reference/arrays.md#api-types-is-numeric-dtype)
- [`pandas.api.types.is_object_dtype`](../reference/arrays.md#api-types-is-object-dtype)
- [`pandas.api.types.is_period_dtype`](../reference/arrays.md#api-types-is-period-dtype)
- [`pandas.api.types.is_re`](../reference/arrays.md#api-types-is-re)
- [`pandas.api.types.is_re_compilable`](../reference/arrays.md#api-types-is-re-compilable)
- [`pandas.api.types.is_scalar`](../reference/arrays.md#api-types-is-scalar)
- [`pandas.api.types.is_signed_integer_dtype`](../reference/arrays.md#api-types-is-signed-integer-dtype)
- [`pandas.api.types.is_sparse`](../reference/arrays.md#api-types-is-sparse)
- [`pandas.api.types.is_string_dtype`](../reference/arrays.md#api-types-is-string-dtype)
- [`pandas.api.types.is_timedelta64_dtype`](../reference/arrays.md#api-types-is-timedelta64-dtype)
- [`pandas.api.types.is_timedelta64_ns_dtype`](../reference/arrays.md#api-types-is-timedelta64-ns-dtype)
- [`pandas.api.types.is_unsigned_integer_dtype`](../reference/arrays.md#api-types-is-unsigned-integer-dtype)
- [`pandas.api.types.pandas_dtype`](../reference/arrays.md#api-types-pandas-dtype)
- [`pandas.api.types.union_categoricals`](../reference/arrays.md#api-types-union-categoricals)
