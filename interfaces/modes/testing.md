# Parameter choices for Testing

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

[errors.UndefinedVariableError](#section-pandas-errors-undefinedvariableerror) · [show_versions](#section-pandas-show-versions) · [test](#section-pandas-test) · [testing.assert_extension_array_equal](#section-pandas-testing-assert-extension-array-equal) · [testing.assert_frame_equal](#section-pandas-testing-assert-frame-equal) · [testing.assert_index_equal](#section-pandas-testing-assert-index-equal) · [testing.assert_series_equal](#section-pandas-testing-assert-series-equal)

<a id="section-pandas-errors-undefinedvariableerror"></a>

## [`pandas.errors.UndefinedVariableError`](../../reference/testing.md#errors-undefinedvariableerror)

- [ ] <a id="errors-undefinedvariableerror-is-local-false"></a>`pandas.errors.UndefinedVariableError(is_local=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="errors-undefinedvariableerror-is-local-none"></a>`pandas.errors.UndefinedVariableError(is_local=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="errors-undefinedvariableerror-is-local-true"></a>`pandas.errors.UndefinedVariableError(is_local=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual

<a id="section-pandas-show-versions"></a>

## [`pandas.show_versions`](../../reference/testing.md#show-versions)

- [ ] <a id="show-versions-as-json-false"></a>`pandas.show_versions(as_json=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="show-versions-as-json-true"></a>`pandas.show_versions(as_json=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-test"></a>

## [`pandas.test`](../../reference/testing.md#test)

- [ ] <a id="test-run-doctests-false"></a>`pandas.test(run_doctests=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="test-run-doctests-true"></a>`pandas.test(run_doctests=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-testing-assert-extension-array-equal"></a>

## [`pandas.testing.assert_extension_array_equal`](../../reference/testing.md#testing-assert-extension-array-equal)

- [ ] <a id="testing-assert-extension-array-equal-check-dtype-equiv"></a>`pandas.testing.assert_extension_array_equal(check_dtype='equiv')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="testing-assert-extension-array-equal-check-dtype-false"></a>`pandas.testing.assert_extension_array_equal(check_dtype=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-extension-array-equal-check-dtype-true"></a>`pandas.testing.assert_extension_array_equal(check_dtype=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-extension-array-equal-check-exact-false"></a>`pandas.testing.assert_extension_array_equal(check_exact=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-extension-array-equal-check-exact-true"></a>`pandas.testing.assert_extension_array_equal(check_exact=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual

<a id="section-pandas-testing-assert-frame-equal"></a>

## [`pandas.testing.assert_frame_equal`](../../reference/testing.md#testing-assert-frame-equal)

- [ ] <a id="testing-assert-frame-equal-by-blocks-false"></a>`pandas.testing.assert_frame_equal(by_blocks=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-frame-equal-by-blocks-true"></a>`pandas.testing.assert_frame_equal(by_blocks=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-frame-equal-check-categorical-false"></a>`pandas.testing.assert_frame_equal(check_categorical=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-frame-equal-check-categorical-true"></a>`pandas.testing.assert_frame_equal(check_categorical=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-frame-equal-check-column-type-equiv"></a>`pandas.testing.assert_frame_equal(check_column_type='equiv')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-frame-equal-check-column-type-false"></a>`pandas.testing.assert_frame_equal(check_column_type=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-frame-equal-check-column-type-true"></a>`pandas.testing.assert_frame_equal(check_column_type=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-frame-equal-check-datetimelike-compat-false"></a>`pandas.testing.assert_frame_equal(check_datetimelike_compat=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-frame-equal-check-datetimelike-compat-true"></a>`pandas.testing.assert_frame_equal(check_datetimelike_compat=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-frame-equal-check-dtype-equiv"></a>`pandas.testing.assert_frame_equal(check_dtype='equiv')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="testing-assert-frame-equal-check-dtype-false"></a>`pandas.testing.assert_frame_equal(check_dtype=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-frame-equal-check-dtype-true"></a>`pandas.testing.assert_frame_equal(check_dtype=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-frame-equal-check-exact-false"></a>`pandas.testing.assert_frame_equal(check_exact=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-frame-equal-check-exact-true"></a>`pandas.testing.assert_frame_equal(check_exact=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-frame-equal-check-flags-false"></a>`pandas.testing.assert_frame_equal(check_flags=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-frame-equal-check-flags-true"></a>`pandas.testing.assert_frame_equal(check_flags=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-frame-equal-check-frame-type-false"></a>`pandas.testing.assert_frame_equal(check_frame_type=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-frame-equal-check-frame-type-true"></a>`pandas.testing.assert_frame_equal(check_frame_type=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-frame-equal-check-freq-false"></a>`pandas.testing.assert_frame_equal(check_freq=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-frame-equal-check-freq-true"></a>`pandas.testing.assert_frame_equal(check_freq=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-frame-equal-check-index-type-equiv"></a>`pandas.testing.assert_frame_equal(check_index_type='equiv')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-frame-equal-check-index-type-false"></a>`pandas.testing.assert_frame_equal(check_index_type=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-frame-equal-check-index-type-true"></a>`pandas.testing.assert_frame_equal(check_index_type=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-frame-equal-check-like-false"></a>`pandas.testing.assert_frame_equal(check_like=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-frame-equal-check-like-true"></a>`pandas.testing.assert_frame_equal(check_like=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-frame-equal-check-names-false"></a>`pandas.testing.assert_frame_equal(check_names=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-frame-equal-check-names-true"></a>`pandas.testing.assert_frame_equal(check_names=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-testing-assert-index-equal"></a>

## [`pandas.testing.assert_index_equal`](../../reference/testing.md#testing-assert-index-equal)

- [ ] <a id="testing-assert-index-equal-check-categorical-false"></a>`pandas.testing.assert_index_equal(check_categorical=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-index-equal-check-categorical-true"></a>`pandas.testing.assert_index_equal(check_categorical=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-index-equal-check-exact-false"></a>`pandas.testing.assert_index_equal(check_exact=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-index-equal-check-exact-true"></a>`pandas.testing.assert_index_equal(check_exact=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-index-equal-check-freq-false"></a>`pandas.testing.assert_index_equal(check_freq=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-index-equal-check-freq-true"></a>`pandas.testing.assert_index_equal(check_freq=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-index-equal-check-names-false"></a>`pandas.testing.assert_index_equal(check_names=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-index-equal-check-names-true"></a>`pandas.testing.assert_index_equal(check_names=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-index-equal-check-order-false"></a>`pandas.testing.assert_index_equal(check_order=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-index-equal-check-order-true"></a>`pandas.testing.assert_index_equal(check_order=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-index-equal-exact-equiv"></a>`pandas.testing.assert_index_equal(exact='equiv')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="testing-assert-index-equal-exact-false"></a>`pandas.testing.assert_index_equal(exact=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-index-equal-exact-true"></a>`pandas.testing.assert_index_equal(exact=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual

<a id="section-pandas-testing-assert-series-equal"></a>

## [`pandas.testing.assert_series_equal`](../../reference/testing.md#testing-assert-series-equal)

- [ ] <a id="testing-assert-series-equal-check-categorical-false"></a>`pandas.testing.assert_series_equal(check_categorical=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-series-equal-check-categorical-true"></a>`pandas.testing.assert_series_equal(check_categorical=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-series-equal-check-category-order-false"></a>`pandas.testing.assert_series_equal(check_category_order=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-series-equal-check-category-order-true"></a>`pandas.testing.assert_series_equal(check_category_order=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-series-equal-check-datetimelike-compat-false"></a>`pandas.testing.assert_series_equal(check_datetimelike_compat=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-series-equal-check-datetimelike-compat-true"></a>`pandas.testing.assert_series_equal(check_datetimelike_compat=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-series-equal-check-dtype-equiv"></a>`pandas.testing.assert_series_equal(check_dtype='equiv')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="testing-assert-series-equal-check-dtype-false"></a>`pandas.testing.assert_series_equal(check_dtype=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-series-equal-check-dtype-true"></a>`pandas.testing.assert_series_equal(check_dtype=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-series-equal-check-exact-false"></a>`pandas.testing.assert_series_equal(check_exact=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-series-equal-check-exact-true"></a>`pandas.testing.assert_series_equal(check_exact=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-series-equal-check-flags-false"></a>`pandas.testing.assert_series_equal(check_flags=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-series-equal-check-flags-true"></a>`pandas.testing.assert_series_equal(check_flags=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-series-equal-check-freq-false"></a>`pandas.testing.assert_series_equal(check_freq=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-series-equal-check-freq-true"></a>`pandas.testing.assert_series_equal(check_freq=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-series-equal-check-index-false"></a>`pandas.testing.assert_series_equal(check_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-series-equal-check-index-true"></a>`pandas.testing.assert_series_equal(check_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-series-equal-check-index-type-equiv"></a>`pandas.testing.assert_series_equal(check_index_type='equiv')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-series-equal-check-index-type-false"></a>`pandas.testing.assert_series_equal(check_index_type=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-series-equal-check-index-type-true"></a>`pandas.testing.assert_series_equal(check_index_type=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="testing-assert-series-equal-check-like-false"></a>`pandas.testing.assert_series_equal(check_like=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-series-equal-check-like-true"></a>`pandas.testing.assert_series_equal(check_like=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-series-equal-check-names-false"></a>`pandas.testing.assert_series_equal(check_names=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-series-equal-check-names-true"></a>`pandas.testing.assert_series_equal(check_names=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-series-equal-check-series-type-false"></a>`pandas.testing.assert_series_equal(check_series_type=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="testing-assert-series-equal-check-series-type-true"></a>`pandas.testing.assert_series_equal(check_series_type=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
