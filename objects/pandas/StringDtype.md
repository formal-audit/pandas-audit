# `pandas.StringDtype`

[All topics](../../README.md) · [Owner](../../reference/arrays.md#stringdtype) · [Object index](../README.md) · [Audit guide](../../guide.md)

Compare storage, logical dtype, null scalar, chunk boundaries and conversion with Python values. Include sliced buffers.

[Methods](#section-methods) · [Properties and attributes](#section-properties-and-attributes) · [Manual entries](#section-manual-entries) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-methods"></a>

## Methods

- [ ] <a id="stringdtype-construct-array-type"></a>[`pandas.StringDtype.construct_array_type`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/string_.py#L311) Check dtype construction, string round trips, equality, hashing, null scalar and array class selection with a custom dtype. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/arrays/string_/test_string_arrow.py#L33)
- [ ] <a id="stringdtype-construct-from-string"></a>[`pandas.StringDtype.construct_from_string`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/string_.py#L269) Check dtype construction, string round trips, equality, hashing, null scalar and array class selection with a custom dtype. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_mask.py#L94)
- [ ] <a id="stringdtype-empty"></a>[`pandas.StringDtype.empty`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/dtypes/base.py#L243) Compare dimensions with the axis lengths. Distinguish an empty axis from rows containing only missing values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_mask.py#L94)
- [ ] <a id="stringdtype-is-dtype"></a>[`pandas.StringDtype.is_dtype`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/dtypes/base.py#L323) Check dtype construction, string round trips, equality, hashing, null scalar and array class selection with a custom dtype. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/dtype.py#L23)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="stringdtype-index-class"></a>[`pandas.StringDtype.index_class`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/dtypes/base.py#L440) Compare scalar type, storage, byte width and index selection with an array built from this dtype. Inspect nullable values and conversions. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_mask.py#L94)
- [ ] <a id="stringdtype-kind"></a>[`pandas.StringDtype.kind`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/dtypes/base.py#L199) Compare scalar type, storage, byte width and index selection with an array built from this dtype. Inspect nullable values and conversions. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/dtype.py#L19)
- [ ] <a id="stringdtype-name"></a>[`pandas.StringDtype.name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/string_.py#L141) Verify name propagation through selection, arithmetic and reconstruction. Include unnamed and tuple labels. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_mask.py#L94)
- [ ] <a id="stringdtype-names"></a>[`pandas.StringDtype.names`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/dtypes/base.py#L224) Verify name propagation through selection, arithmetic and reconstruction. Include unnamed and tuple labels. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_mask.py#L94)
- [ ] <a id="stringdtype-type"></a>[`pandas.StringDtype.type`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/string_.py#L265) Compare scalar type, storage, byte width and index selection with an array built from this dtype. Inspect nullable values and conversions. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_mask.py#L94)

<a id="section-manual-entries"></a>

## Manual entries

- [ ] <a id="stringdtype-na-value"></a>[`pandas.StringDtype.na_value`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.StringDtype.na_value.html#pandas.StringDtype.na_value) Check dtype construction, string round trips, equality, hashing, null scalar and array class selection with a custom dtype. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/string_.py#L150) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_put.py#L285)
- [ ] <a id="stringdtype-storage"></a>[`pandas.StringDtype.storage`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.StringDtype.storage.html#pandas.StringDtype.storage) Compare scalar type, storage, byte width and index selection with an array built from this dtype. Inspect nullable values and conversions. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/string_.py#L174) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/arrays/string_/test_string_arrow.py#L24)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="stringdtype-eq"></a>[`pandas.StringDtype.__eq__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/string_.py#L235) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_mask.py#L94)
- [ ] <a id="stringdtype-from-arrow"></a>[`pandas.StringDtype.__from_arrow__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/string_.py#L360) Convert empty, sliced and chunked Arrow inputs with nulls. Check the resulting extension dtype and buffer lifetime. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_mask.py#L94)
- [ ] <a id="stringdtype-hash"></a>[`pandas.StringDtype.__hash__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/string_.py#L257) Check the Python protocol on empty, missing and boundary inputs. Verify return type and exception behavior. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_mask.py#L94)
- [ ] <a id="stringdtype-ne"></a>[`pandas.StringDtype.__ne__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/dtypes/base.py#L172) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_mask.py#L94)
- [ ] <a id="stringdtype-reduce"></a>[`pandas.StringDtype.__reduce__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/string_.py#L261) Round trip a trusted fixture. Compare class, metadata, dtype and missing values across supported protocols. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_mask.py#L94)
- [ ] <a id="stringdtype-repr"></a>[`pandas.StringDtype.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/string_.py#L231) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_mask.py#L94)
- [ ] <a id="stringdtype-setstate"></a>[`pandas.StringDtype.__setstate__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/string_.py#L252) Round trip a trusted fixture. Compare class, metadata, dtype and missing values across supported protocols. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_mask.py#L94)
- [ ] <a id="stringdtype-str"></a>[`pandas.StringDtype.__str__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/dtypes/base.py#L512) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_mask.py#L94)
- [ ] <a id="stringdtype-get-common-dtype"></a>[`pandas.StringDtype._get_common_dtype`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/string_.py#L332) Check dtype construction, string round trips, equality, hashing, null scalar and array class selection with a custom dtype. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_mask.py#L94)
- [ ] <a id="stringdtype-get-plot-converter"></a>[`pandas.StringDtype._get_plot_converter`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/dtypes/base.py#L477) Register a converter for a nonnumeric extension dtype and check axis values, units, empty data and restoration of the converter registry. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_mask.py#L94)
- [ ] <a id="stringdtype-is-boolean"></a>[`pandas.StringDtype._is_boolean`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/dtypes/base.py#L377) Check dtype classification and participation in numeric or boolean selection and reductions. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_mask.py#L94)
- [ ] <a id="stringdtype-is-numeric"></a>[`pandas.StringDtype._is_numeric`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/dtypes/base.py#L366) Check dtype classification and participation in numeric or boolean selection and reductions. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_mask.py#L94)
- [ ] <a id="stringdtype-metadata"></a>[`pandas.StringDtype._metadata`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/string_.py#L194) Exercise a subclass across slicing and reshaping. Inspect the constructed type, metadata propagation and sharing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_mask.py#L94)
