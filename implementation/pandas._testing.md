# `pandas._testing`

[All topics](../README.md) · [Source index](README.md) · [Locations](../interfaces/locations.csv) · [Audit guide](../guide.md)

Check inputs, return values, state, errors and callers. Follow a linked spelling to review its public behavior.

[pandas/_testing/__init__.py](#section-pandas-testing-init-py) · [pandas/_testing/_io.py](#section-pandas-testing-io-py) · [pandas/_testing/_warnings.py](#section-pandas-testing-warnings-py) · [pandas/_testing/asserters.py](#section-pandas-testing-asserters-py) · [pandas/_testing/compat.py](#section-pandas-testing-compat-py) · [pandas/_testing/contexts.py](#section-pandas-testing-contexts-py)

<a id="section-pandas-testing-init-py"></a>

## `pandas/_testing/__init__.py`

<a id="file-pandas-testing-init-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py)

- [ ] <a id="init-py-box-expected-l310"></a>[`box_expected`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L310) (function)
- [ ] <a id="init-py-to-array-l351"></a>[`to_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L351) (function)
- [ ] <a id="init-py-subclassedseries-l364"></a>[`SubclassedSeries`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L364) (class)
- [ ] <a id="init-py-subclassedseries-constructor-l368"></a>[`SubclassedSeries._constructor`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L368) (method)
- [ ] <a id="init-py-subclassedseries-constructor-lambda-16-l374"></a>[`SubclassedSeries._constructor.<lambda:16>`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L374) (lambda)
- [ ] <a id="init-py-subclassedseries-constructor-expanddim-l377"></a>[`SubclassedSeries._constructor_expanddim`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L377) (method)
- [ ] <a id="init-py-subclassedseries-constructor-expanddim-lambda-16-l378"></a>[`SubclassedSeries._constructor_expanddim.<lambda:16>`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L378) (lambda)
- [ ] <a id="init-py-subclasseddataframe-l381"></a>[`SubclassedDataFrame`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L381) (class)
- [ ] <a id="init-py-subclasseddataframe-constructor-l385"></a>[`SubclassedDataFrame._constructor`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L385) (method)
- [ ] <a id="init-py-subclasseddataframe-constructor-lambda-16-l386"></a>[`SubclassedDataFrame._constructor.<lambda:16>`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L386) (lambda)
- [ ] <a id="init-py-subclasseddataframe-constructor-sliced-l390"></a>[`SubclassedDataFrame._constructor_sliced`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L390) (method)
- [ ] <a id="init-py-subclasseddataframe-constructor-sliced-lambda-16-l391"></a>[`SubclassedDataFrame._constructor_sliced.<lambda:16>`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L391) (lambda)
- [ ] <a id="init-py-convert-rows-list-to-csv-str-l394"></a>[`convert_rows_list_to_csv_str`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L394) (function)
- [ ] <a id="init-py-external-error-raised-l414"></a>[`external_error_raised`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L414) (function)
- [ ] <a id="init-py-get-op-from-name-l435"></a>[`get_op_from_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L435) (function)
- [ ] <a id="init-py-get-op-from-name-op-l455"></a>[`get_op_from_name.op`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L455) (lambda)
- [ ] <a id="init-py-getitem-l464"></a>[`getitem`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L464) (function)
- [ ] <a id="init-py-setitem-l468"></a>[`setitem`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L468) (function)
- [ ] <a id="init-py-loc-l472"></a>[`loc`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L472) (function)
- [ ] <a id="init-py-iloc-l476"></a>[`iloc`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L476) (function)
- [ ] <a id="init-py-at-l480"></a>[`at`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L480) (function)
- [ ] <a id="init-py-iat-l484"></a>[`iat`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L484) (function)
- [ ] <a id="init-py-get-finest-unit-l493"></a>[`get_finest_unit`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L493) (function)
- [ ] <a id="init-py-pa-buffer-addresses-l502"></a>[`_pa_buffer_addresses`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L502) (function)
- [ ] <a id="init-py-shares-memory-l517"></a>[`shares_memory`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L517) (function)
- [ ] <a id="init-py-run-multithreaded-l570"></a>[`run_multithreaded`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/__init__.py#L570) (function)

<a id="section-pandas-testing-io-py"></a>

## `pandas/_testing/_io.py`

<a id="file-pandas-testing-io-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/_io.py)

- [ ] <a id="io-py-round-trip-pickle-l29"></a>[`round_trip_pickle`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/_io.py#L29) (function)
- [ ] <a id="io-py-round-trip-pathlib-l49"></a>[`round_trip_pathlib`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/_io.py#L49) (function)
- [ ] <a id="io-py-write-to-compressed-l74"></a>[`write_to_compressed`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/_io.py#L74) (function)

<a id="section-pandas-testing-warnings-py"></a>

## `pandas/_testing/_warnings.py`

<a id="file-pandas-testing-warnings-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/_warnings.py)

- [ ] <a id="warnings-py-assert-produces-warning-l29"></a>[`assert_produces_warning`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/_warnings.py#L29) (function)
- [ ] <a id="warnings-py-maybe-produces-warning-l158"></a>[`maybe_produces_warning`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/_warnings.py#L158) (function)
- [ ] <a id="warnings-py-assert-caught-expected-warnings-l174"></a>[`_assert_caught_expected_warnings`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/_warnings.py#L174) (function)
- [ ] <a id="warnings-py-assert-caught-no-extra-warnings-l215"></a>[`_assert_caught_no_extra_warnings`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/_warnings.py#L215) (function)
- [ ] <a id="warnings-py-is-unexpected-warning-l254"></a>[`_is_unexpected_warning`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/_warnings.py#L254) (function)
- [ ] <a id="warnings-py-assert-raised-with-correct-stacklevel-l265"></a>[`_assert_raised_with_correct_stacklevel`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/_warnings.py#L265) (function)

<a id="section-pandas-testing-asserters-py"></a>

## `pandas/_testing/asserters.py`

<a id="file-pandas-testing-asserters-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py)

- [ ] <a id="asserters-py-assert-almost-equal-l81"></a>[`assert_almost_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L81) (function)
- [ ] <a id="asserters-py-check-isinstance-l165"></a>[`_check_isinstance`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L165) (function)
- [ ] <a id="asserters-py-assert-dict-equal-l193"></a>[`assert_dict_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L193) (function)
- [ ] <a id="asserters-py-resolve-check-freq-l200"></a>[`_resolve_check_freq`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L200) (function)
- [ ] <a id="asserters-py-assert-index-equal-l219"></a>[`assert_index_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L219) (function) · [`pandas.testing.assert_index_equal`](../reference/testing.md#testing-assert-index-equal)
- [ ] <a id="asserters-py-assert-index-equal-check-rangeindex-index-int-l305"></a>[`assert_index_equal._check_rangeindex_index_int`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L305) (nested)
- [ ] <a id="asserters-py-assert-index-equal-check-types-l329"></a>[`assert_index_equal._check_types`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L329) (nested)
- [ ] <a id="asserters-py-assert-class-equal-l502"></a>[`assert_class_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L502) (function)
- [ ] <a id="asserters-py-assert-class-equal-repr-class-l510"></a>[`assert_class_equal.repr_class`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L510) (nested)
- [ ] <a id="asserters-py-assert-class-equal-is-class-equiv-l517"></a>[`assert_class_equal.is_class_equiv`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L517) (nested)
- [ ] <a id="asserters-py-assert-attr-equal-l536"></a>[`assert_attr_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L536) (function)
- [ ] <a id="asserters-py-assert-is-sorted-l593"></a>[`assert_is_sorted`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L593) (function)
- [ ] <a id="asserters-py-assert-categorical-equal-l604"></a>[`assert_categorical_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L604) (function)
- [ ] <a id="asserters-py-assert-interval-array-equal-l690"></a>[`assert_interval_array_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L690) (function)
- [ ] <a id="asserters-py-assert-period-array-equal-l714"></a>[`assert_period_array_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L714) (function)
- [ ] <a id="asserters-py-assert-datetime-array-equal-l723"></a>[`assert_datetime_array_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L723) (function)
- [ ] <a id="asserters-py-assert-timedelta-array-equal-l733"></a>[`assert_timedelta_array_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L733) (function)
- [ ] <a id="asserters-py-raise-assert-detail-l741"></a>[`raise_assert_detail`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L741) (function)
- [ ] <a id="asserters-py-assert-numpy-array-equal-l787"></a>[`assert_numpy_array_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L787) (function)
- [ ] <a id="asserters-py-assert-numpy-array-equal-get-base-l831"></a>[`assert_numpy_array_equal._get_base`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L831) (nested)
- [ ] <a id="asserters-py-assert-numpy-array-equal-raise-l844"></a>[`assert_numpy_array_equal._raise`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L844) (nested)
- [ ] <a id="asserters-py-assert-extension-array-equal-l874"></a>[`assert_extension_array_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L874) (function) · [`pandas.testing.assert_extension_array_equal`](../reference/testing.md#testing-assert-extension-array-equal)
- [ ] <a id="asserters-py-assert-series-equal-l1035"></a>[`assert_series_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L1035) (function) · [`pandas.testing.assert_series_equal`](../reference/testing.md#testing-assert-series-equal)
- [ ] <a id="asserters-py-assert-frame-equal-l1355"></a>[`assert_frame_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L1355) (function) · [`pandas.testing.assert_frame_equal`](../reference/testing.md#testing-assert-frame-equal)
- [ ] <a id="asserters-py-assert-equal-l1610"></a>[`assert_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L1610) (function)
- [ ] <a id="asserters-py-assert-sp-array-equal-l1654"></a>[`assert_sp_array_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L1654) (function)
- [ ] <a id="asserters-py-assert-contains-all-l1687"></a>[`assert_contains_all`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L1687) (function)
- [ ] <a id="asserters-py-assert-copy-l1692"></a>[`assert_copy`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L1692) (function)
- [ ] <a id="asserters-py-is-extension-array-dtype-and-needs-i8-conversion-l1710"></a>[`is_extension_array_dtype_and_needs_i8_conversion`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L1710) (function)
- [ ] <a id="asserters-py-assert-indexing-slices-equivalent-l1726"></a>[`assert_indexing_slices_equivalent`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L1726) (function)
- [ ] <a id="asserters-py-assert-metadata-equivalent-l1740"></a>[`assert_metadata_equivalent`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/asserters.py#L1740) (function)

<a id="section-pandas-testing-compat-py"></a>

## `pandas/_testing/compat.py`

<a id="file-pandas-testing-compat-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/compat.py)

- [ ] <a id="compat-py-get-dtype-l17"></a>[`get_dtype`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/compat.py#L17) (function)
- [ ] <a id="compat-py-get-obj-l25"></a>[`get_obj`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/compat.py#L25) (function)

<a id="section-pandas-testing-contexts-py"></a>

## `pandas/_testing/contexts.py`

<a id="file-pandas-testing-contexts-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/contexts.py)

- [ ] <a id="contexts-py-decompress-file-l32"></a>[`decompress_file`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/contexts.py#L32) (function)
- [ ] <a id="contexts-py-set-timezone-l55"></a>[`set_timezone`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/contexts.py#L55) (function)
- [ ] <a id="contexts-py-set-timezone-settz-l77"></a>[`set_timezone.setTZ`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/contexts.py#L77) (nested)
- [ ] <a id="contexts-py-with-csv-dialect-l99"></a>[`with_csv_dialect`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/contexts.py#L99) (function)
- [ ] <a id="contexts-py-raises-chained-assignment-error-l132"></a>[`raises_chained_assignment_error`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/contexts.py#L132) (function)
