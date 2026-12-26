# Parameter choices for Exposed

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

<a id="section-pandas-api-internals-dataframe"></a>

## [`pandas.api.internals.DataFrame`](../../modules/pandas.api.internals.md#api-internals-dataframe)

- [ ] <a id="api-internals-dataframe-copy-false"></a>`pandas.api.internals.DataFrame(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="api-internals-dataframe-copy-none"></a>`pandas.api.internals.DataFrame(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="api-internals-dataframe-copy-true"></a>`pandas.api.internals.DataFrame(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-api-internals-index"></a>

## [`pandas.api.internals.Index`](../../modules/pandas.api.internals.md#api-internals-index)

- [ ] <a id="api-internals-index-copy-false"></a>`pandas.api.internals.Index(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="api-internals-index-copy-none"></a>`pandas.api.internals.Index(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="api-internals-index-copy-true"></a>`pandas.api.internals.Index(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="api-internals-index-tupleize-cols-false"></a>`pandas.api.internals.Index(tupleize_cols=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-internals-index-tupleize-cols-true"></a>`pandas.api.internals.Index(tupleize_cols=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-clipboards-check-dtype-backend"></a>

## [`pandas.io.clipboards.check_dtype_backend`](../../modules/pandas.io.clipboards.md#io-clipboards-check-dtype-backend)

- [ ] <a id="io-clipboards-check-dtype-backend-dtype-backend-numpy-nullable"></a>`pandas.io.clipboards.check_dtype_backend(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-clipboards-check-dtype-backend-dtype-backend-pyarrow"></a>`pandas.io.clipboards.check_dtype_backend(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation

<a id="section-pandas-io-clipboards-read-clipboard"></a>

## [`pandas.io.clipboards.read_clipboard`](../../modules/pandas.io.clipboards.md#io-clipboards-read-clipboard)

- [ ] <a id="io-clipboards-read-clipboard-dtype-backend-numpy-nullable"></a>`pandas.io.clipboards.read_clipboard(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-clipboards-read-clipboard-dtype-backend-pyarrow"></a>`pandas.io.clipboards.read_clipboard(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation

<a id="section-pandas-io-clipboards-to-clipboard"></a>

## [`pandas.io.clipboards.to_clipboard`](../../modules/pandas.io.clipboards.md#io-clipboards-to-clipboard)

- [ ] <a id="io-clipboards-to-clipboard-excel-false"></a>`pandas.io.clipboards.to_clipboard(excel=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-clipboards-to-clipboard-excel-true"></a>`pandas.io.clipboards.to_clipboard(excel=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-common-ioargs"></a>

## [`pandas.io.common.IOArgs`](../../modules/pandas.io.common.md#io-common-ioargs)

- [ ] <a id="io-common-ioargs-should-close-false"></a>`pandas.io.common.IOArgs(should_close=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-common-ioargs-should-close-true"></a>`pandas.io.common.IOArgs(should_close=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-common-iohandles"></a>

## [`pandas.io.common.IOHandles`](../../modules/pandas.io.common.md#io-common-iohandles)

- [ ] <a id="io-common-iohandles-is-wrapped-false"></a>`pandas.io.common.IOHandles(is_wrapped=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-common-iohandles-is-wrapped-true"></a>`pandas.io.common.IOHandles(is_wrapped=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-common-textiowrapper"></a>

## [`pandas.io.common.TextIOWrapper`](../../modules/pandas.io.common.md#io-common-textiowrapper)

- [ ] <a id="io-common-textiowrapper-line-buffering-false"></a>`pandas.io.common.TextIOWrapper(line_buffering=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default
- [ ] <a id="io-common-textiowrapper-line-buffering-true"></a>`pandas.io.common.TextIOWrapper(line_buffering=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default
- [ ] <a id="io-common-textiowrapper-write-through-false"></a>`pandas.io.common.TextIOWrapper(write_through=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default
- [ ] <a id="io-common-textiowrapper-write-through-true"></a>`pandas.io.common.TextIOWrapper(write_through=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default

<a id="section-pandas-io-common-dedup-names"></a>

## [`pandas.io.common.dedup_names`](../../modules/pandas.io.common.md#io-common-dedup-names)

- [ ] <a id="io-common-dedup-names-is-potential-multiindex-false"></a>`pandas.io.common.dedup_names(is_potential_multiindex=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-common-dedup-names-is-potential-multiindex-true"></a>`pandas.io.common.dedup_names(is_potential_multiindex=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-io-common-get-compression-method"></a>

## [`pandas.io.common.get_compression_method`](../../modules/pandas.io.common.md#io-common-get-compression-method)

- [ ] <a id="io-common-get-compression-method-compression-bz2"></a>`pandas.io.common.get_compression_method(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-common-get-compression-method-compression-gzip"></a>`pandas.io.common.get_compression_method(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-common-get-compression-method-compression-infer"></a>`pandas.io.common.get_compression_method(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-common-get-compression-method-compression-tar"></a>`pandas.io.common.get_compression_method(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-common-get-compression-method-compression-xz"></a>`pandas.io.common.get_compression_method(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-common-get-compression-method-compression-zip"></a>`pandas.io.common.get_compression_method(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-common-get-compression-method-compression-zstd"></a>`pandas.io.common.get_compression_method(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation

<a id="section-pandas-io-common-get-handle"></a>

## [`pandas.io.common.get_handle`](../../modules/pandas.io.common.md#io-common-get-handle)

- [ ] <a id="io-common-get-handle-compression-bz2"></a>`pandas.io.common.get_handle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-common-get-handle-compression-gzip"></a>`pandas.io.common.get_handle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-common-get-handle-compression-infer"></a>`pandas.io.common.get_handle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-common-get-handle-compression-tar"></a>`pandas.io.common.get_handle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-common-get-handle-compression-xz"></a>`pandas.io.common.get_handle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-common-get-handle-compression-zip"></a>`pandas.io.common.get_handle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-common-get-handle-compression-zstd"></a>`pandas.io.common.get_handle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-common-get-handle-compression-none"></a>`pandas.io.common.get_handle(compression=None)` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-common-get-handle-is-text-false"></a>`pandas.io.common.get_handle(is_text=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-common-get-handle-is-text-true"></a>`pandas.io.common.get_handle(is_text=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-common-get-handle-memory-map-false"></a>`pandas.io.common.get_handle(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-common-get-handle-memory-map-true"></a>`pandas.io.common.get_handle(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-common-import-optional-dependency"></a>

## [`pandas.io.common.import_optional_dependency`](../../modules/pandas.io.common.md#io-common-import-optional-dependency)

- [ ] <a id="io-common-import-optional-dependency-errors-ignore"></a>`pandas.io.common.import_optional_dependency(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-common-import-optional-dependency-errors-raise"></a>`pandas.io.common.import_optional_dependency(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-common-import-optional-dependency-errors-warn"></a>`pandas.io.common.import_optional_dependency(errors='warn')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration

<a id="section-pandas-io-common-is-list-like"></a>

## [`pandas.io.common.is_list_like`](../../modules/pandas.io.common.md#io-common-is-list-like)

- [ ] <a id="io-common-is-list-like-allow-sets-false"></a>`pandas.io.common.is_list_like(allow_sets=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-common-is-list-like-allow-sets-true"></a>`pandas.io.common.is_list_like(allow_sets=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-common-is-potential-multi-index"></a>

## [`pandas.io.common.is_potential_multi_index`](../../modules/pandas.io.common.md#io-common-is-potential-multi-index)

- [ ] <a id="io-common-is-potential-multi-index-index-col-false"></a>`pandas.io.common.is_potential_multi_index(index_col=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-common-is-potential-multi-index-index-col-none"></a>`pandas.io.common.is_potential_multi_index(index_col=None)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-common-is-potential-multi-index-index-col-true"></a>`pandas.io.common.is_potential_multi_index(index_col=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation

<a id="section-pandas-io-common-parse-url"></a>

## [`pandas.io.common.parse_url`](../../modules/pandas.io.common.md#io-common-parse-url)

- [ ] <a id="io-common-parse-url-allow-fragments-false"></a>`pandas.io.common.parse_url(allow_fragments=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default
- [ ] <a id="io-common-parse-url-allow-fragments-true"></a>`pandas.io.common.parse_url(allow_fragments=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default

<a id="section-pandas-io-common-stringify-path"></a>

## [`pandas.io.common.stringify_path`](../../modules/pandas.io.common.md#io-common-stringify-path)

- [ ] <a id="io-common-stringify-path-convert-file-like-false"></a>`pandas.io.common.stringify_path(convert_file_like=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-common-stringify-path-convert-file-like-true"></a>`pandas.io.common.stringify_path(convert_file_like=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-common-urljoin"></a>

## [`pandas.io.common.urljoin`](../../modules/pandas.io.common.md#io-common-urljoin)

- [ ] <a id="io-common-urljoin-allow-fragments-false"></a>`pandas.io.common.urljoin(allow_fragments=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default
- [ ] <a id="io-common-urljoin-allow-fragments-true"></a>`pandas.io.common.urljoin(allow_fragments=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default

<a id="section-pandas-io-feather-format-dataframe"></a>

## [`pandas.io.feather_format.DataFrame`](../../modules/pandas.io.feather_format.md#io-feather-format-dataframe)

- [ ] <a id="io-feather-format-dataframe-copy-false"></a>`pandas.io.feather_format.DataFrame(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-feather-format-dataframe-copy-none"></a>`pandas.io.feather_format.DataFrame(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-feather-format-dataframe-copy-true"></a>`pandas.io.feather_format.DataFrame(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-feather-format-arrow-table-to-pandas"></a>

## [`pandas.io.feather_format.arrow_table_to_pandas`](../../modules/pandas.io.feather_format.md#io-feather-format-arrow-table-to-pandas)

- [ ] <a id="io-feather-format-arrow-table-to-pandas-dtype-backend-numpy"></a>`pandas.io.feather_format.arrow_table_to_pandas(dtype_backend='numpy')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-feather-format-arrow-table-to-pandas-dtype-backend-numpy-nullable"></a>`pandas.io.feather_format.arrow_table_to_pandas(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-feather-format-arrow-table-to-pandas-dtype-backend-pyarrow"></a>`pandas.io.feather_format.arrow_table_to_pandas(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-feather-format-arrow-table-to-pandas-null-to-int64-false"></a>`pandas.io.feather_format.arrow_table_to_pandas(null_to_int64=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-feather-format-arrow-table-to-pandas-null-to-int64-true"></a>`pandas.io.feather_format.arrow_table_to_pandas(null_to_int64=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-feather-format-check-dtype-backend"></a>

## [`pandas.io.feather_format.check_dtype_backend`](../../modules/pandas.io.feather_format.md#io-feather-format-check-dtype-backend)

- [ ] <a id="io-feather-format-check-dtype-backend-dtype-backend-numpy-nullable"></a>`pandas.io.feather_format.check_dtype_backend(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-feather-format-check-dtype-backend-dtype-backend-pyarrow"></a>`pandas.io.feather_format.check_dtype_backend(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation

<a id="section-pandas-io-feather-format-get-handle"></a>

## [`pandas.io.feather_format.get_handle`](../../modules/pandas.io.feather_format.md#io-feather-format-get-handle)

- [ ] <a id="io-feather-format-get-handle-compression-bz2"></a>`pandas.io.feather_format.get_handle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-feather-format-get-handle-compression-gzip"></a>`pandas.io.feather_format.get_handle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-feather-format-get-handle-compression-infer"></a>`pandas.io.feather_format.get_handle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-feather-format-get-handle-compression-tar"></a>`pandas.io.feather_format.get_handle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-feather-format-get-handle-compression-xz"></a>`pandas.io.feather_format.get_handle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-feather-format-get-handle-compression-zip"></a>`pandas.io.feather_format.get_handle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-feather-format-get-handle-compression-zstd"></a>`pandas.io.feather_format.get_handle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-feather-format-get-handle-compression-none"></a>`pandas.io.feather_format.get_handle(compression=None)` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-feather-format-get-handle-is-text-false"></a>`pandas.io.feather_format.get_handle(is_text=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-feather-format-get-handle-is-text-true"></a>`pandas.io.feather_format.get_handle(is_text=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-feather-format-get-handle-memory-map-false"></a>`pandas.io.feather_format.get_handle(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-feather-format-get-handle-memory-map-true"></a>`pandas.io.feather_format.get_handle(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-feather-format-import-optional-dependency"></a>

## [`pandas.io.feather_format.import_optional_dependency`](../../modules/pandas.io.feather_format.md#io-feather-format-import-optional-dependency)

- [ ] <a id="io-feather-format-import-optional-dependency-errors-ignore"></a>`pandas.io.feather_format.import_optional_dependency(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-feather-format-import-optional-dependency-errors-raise"></a>`pandas.io.feather_format.import_optional_dependency(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-feather-format-import-optional-dependency-errors-warn"></a>`pandas.io.feather_format.import_optional_dependency(errors='warn')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration

<a id="section-pandas-io-feather-format-read-feather"></a>

## [`pandas.io.feather_format.read_feather`](../../modules/pandas.io.feather_format.md#io-feather-format-read-feather)

- [ ] <a id="io-feather-format-read-feather-dtype-backend-numpy-nullable"></a>`pandas.io.feather_format.read_feather(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-feather-format-read-feather-dtype-backend-pyarrow"></a>`pandas.io.feather_format.read_feather(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-feather-format-read-feather-use-threads-false"></a>`pandas.io.feather_format.read_feather(use_threads=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-feather-format-read-feather-use-threads-true"></a>`pandas.io.feather_format.read_feather(use_threads=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-csvs-csvformatter"></a>

## [`pandas.io.formats.csvs.CSVFormatter`](../../modules/pandas.io.formats.csvs.md#io-formats-csvs-csvformatter)

- [ ] <a id="io-formats-csvs-csvformatter-compression-bz2"></a>`pandas.io.formats.csvs.CSVFormatter(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-csvs-csvformatter-compression-gzip"></a>`pandas.io.formats.csvs.CSVFormatter(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-csvs-csvformatter-compression-infer"></a>`pandas.io.formats.csvs.CSVFormatter(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-csvs-csvformatter-compression-tar"></a>`pandas.io.formats.csvs.CSVFormatter(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-csvs-csvformatter-compression-xz"></a>`pandas.io.formats.csvs.CSVFormatter(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-csvs-csvformatter-compression-zip"></a>`pandas.io.formats.csvs.CSVFormatter(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-csvs-csvformatter-compression-zstd"></a>`pandas.io.formats.csvs.CSVFormatter(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-csvs-csvformatter-doublequote-false"></a>`pandas.io.formats.csvs.CSVFormatter(doublequote=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-csvs-csvformatter-doublequote-true"></a>`pandas.io.formats.csvs.CSVFormatter(doublequote=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-csvs-index"></a>

## [`pandas.io.formats.csvs.Index`](../../modules/pandas.io.formats.csvs.md#io-formats-csvs-index)

- [ ] <a id="io-formats-csvs-index-copy-false"></a>`pandas.io.formats.csvs.Index(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-csvs-index-copy-none"></a>`pandas.io.formats.csvs.Index(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-csvs-index-copy-true"></a>`pandas.io.formats.csvs.Index(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-csvs-index-tupleize-cols-false"></a>`pandas.io.formats.csvs.Index(tupleize_cols=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-csvs-index-tupleize-cols-true"></a>`pandas.io.formats.csvs.Index(tupleize_cols=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-csvs-get-handle"></a>

## [`pandas.io.formats.csvs.get_handle`](../../modules/pandas.io.formats.csvs.md#io-formats-csvs-get-handle)

- [ ] <a id="io-formats-csvs-get-handle-compression-bz2"></a>`pandas.io.formats.csvs.get_handle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-formats-csvs-get-handle-compression-gzip"></a>`pandas.io.formats.csvs.get_handle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-formats-csvs-get-handle-compression-infer"></a>`pandas.io.formats.csvs.get_handle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-formats-csvs-get-handle-compression-tar"></a>`pandas.io.formats.csvs.get_handle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-formats-csvs-get-handle-compression-xz"></a>`pandas.io.formats.csvs.get_handle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-formats-csvs-get-handle-compression-zip"></a>`pandas.io.formats.csvs.get_handle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-formats-csvs-get-handle-compression-zstd"></a>`pandas.io.formats.csvs.get_handle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-formats-csvs-get-handle-compression-none"></a>`pandas.io.formats.csvs.get_handle(compression=None)` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-csvs-get-handle-is-text-false"></a>`pandas.io.formats.csvs.get_handle(is_text=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-formats-csvs-get-handle-is-text-true"></a>`pandas.io.formats.csvs.get_handle(is_text=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-formats-csvs-get-handle-memory-map-false"></a>`pandas.io.formats.csvs.get_handle(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-formats-csvs-get-handle-memory-map-true"></a>`pandas.io.formats.csvs.get_handle(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-formats-csvs-notna"></a>

## [`pandas.io.formats.csvs.notna`](../../modules/pandas.io.formats.csvs.md#io-formats-csvs-notna)

- [ ] <a id="io-formats-csvs-notna-obj-false"></a>`pandas.io.formats.csvs.notna(obj=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration
- [ ] <a id="io-formats-csvs-notna-obj-true"></a>`pandas.io.formats.csvs.notna(obj=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration

<a id="section-pandas-io-formats-excel-dataframe"></a>

## [`pandas.io.formats.excel.DataFrame`](../../modules/pandas.io.formats.excel.md#io-formats-excel-dataframe)

- [ ] <a id="io-formats-excel-dataframe-copy-false"></a>`pandas.io.formats.excel.DataFrame(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-excel-dataframe-copy-none"></a>`pandas.io.formats.excel.DataFrame(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-excel-dataframe-copy-true"></a>`pandas.io.formats.excel.DataFrame(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-formats-excel-excelformatter"></a>

## [`pandas.io.formats.excel.ExcelFormatter`](../../modules/pandas.io.formats.excel.md#io-formats-excel-excelformatter)

- [ ] <a id="io-formats-excel-excelformatter-autofilter-false"></a>`pandas.io.formats.excel.ExcelFormatter(autofilter=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-excel-excelformatter-autofilter-true"></a>`pandas.io.formats.excel.ExcelFormatter(autofilter=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-excel-excelformatter-header-false"></a>`pandas.io.formats.excel.ExcelFormatter(header=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-formats-excel-excelformatter-header-true"></a>`pandas.io.formats.excel.ExcelFormatter(header=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-formats-excel-excelformatter-index-false"></a>`pandas.io.formats.excel.ExcelFormatter(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-formats-excel-excelformatter-index-true"></a>`pandas.io.formats.excel.ExcelFormatter(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-formats-excel-excelformatter-merge-cells-columns"></a>`pandas.io.formats.excel.ExcelFormatter(merge_cells='columns')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-excel-excelformatter-merge-cells-false"></a>`pandas.io.formats.excel.ExcelFormatter(merge_cells=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-excel-excelformatter-merge-cells-true"></a>`pandas.io.formats.excel.ExcelFormatter(merge_cells=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-excel-index"></a>

## [`pandas.io.formats.excel.Index`](../../modules/pandas.io.formats.excel.md#io-formats-excel-index)

- [ ] <a id="io-formats-excel-index-copy-false"></a>`pandas.io.formats.excel.Index(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-excel-index-copy-none"></a>`pandas.io.formats.excel.Index(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-excel-index-copy-true"></a>`pandas.io.formats.excel.Index(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-excel-index-tupleize-cols-false"></a>`pandas.io.formats.excel.Index(tupleize_cols=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-excel-index-tupleize-cols-true"></a>`pandas.io.formats.excel.Index(tupleize_cols=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-excel-multiindex"></a>

## [`pandas.io.formats.excel.MultiIndex`](../../modules/pandas.io.formats.excel.md#io-formats-excel-multiindex)

- [ ] <a id="io-formats-excel-multiindex-copy-false"></a>`pandas.io.formats.excel.MultiIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-formats-excel-multiindex-copy-true"></a>`pandas.io.formats.excel.MultiIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-formats-excel-multiindex-verify-integrity-false"></a>`pandas.io.formats.excel.MultiIndex(verify_integrity=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-excel-multiindex-verify-integrity-true"></a>`pandas.io.formats.excel.MultiIndex(verify_integrity=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-excel-periodindex"></a>

## [`pandas.io.formats.excel.PeriodIndex`](../../modules/pandas.io.formats.excel.md#io-formats-excel-periodindex)

- [ ] <a id="io-formats-excel-periodindex-copy-false"></a>`pandas.io.formats.excel.PeriodIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-excel-periodindex-copy-none"></a>`pandas.io.formats.excel.PeriodIndex(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-excel-periodindex-copy-true"></a>`pandas.io.formats.excel.PeriodIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-formats-excel-get-level-lengths"></a>

## [`pandas.io.formats.excel.get_level_lengths`](../../modules/pandas.io.formats.excel.md#io-formats-excel-get-level-lengths)

- [ ] <a id="io-formats-excel-get-level-lengths-sentinel-false"></a>`pandas.io.formats.excel.get_level_lengths(sentinel=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-excel-get-level-lengths-sentinel-true"></a>`pandas.io.formats.excel.get_level_lengths(sentinel=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-io-formats-excel-is-list-like"></a>

## [`pandas.io.formats.excel.is_list_like`](../../modules/pandas.io.formats.excel.md#io-formats-excel-is-list-like)

- [ ] <a id="io-formats-excel-is-list-like-allow-sets-false"></a>`pandas.io.formats.excel.is_list_like(allow_sets=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-formats-excel-is-list-like-allow-sets-true"></a>`pandas.io.formats.excel.is_list_like(allow_sets=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-formats-format-categorical"></a>

## [`pandas.io.formats.format.Categorical`](../../modules/pandas.io.formats.format.md#io-formats-format-categorical)

- [ ] <a id="io-formats-format-categorical-copy-false"></a>`pandas.io.formats.format.Categorical(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-formats-format-categorical-copy-true"></a>`pandas.io.formats.format.Categorical(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-formats-format-categoricaldtype"></a>

## [`pandas.io.formats.format.CategoricalDtype`](../../modules/pandas.io.formats.format.md#io-formats-format-categoricaldtype)

- [ ] <a id="io-formats-format-categoricaldtype-ordered-false"></a>`pandas.io.formats.format.CategoricalDtype(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-format-categoricaldtype-ordered-true"></a>`pandas.io.formats.format.CategoricalDtype(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-format-dataframeformatter"></a>

## [`pandas.io.formats.format.DataFrameFormatter`](../../modules/pandas.io.formats.format.md#io-formats-format-dataframeformatter)

- [ ] <a id="io-formats-format-dataframeformatter-bold-rows-false"></a>`pandas.io.formats.format.DataFrameFormatter(bold_rows=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-format-dataframeformatter-bold-rows-true"></a>`pandas.io.formats.format.DataFrameFormatter(bold_rows=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-format-dataframeformatter-escape-false"></a>`pandas.io.formats.format.DataFrameFormatter(escape=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-format-dataframeformatter-escape-true"></a>`pandas.io.formats.format.DataFrameFormatter(escape=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-format-dataframeformatter-header-false"></a>`pandas.io.formats.format.DataFrameFormatter(header=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-formats-format-dataframeformatter-header-true"></a>`pandas.io.formats.format.DataFrameFormatter(header=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-formats-format-dataframeformatter-index-false"></a>`pandas.io.formats.format.DataFrameFormatter(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-formats-format-dataframeformatter-index-true"></a>`pandas.io.formats.format.DataFrameFormatter(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-formats-format-dataframeformatter-index-names-false"></a>`pandas.io.formats.format.DataFrameFormatter(index_names=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-format-dataframeformatter-index-names-true"></a>`pandas.io.formats.format.DataFrameFormatter(index_names=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-format-dataframeformatter-show-dimensions-false"></a>`pandas.io.formats.format.DataFrameFormatter(show_dimensions=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-format-dataframeformatter-show-dimensions-true"></a>`pandas.io.formats.format.DataFrameFormatter(show_dimensions=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-format-dataframeformatter-sparsify-false"></a>`pandas.io.formats.format.DataFrameFormatter(sparsify=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-format-dataframeformatter-sparsify-none"></a>`pandas.io.formats.format.DataFrameFormatter(sparsify=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-format-dataframeformatter-sparsify-true"></a>`pandas.io.formats.format.DataFrameFormatter(sparsify=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-io-formats-format-datetimearray"></a>

## [`pandas.io.formats.format.DatetimeArray`](../../modules/pandas.io.formats.format.md#io-formats-format-datetimearray)

- [ ] <a id="io-formats-format-datetimearray-copy-false"></a>`pandas.io.formats.format.DatetimeArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-formats-format-datetimearray-copy-true"></a>`pandas.io.formats.format.DatetimeArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-formats-format-datetimeindex"></a>

## [`pandas.io.formats.format.DatetimeIndex`](../../modules/pandas.io.formats.format.md#io-formats-format-datetimeindex)

- [ ] <a id="io-formats-format-datetimeindex-ambiguous-nat"></a>`pandas.io.formats.format.DatetimeIndex(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-formats-format-datetimeindex-ambiguous-infer"></a>`pandas.io.formats.format.DatetimeIndex(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-formats-format-datetimeindex-ambiguous-raise"></a>`pandas.io.formats.format.DatetimeIndex(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-formats-format-datetimeindex-ambiguous-false"></a>`pandas.io.formats.format.DatetimeIndex(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-formats-format-datetimeindex-ambiguous-true"></a>`pandas.io.formats.format.DatetimeIndex(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-formats-format-datetimeindex-copy-false"></a>`pandas.io.formats.format.DatetimeIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-format-datetimeindex-copy-none"></a>`pandas.io.formats.format.DatetimeIndex(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-format-datetimeindex-copy-true"></a>`pandas.io.formats.format.DatetimeIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-format-datetimeindex-dayfirst-false"></a>`pandas.io.formats.format.DatetimeIndex(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-formats-format-datetimeindex-dayfirst-true"></a>`pandas.io.formats.format.DatetimeIndex(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-formats-format-datetimeindex-yearfirst-false"></a>`pandas.io.formats.format.DatetimeIndex(yearfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-formats-format-datetimeindex-yearfirst-true"></a>`pandas.io.formats.format.DatetimeIndex(yearfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation

<a id="section-pandas-io-formats-format-datetimetzdtype"></a>

## [`pandas.io.formats.format.DatetimeTZDtype`](../../modules/pandas.io.formats.format.md#io-formats-format-datetimetzdtype)

- [ ] <a id="io-formats-format-datetimetzdtype-unit-ms"></a>`pandas.io.formats.format.DatetimeTZDtype(unit='ms')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="io-formats-format-datetimetzdtype-unit-ns"></a>`pandas.io.formats.format.DatetimeTZDtype(unit='ns')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="io-formats-format-datetimetzdtype-unit-s"></a>`pandas.io.formats.format.DatetimeTZDtype(unit='s')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="io-formats-format-datetimetzdtype-unit-us"></a>`pandas.io.formats.format.DatetimeTZDtype(unit='us')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation

<a id="section-pandas-io-formats-format-engformatter"></a>

## [`pandas.io.formats.format.EngFormatter`](../../modules/pandas.io.formats.format.md#io-formats-format-engformatter)

- [ ] <a id="io-formats-format-engformatter-use-eng-prefix-false"></a>`pandas.io.formats.format.EngFormatter(use_eng_prefix=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-format-engformatter-use-eng-prefix-true"></a>`pandas.io.formats.format.EngFormatter(use_eng_prefix=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-format-index"></a>

## [`pandas.io.formats.format.Index`](../../modules/pandas.io.formats.format.md#io-formats-format-index)

- [ ] <a id="io-formats-format-index-copy-false"></a>`pandas.io.formats.format.Index(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-format-index-copy-none"></a>`pandas.io.formats.format.Index(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-format-index-copy-true"></a>`pandas.io.formats.format.Index(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-format-index-tupleize-cols-false"></a>`pandas.io.formats.format.Index(tupleize_cols=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-format-index-tupleize-cols-true"></a>`pandas.io.formats.format.Index(tupleize_cols=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-format-multiindex"></a>

## [`pandas.io.formats.format.MultiIndex`](../../modules/pandas.io.formats.format.md#io-formats-format-multiindex)

- [ ] <a id="io-formats-format-multiindex-copy-false"></a>`pandas.io.formats.format.MultiIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-formats-format-multiindex-copy-true"></a>`pandas.io.formats.format.MultiIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-formats-format-multiindex-verify-integrity-false"></a>`pandas.io.formats.format.MultiIndex(verify_integrity=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-format-multiindex-verify-integrity-true"></a>`pandas.io.formats.format.MultiIndex(verify_integrity=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-format-periodindex"></a>

## [`pandas.io.formats.format.PeriodIndex`](../../modules/pandas.io.formats.format.md#io-formats-format-periodindex)

- [ ] <a id="io-formats-format-periodindex-copy-false"></a>`pandas.io.formats.format.PeriodIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-format-periodindex-copy-none"></a>`pandas.io.formats.format.PeriodIndex(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-format-periodindex-copy-true"></a>`pandas.io.formats.format.PeriodIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-formats-format-seriesformatter"></a>

## [`pandas.io.formats.format.SeriesFormatter`](../../modules/pandas.io.formats.format.md#io-formats-format-seriesformatter)

- [ ] <a id="io-formats-format-seriesformatter-dtype-false"></a>`pandas.io.formats.format.SeriesFormatter(dtype=False)` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, boolean default
- [ ] <a id="io-formats-format-seriesformatter-dtype-true"></a>`pandas.io.formats.format.SeriesFormatter(dtype=True)` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, boolean default
- [ ] <a id="io-formats-format-seriesformatter-header-false"></a>`pandas.io.formats.format.SeriesFormatter(header=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-formats-format-seriesformatter-header-true"></a>`pandas.io.formats.format.SeriesFormatter(header=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-formats-format-seriesformatter-index-false"></a>`pandas.io.formats.format.SeriesFormatter(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-formats-format-seriesformatter-index-true"></a>`pandas.io.formats.format.SeriesFormatter(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-formats-format-seriesformatter-length-false"></a>`pandas.io.formats.format.SeriesFormatter(length=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-format-seriesformatter-length-true"></a>`pandas.io.formats.format.SeriesFormatter(length=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-format-seriesformatter-name-false"></a>`pandas.io.formats.format.SeriesFormatter(name=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-format-seriesformatter-name-true"></a>`pandas.io.formats.format.SeriesFormatter(name=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-format-timedeltaarray"></a>

## [`pandas.io.formats.format.TimedeltaArray`](../../modules/pandas.io.formats.format.md#io-formats-format-timedeltaarray)

- [ ] <a id="io-formats-format-timedeltaarray-copy-false"></a>`pandas.io.formats.format.TimedeltaArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-formats-format-timedeltaarray-copy-true"></a>`pandas.io.formats.format.TimedeltaArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-formats-format-timedeltaindex"></a>

## [`pandas.io.formats.format.TimedeltaIndex`](../../modules/pandas.io.formats.format.md#io-formats-format-timedeltaindex)

- [ ] <a id="io-formats-format-timedeltaindex-copy-false"></a>`pandas.io.formats.format.TimedeltaIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-format-timedeltaindex-copy-none"></a>`pandas.io.formats.format.TimedeltaIndex(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-format-timedeltaindex-copy-true"></a>`pandas.io.formats.format.TimedeltaIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-formats-format-ensure-index"></a>

## [`pandas.io.formats.format.ensure_index`](../../modules/pandas.io.formats.format.md#io-formats-format-ensure-index)

- [ ] <a id="io-formats-format-ensure-index-copy-false"></a>`pandas.io.formats.format.ensure_index(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-formats-format-ensure-index-copy-true"></a>`pandas.io.formats.format.ensure_index(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-formats-format-format-array"></a>

## [`pandas.io.formats.format.format_array`](../../modules/pandas.io.formats.format.md#io-formats-format-format-array)

- [ ] <a id="io-formats-format-format-array-leading-space-false"></a>`pandas.io.formats.format.format_array(leading_space=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-format-format-array-leading-space-true"></a>`pandas.io.formats.format.format_array(leading_space=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-format-get-format-datetime64"></a>

## [`pandas.io.formats.format.get_format_datetime64`](../../modules/pandas.io.formats.format.md#io-formats-format-get-format-datetime64)

- [ ] <a id="io-formats-format-get-format-datetime64-is-dates-only-false"></a>`pandas.io.formats.format.get_format_datetime64(is_dates_only=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-format-get-format-datetime64-is-dates-only-true"></a>`pandas.io.formats.format.get_format_datetime64(is_dates_only=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-io-formats-format-get-format-timedelta64"></a>

## [`pandas.io.formats.format.get_format_timedelta64`](../../modules/pandas.io.formats.format.md#io-formats-format-get-format-timedelta64)

- [ ] <a id="io-formats-format-get-format-timedelta64-box-false"></a>`pandas.io.formats.format.get_format_timedelta64(box=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-format-get-format-timedelta64-box-true"></a>`pandas.io.formats.format.get_format_timedelta64(box=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-format-get-level-lengths"></a>

## [`pandas.io.formats.format.get_level_lengths`](../../modules/pandas.io.formats.format.md#io-formats-format-get-level-lengths)

- [ ] <a id="io-formats-format-get-level-lengths-sentinel-false"></a>`pandas.io.formats.format.get_level_lengths(sentinel=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-format-get-level-lengths-sentinel-true"></a>`pandas.io.formats.format.get_level_lengths(sentinel=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-io-formats-format-is-list-like"></a>

## [`pandas.io.formats.format.is_list_like`](../../modules/pandas.io.formats.format.md#io-formats-format-is-list-like)

- [ ] <a id="io-formats-format-is-list-like-allow-sets-false"></a>`pandas.io.formats.format.is_list_like(allow_sets=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-format-is-list-like-allow-sets-true"></a>`pandas.io.formats.format.is_list_like(allow_sets=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-format-isna"></a>

## [`pandas.io.formats.format.isna`](../../modules/pandas.io.formats.format.md#io-formats-format-isna)

- [ ] <a id="io-formats-format-isna-obj-false"></a>`pandas.io.formats.format.isna(obj=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration
- [ ] <a id="io-formats-format-isna-obj-true"></a>`pandas.io.formats.format.isna(obj=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration

<a id="section-pandas-io-formats-format-notna"></a>

## [`pandas.io.formats.format.notna`](../../modules/pandas.io.formats.format.md#io-formats-format-notna)

- [ ] <a id="io-formats-format-notna-obj-false"></a>`pandas.io.formats.format.notna(obj=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration
- [ ] <a id="io-formats-format-notna-obj-true"></a>`pandas.io.formats.format.notna(obj=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration

<a id="section-pandas-io-formats-format-set-eng-float-format"></a>

## [`pandas.io.formats.format.set_eng_float_format`](../../modules/pandas.io.formats.format.md#io-formats-format-set-eng-float-format)

- [ ] <a id="io-formats-format-set-eng-float-format-use-eng-prefix-false"></a>`pandas.io.formats.format.set_eng_float_format(use_eng_prefix=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-format-set-eng-float-format-use-eng-prefix-true"></a>`pandas.io.formats.format.set_eng_float_format(use_eng_prefix=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-format-stringify-path"></a>

## [`pandas.io.formats.format.stringify_path`](../../modules/pandas.io.formats.format.md#io-formats-format-stringify-path)

- [ ] <a id="io-formats-format-stringify-path-convert-file-like-false"></a>`pandas.io.formats.format.stringify_path(convert_file_like=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-formats-format-stringify-path-convert-file-like-true"></a>`pandas.io.formats.format.stringify_path(convert_file_like=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-formats-html-dataframeformatter"></a>

## [`pandas.io.formats.html.DataFrameFormatter`](../../modules/pandas.io.formats.html.md#io-formats-html-dataframeformatter)

- [ ] <a id="io-formats-html-dataframeformatter-bold-rows-false"></a>`pandas.io.formats.html.DataFrameFormatter(bold_rows=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-html-dataframeformatter-bold-rows-true"></a>`pandas.io.formats.html.DataFrameFormatter(bold_rows=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-html-dataframeformatter-escape-false"></a>`pandas.io.formats.html.DataFrameFormatter(escape=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-html-dataframeformatter-escape-true"></a>`pandas.io.formats.html.DataFrameFormatter(escape=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-html-dataframeformatter-header-false"></a>`pandas.io.formats.html.DataFrameFormatter(header=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-formats-html-dataframeformatter-header-true"></a>`pandas.io.formats.html.DataFrameFormatter(header=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-formats-html-dataframeformatter-index-false"></a>`pandas.io.formats.html.DataFrameFormatter(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-formats-html-dataframeformatter-index-true"></a>`pandas.io.formats.html.DataFrameFormatter(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-formats-html-dataframeformatter-index-names-false"></a>`pandas.io.formats.html.DataFrameFormatter(index_names=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-html-dataframeformatter-index-names-true"></a>`pandas.io.formats.html.DataFrameFormatter(index_names=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-html-dataframeformatter-show-dimensions-false"></a>`pandas.io.formats.html.DataFrameFormatter(show_dimensions=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-html-dataframeformatter-show-dimensions-true"></a>`pandas.io.formats.html.DataFrameFormatter(show_dimensions=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-html-dataframeformatter-sparsify-false"></a>`pandas.io.formats.html.DataFrameFormatter(sparsify=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-html-dataframeformatter-sparsify-none"></a>`pandas.io.formats.html.DataFrameFormatter(sparsify=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-html-dataframeformatter-sparsify-true"></a>`pandas.io.formats.html.DataFrameFormatter(sparsify=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-io-formats-html-htmlformatter"></a>

## [`pandas.io.formats.html.HTMLFormatter`](../../modules/pandas.io.formats.html.md#io-formats-html-htmlformatter)

- [ ] <a id="io-formats-html-htmlformatter-border-false"></a>`pandas.io.formats.html.HTMLFormatter(border=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-html-htmlformatter-border-none"></a>`pandas.io.formats.html.HTMLFormatter(border=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-html-htmlformatter-border-true"></a>`pandas.io.formats.html.HTMLFormatter(border=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-html-htmlformatter-render-links-false"></a>`pandas.io.formats.html.HTMLFormatter(render_links=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-html-htmlformatter-render-links-true"></a>`pandas.io.formats.html.HTMLFormatter(render_links=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-html-multiindex"></a>

## [`pandas.io.formats.html.MultiIndex`](../../modules/pandas.io.formats.html.md#io-formats-html-multiindex)

- [ ] <a id="io-formats-html-multiindex-copy-false"></a>`pandas.io.formats.html.MultiIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-formats-html-multiindex-copy-true"></a>`pandas.io.formats.html.MultiIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-formats-html-multiindex-verify-integrity-false"></a>`pandas.io.formats.html.MultiIndex(verify_integrity=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-html-multiindex-verify-integrity-true"></a>`pandas.io.formats.html.MultiIndex(verify_integrity=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-html-notebookformatter"></a>

## [`pandas.io.formats.html.NotebookFormatter`](../../modules/pandas.io.formats.html.md#io-formats-html-notebookformatter)

- [ ] <a id="io-formats-html-notebookformatter-border-false"></a>`pandas.io.formats.html.NotebookFormatter(border=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-html-notebookformatter-border-none"></a>`pandas.io.formats.html.NotebookFormatter(border=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-html-notebookformatter-border-true"></a>`pandas.io.formats.html.NotebookFormatter(border=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-html-notebookformatter-render-links-false"></a>`pandas.io.formats.html.NotebookFormatter(render_links=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-html-notebookformatter-render-links-true"></a>`pandas.io.formats.html.NotebookFormatter(render_links=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-html-get-level-lengths"></a>

## [`pandas.io.formats.html.get_level_lengths`](../../modules/pandas.io.formats.html.md#io-formats-html-get-level-lengths)

- [ ] <a id="io-formats-html-get-level-lengths-sentinel-false"></a>`pandas.io.formats.html.get_level_lengths(sentinel=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-html-get-level-lengths-sentinel-true"></a>`pandas.io.formats.html.get_level_lengths(sentinel=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-io-formats-html-pprint-thing"></a>

## [`pandas.io.formats.html.pprint_thing`](../../modules/pandas.io.formats.html.md#io-formats-html-pprint-thing)

- [ ] <a id="io-formats-html-pprint-thing-default-escapes-false"></a>`pandas.io.formats.html.pprint_thing(default_escapes=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-html-pprint-thing-default-escapes-true"></a>`pandas.io.formats.html.pprint_thing(default_escapes=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-html-pprint-thing-quote-strings-false"></a>`pandas.io.formats.html.pprint_thing(quote_strings=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-html-pprint-thing-quote-strings-true"></a>`pandas.io.formats.html.pprint_thing(quote_strings=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-html-pprint-thing-use-display-precision-false"></a>`pandas.io.formats.html.pprint_thing(use_display_precision=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-html-pprint-thing-use-display-precision-true"></a>`pandas.io.formats.html.pprint_thing(use_display_precision=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-info-dataframeinfo"></a>

## [`pandas.io.formats.info.DataFrameInfo`](../../modules/pandas.io.formats.info.md#io-formats-info-dataframeinfo)

- [ ] <a id="io-formats-info-dataframeinfo-memory-usage-false"></a>`pandas.io.formats.info.DataFrameInfo(memory_usage=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-info-dataframeinfo-memory-usage-none"></a>`pandas.io.formats.info.DataFrameInfo(memory_usage=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-info-dataframeinfo-memory-usage-true"></a>`pandas.io.formats.info.DataFrameInfo(memory_usage=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-io-formats-info-seriesinfo"></a>

## [`pandas.io.formats.info.SeriesInfo`](../../modules/pandas.io.formats.info.md#io-formats-info-seriesinfo)

- [ ] <a id="io-formats-info-seriesinfo-memory-usage-false"></a>`pandas.io.formats.info.SeriesInfo(memory_usage=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-info-seriesinfo-memory-usage-none"></a>`pandas.io.formats.info.SeriesInfo(memory_usage=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-info-seriesinfo-memory-usage-true"></a>`pandas.io.formats.info.SeriesInfo(memory_usage=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-io-formats-info-pprint-thing"></a>

## [`pandas.io.formats.info.pprint_thing`](../../modules/pandas.io.formats.info.md#io-formats-info-pprint-thing)

- [ ] <a id="io-formats-info-pprint-thing-default-escapes-false"></a>`pandas.io.formats.info.pprint_thing(default_escapes=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-info-pprint-thing-default-escapes-true"></a>`pandas.io.formats.info.pprint_thing(default_escapes=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-info-pprint-thing-quote-strings-false"></a>`pandas.io.formats.info.pprint_thing(quote_strings=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-info-pprint-thing-quote-strings-true"></a>`pandas.io.formats.info.pprint_thing(quote_strings=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-info-pprint-thing-use-display-precision-false"></a>`pandas.io.formats.info.pprint_thing(use_display_precision=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-info-pprint-thing-use-display-precision-true"></a>`pandas.io.formats.info.pprint_thing(use_display_precision=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-printing-enable-data-resource-formatter"></a>

## [`pandas.io.formats.printing.enable_data_resource_formatter`](../../modules/pandas.io.formats.printing.md#io-formats-printing-enable-data-resource-formatter)

- [ ] <a id="io-formats-printing-enable-data-resource-formatter-enable-false"></a>`pandas.io.formats.printing.enable_data_resource_formatter(enable=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-printing-enable-data-resource-formatter-enable-true"></a>`pandas.io.formats.printing.enable_data_resource_formatter(enable=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-io-formats-printing-format-object-summary"></a>

## [`pandas.io.formats.printing.format_object_summary`](../../modules/pandas.io.formats.printing.md#io-formats-printing-format-object-summary)

- [ ] <a id="io-formats-printing-format-object-summary-indent-for-name-false"></a>`pandas.io.formats.printing.format_object_summary(indent_for_name=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-printing-format-object-summary-indent-for-name-true"></a>`pandas.io.formats.printing.format_object_summary(indent_for_name=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-printing-format-object-summary-is-justify-false"></a>`pandas.io.formats.printing.format_object_summary(is_justify=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-printing-format-object-summary-is-justify-true"></a>`pandas.io.formats.printing.format_object_summary(is_justify=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-printing-format-object-summary-line-break-each-value-false"></a>`pandas.io.formats.printing.format_object_summary(line_break_each_value=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-printing-format-object-summary-line-break-each-value-true"></a>`pandas.io.formats.printing.format_object_summary(line_break_each_value=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-printing-notna"></a>

## [`pandas.io.formats.printing.notna`](../../modules/pandas.io.formats.printing.md#io-formats-printing-notna)

- [ ] <a id="io-formats-printing-notna-obj-false"></a>`pandas.io.formats.printing.notna(obj=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration
- [ ] <a id="io-formats-printing-notna-obj-true"></a>`pandas.io.formats.printing.notna(obj=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration

<a id="section-pandas-io-formats-printing-pprint-thing"></a>

## [`pandas.io.formats.printing.pprint_thing`](../../modules/pandas.io.formats.printing.md#io-formats-printing-pprint-thing)

- [ ] <a id="io-formats-printing-pprint-thing-default-escapes-false"></a>`pandas.io.formats.printing.pprint_thing(default_escapes=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-printing-pprint-thing-default-escapes-true"></a>`pandas.io.formats.printing.pprint_thing(default_escapes=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-printing-pprint-thing-quote-strings-false"></a>`pandas.io.formats.printing.pprint_thing(quote_strings=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-printing-pprint-thing-quote-strings-true"></a>`pandas.io.formats.printing.pprint_thing(quote_strings=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-printing-pprint-thing-use-display-precision-false"></a>`pandas.io.formats.printing.pprint_thing(use_display_precision=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-printing-pprint-thing-use-display-precision-true"></a>`pandas.io.formats.printing.pprint_thing(use_display_precision=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-string-pprint-thing"></a>

## [`pandas.io.formats.string.pprint_thing`](../../modules/pandas.io.formats.string.md#io-formats-string-pprint-thing)

- [ ] <a id="io-formats-string-pprint-thing-default-escapes-false"></a>`pandas.io.formats.string.pprint_thing(default_escapes=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-string-pprint-thing-default-escapes-true"></a>`pandas.io.formats.string.pprint_thing(default_escapes=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-string-pprint-thing-quote-strings-false"></a>`pandas.io.formats.string.pprint_thing(quote_strings=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-string-pprint-thing-quote-strings-true"></a>`pandas.io.formats.string.pprint_thing(quote_strings=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-string-pprint-thing-use-display-precision-false"></a>`pandas.io.formats.string.pprint_thing(use_display_precision=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-string-pprint-thing-use-display-precision-true"></a>`pandas.io.formats.string.pprint_thing(use_display_precision=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-style-dataframe"></a>

## [`pandas.io.formats.style.DataFrame`](../../modules/pandas.io.formats.style.md#io-formats-style-dataframe)

- [ ] <a id="io-formats-style-dataframe-copy-false"></a>`pandas.io.formats.style.DataFrame(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-style-dataframe-copy-none"></a>`pandas.io.formats.style.DataFrame(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-style-dataframe-copy-true"></a>`pandas.io.formats.style.DataFrame(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-formats-style-rangeindex"></a>

## [`pandas.io.formats.style.RangeIndex`](../../modules/pandas.io.formats.style.md#io-formats-style-rangeindex)

- [ ] <a id="io-formats-style-rangeindex-copy-false"></a>`pandas.io.formats.style.RangeIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-formats-style-rangeindex-copy-true"></a>`pandas.io.formats.style.RangeIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-formats-style-series"></a>

## [`pandas.io.formats.style.Series`](../../modules/pandas.io.formats.style.md#io-formats-style-series)

- [ ] <a id="io-formats-style-series-copy-false"></a>`pandas.io.formats.style.Series(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-style-series-copy-none"></a>`pandas.io.formats.style.Series(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-style-series-copy-true"></a>`pandas.io.formats.style.Series(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-formats-style-stylerrenderer"></a>

## [`pandas.io.formats.style.StylerRenderer`](../../modules/pandas.io.formats.style.md#io-formats-style-stylerrenderer)

- [ ] <a id="io-formats-style-stylerrenderer-cell-ids-false"></a>`pandas.io.formats.style.StylerRenderer(cell_ids=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-style-stylerrenderer-cell-ids-true"></a>`pandas.io.formats.style.StylerRenderer(cell_ids=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-style-tooltips"></a>

## [`pandas.io.formats.style.Tooltips`](../../modules/pandas.io.formats.style.md#io-formats-style-tooltips)

- [ ] <a id="io-formats-style-tooltips-as-title-attribute-false"></a>`pandas.io.formats.style.Tooltips(as_title_attribute=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-style-tooltips-as-title-attribute-true"></a>`pandas.io.formats.style.Tooltips(as_title_attribute=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-style-import-optional-dependency"></a>

## [`pandas.io.formats.style.import_optional_dependency`](../../modules/pandas.io.formats.style.md#io-formats-style-import-optional-dependency)

- [ ] <a id="io-formats-style-import-optional-dependency-errors-ignore"></a>`pandas.io.formats.style.import_optional_dependency(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-formats-style-import-optional-dependency-errors-raise"></a>`pandas.io.formats.style.import_optional_dependency(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-formats-style-import-optional-dependency-errors-warn"></a>`pandas.io.formats.style.import_optional_dependency(errors='warn')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration

<a id="section-pandas-io-formats-style-render-dataframe"></a>

## [`pandas.io.formats.style_render.DataFrame`](../../modules/pandas.io.formats.style_render.md#io-formats-style-render-dataframe)

- [ ] <a id="io-formats-style-render-dataframe-copy-false"></a>`pandas.io.formats.style_render.DataFrame(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-style-render-dataframe-copy-none"></a>`pandas.io.formats.style_render.DataFrame(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-style-render-dataframe-copy-true"></a>`pandas.io.formats.style_render.DataFrame(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-formats-style-render-index"></a>

## [`pandas.io.formats.style_render.Index`](../../modules/pandas.io.formats.style_render.md#io-formats-style-render-index)

- [ ] <a id="io-formats-style-render-index-copy-false"></a>`pandas.io.formats.style_render.Index(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-style-render-index-copy-none"></a>`pandas.io.formats.style_render.Index(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-style-render-index-copy-true"></a>`pandas.io.formats.style_render.Index(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-style-render-index-tupleize-cols-false"></a>`pandas.io.formats.style_render.Index(tupleize_cols=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-style-render-index-tupleize-cols-true"></a>`pandas.io.formats.style_render.Index(tupleize_cols=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-style-render-multiindex"></a>

## [`pandas.io.formats.style_render.MultiIndex`](../../modules/pandas.io.formats.style_render.md#io-formats-style-render-multiindex)

- [ ] <a id="io-formats-style-render-multiindex-copy-false"></a>`pandas.io.formats.style_render.MultiIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-formats-style-render-multiindex-copy-true"></a>`pandas.io.formats.style_render.MultiIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-formats-style-render-multiindex-verify-integrity-false"></a>`pandas.io.formats.style_render.MultiIndex(verify_integrity=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-style-render-multiindex-verify-integrity-true"></a>`pandas.io.formats.style_render.MultiIndex(verify_integrity=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-style-render-series"></a>

## [`pandas.io.formats.style_render.Series`](../../modules/pandas.io.formats.style_render.md#io-formats-style-render-series)

- [ ] <a id="io-formats-style-render-series-copy-false"></a>`pandas.io.formats.style_render.Series(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-style-render-series-copy-none"></a>`pandas.io.formats.style_render.Series(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-formats-style-render-series-copy-true"></a>`pandas.io.formats.style_render.Series(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-formats-style-render-stylerrenderer"></a>

## [`pandas.io.formats.style_render.StylerRenderer`](../../modules/pandas.io.formats.style_render.md#io-formats-style-render-stylerrenderer)

- [ ] <a id="io-formats-style-render-stylerrenderer-cell-ids-false"></a>`pandas.io.formats.style_render.StylerRenderer(cell_ids=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-style-render-stylerrenderer-cell-ids-true"></a>`pandas.io.formats.style_render.StylerRenderer(cell_ids=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-style-render-tooltips"></a>

## [`pandas.io.formats.style_render.Tooltips`](../../modules/pandas.io.formats.style_render.md#io-formats-style-render-tooltips)

- [ ] <a id="io-formats-style-render-tooltips-as-title-attribute-false"></a>`pandas.io.formats.style_render.Tooltips(as_title_attribute=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-style-render-tooltips-as-title-attribute-true"></a>`pandas.io.formats.style_render.Tooltips(as_title_attribute=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-style-render-typeddict"></a>

## [`pandas.io.formats.style_render.TypedDict`](../../modules/pandas.io.formats.style_render.md#io-formats-style-render-typeddict)

- [ ] <a id="io-formats-style-render-typeddict-total-false"></a>`pandas.io.formats.style_render.TypedDict(total=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default
- [ ] <a id="io-formats-style-render-typeddict-total-true"></a>`pandas.io.formats.style_render.TypedDict(total=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default

<a id="section-pandas-io-formats-style-render-import-optional-dependency"></a>

## [`pandas.io.formats.style_render.import_optional_dependency`](../../modules/pandas.io.formats.style_render.md#io-formats-style-render-import-optional-dependency)

- [ ] <a id="io-formats-style-render-import-optional-dependency-errors-ignore"></a>`pandas.io.formats.style_render.import_optional_dependency(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-formats-style-render-import-optional-dependency-errors-raise"></a>`pandas.io.formats.style_render.import_optional_dependency(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-formats-style-render-import-optional-dependency-errors-warn"></a>`pandas.io.formats.style_render.import_optional_dependency(errors='warn')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration

<a id="section-pandas-io-formats-style-render-is-list-like"></a>

## [`pandas.io.formats.style_render.is_list_like`](../../modules/pandas.io.formats.style_render.md#io-formats-style-render-is-list-like)

- [ ] <a id="io-formats-style-render-is-list-like-allow-sets-false"></a>`pandas.io.formats.style_render.is_list_like(allow_sets=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-style-render-is-list-like-allow-sets-true"></a>`pandas.io.formats.style_render.is_list_like(allow_sets=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-style-render-isna"></a>

## [`pandas.io.formats.style_render.isna`](../../modules/pandas.io.formats.style_render.md#io-formats-style-render-isna)

- [ ] <a id="io-formats-style-render-isna-obj-false"></a>`pandas.io.formats.style_render.isna(obj=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration
- [ ] <a id="io-formats-style-render-isna-obj-true"></a>`pandas.io.formats.style_render.isna(obj=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration

<a id="section-pandas-io-formats-xml-etreexmlformatter"></a>

## [`pandas.io.formats.xml.EtreeXMLFormatter`](../../modules/pandas.io.formats.xml.md#io-formats-xml-etreexmlformatter)

- [ ] <a id="io-formats-xml-etreexmlformatter-compression-bz2"></a>`pandas.io.formats.xml.EtreeXMLFormatter(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-xml-etreexmlformatter-compression-gzip"></a>`pandas.io.formats.xml.EtreeXMLFormatter(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-xml-etreexmlformatter-compression-infer"></a>`pandas.io.formats.xml.EtreeXMLFormatter(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-xml-etreexmlformatter-compression-tar"></a>`pandas.io.formats.xml.EtreeXMLFormatter(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-xml-etreexmlformatter-compression-xz"></a>`pandas.io.formats.xml.EtreeXMLFormatter(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-xml-etreexmlformatter-compression-zip"></a>`pandas.io.formats.xml.EtreeXMLFormatter(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-xml-etreexmlformatter-compression-zstd"></a>`pandas.io.formats.xml.EtreeXMLFormatter(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-xml-etreexmlformatter-index-false"></a>`pandas.io.formats.xml.EtreeXMLFormatter(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-formats-xml-etreexmlformatter-index-true"></a>`pandas.io.formats.xml.EtreeXMLFormatter(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-formats-xml-etreexmlformatter-pretty-print-false"></a>`pandas.io.formats.xml.EtreeXMLFormatter(pretty_print=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-xml-etreexmlformatter-pretty-print-true"></a>`pandas.io.formats.xml.EtreeXMLFormatter(pretty_print=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-xml-etreexmlformatter-xml-declaration-false"></a>`pandas.io.formats.xml.EtreeXMLFormatter(xml_declaration=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-xml-etreexmlformatter-xml-declaration-true"></a>`pandas.io.formats.xml.EtreeXMLFormatter(xml_declaration=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-xml-get-data-from-filepath"></a>

## [`pandas.io.formats.xml.get_data_from_filepath`](../../modules/pandas.io.formats.xml.md#io-formats-xml-get-data-from-filepath)

- [ ] <a id="io-formats-xml-get-data-from-filepath-compression-bz2"></a>`pandas.io.formats.xml.get_data_from_filepath(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-xml-get-data-from-filepath-compression-gzip"></a>`pandas.io.formats.xml.get_data_from_filepath(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-xml-get-data-from-filepath-compression-infer"></a>`pandas.io.formats.xml.get_data_from_filepath(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-xml-get-data-from-filepath-compression-tar"></a>`pandas.io.formats.xml.get_data_from_filepath(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-xml-get-data-from-filepath-compression-xz"></a>`pandas.io.formats.xml.get_data_from_filepath(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-xml-get-data-from-filepath-compression-zip"></a>`pandas.io.formats.xml.get_data_from_filepath(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-xml-get-data-from-filepath-compression-zstd"></a>`pandas.io.formats.xml.get_data_from_filepath(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation

<a id="section-pandas-io-formats-xml-get-handle"></a>

## [`pandas.io.formats.xml.get_handle`](../../modules/pandas.io.formats.xml.md#io-formats-xml-get-handle)

- [ ] <a id="io-formats-xml-get-handle-compression-bz2"></a>`pandas.io.formats.xml.get_handle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-formats-xml-get-handle-compression-gzip"></a>`pandas.io.formats.xml.get_handle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-formats-xml-get-handle-compression-infer"></a>`pandas.io.formats.xml.get_handle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-formats-xml-get-handle-compression-tar"></a>`pandas.io.formats.xml.get_handle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-formats-xml-get-handle-compression-xz"></a>`pandas.io.formats.xml.get_handle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-formats-xml-get-handle-compression-zip"></a>`pandas.io.formats.xml.get_handle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-formats-xml-get-handle-compression-zstd"></a>`pandas.io.formats.xml.get_handle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-formats-xml-get-handle-compression-none"></a>`pandas.io.formats.xml.get_handle(compression=None)` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-formats-xml-get-handle-is-text-false"></a>`pandas.io.formats.xml.get_handle(is_text=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-formats-xml-get-handle-is-text-true"></a>`pandas.io.formats.xml.get_handle(is_text=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-formats-xml-get-handle-memory-map-false"></a>`pandas.io.formats.xml.get_handle(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-formats-xml-get-handle-memory-map-true"></a>`pandas.io.formats.xml.get_handle(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-formats-xml-is-list-like"></a>

## [`pandas.io.formats.xml.is_list_like`](../../modules/pandas.io.formats.xml.md#io-formats-xml-is-list-like)

- [ ] <a id="io-formats-xml-is-list-like-allow-sets-false"></a>`pandas.io.formats.xml.is_list_like(allow_sets=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-xml-is-list-like-allow-sets-true"></a>`pandas.io.formats.xml.is_list_like(allow_sets=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-xml-isna"></a>

## [`pandas.io.formats.xml.isna`](../../modules/pandas.io.formats.xml.md#io-formats-xml-isna)

- [ ] <a id="io-formats-xml-isna-obj-false"></a>`pandas.io.formats.xml.isna(obj=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration
- [ ] <a id="io-formats-xml-isna-obj-true"></a>`pandas.io.formats.xml.isna(obj=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration

<a id="section-pandas-io-html-index"></a>

## [`pandas.io.html.Index`](../../modules/pandas.io.html.md#io-html-index)

- [ ] <a id="io-html-index-copy-false"></a>`pandas.io.html.Index(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-html-index-copy-none"></a>`pandas.io.html.Index(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-html-index-copy-true"></a>`pandas.io.html.Index(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-html-index-tupleize-cols-false"></a>`pandas.io.html.Index(tupleize_cols=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-html-index-tupleize-cols-true"></a>`pandas.io.html.Index(tupleize_cols=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-html-multiindex"></a>

## [`pandas.io.html.MultiIndex`](../../modules/pandas.io.html.md#io-html-multiindex)

- [ ] <a id="io-html-multiindex-copy-false"></a>`pandas.io.html.MultiIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-html-multiindex-copy-true"></a>`pandas.io.html.MultiIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-html-multiindex-verify-integrity-false"></a>`pandas.io.html.MultiIndex(verify_integrity=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-html-multiindex-verify-integrity-true"></a>`pandas.io.html.MultiIndex(verify_integrity=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-html-series"></a>

## [`pandas.io.html.Series`](../../modules/pandas.io.html.md#io-html-series)

- [ ] <a id="io-html-series-copy-false"></a>`pandas.io.html.Series(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-html-series-copy-none"></a>`pandas.io.html.Series(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-html-series-copy-true"></a>`pandas.io.html.Series(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-html-check-dtype-backend"></a>

## [`pandas.io.html.check_dtype_backend`](../../modules/pandas.io.html.md#io-html-check-dtype-backend)

- [ ] <a id="io-html-check-dtype-backend-dtype-backend-numpy-nullable"></a>`pandas.io.html.check_dtype_backend(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-html-check-dtype-backend-dtype-backend-pyarrow"></a>`pandas.io.html.check_dtype_backend(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation

<a id="section-pandas-io-html-get-handle"></a>

## [`pandas.io.html.get_handle`](../../modules/pandas.io.html.md#io-html-get-handle)

- [ ] <a id="io-html-get-handle-compression-bz2"></a>`pandas.io.html.get_handle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-html-get-handle-compression-gzip"></a>`pandas.io.html.get_handle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-html-get-handle-compression-infer"></a>`pandas.io.html.get_handle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-html-get-handle-compression-tar"></a>`pandas.io.html.get_handle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-html-get-handle-compression-xz"></a>`pandas.io.html.get_handle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-html-get-handle-compression-zip"></a>`pandas.io.html.get_handle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-html-get-handle-compression-zstd"></a>`pandas.io.html.get_handle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-html-get-handle-compression-none"></a>`pandas.io.html.get_handle(compression=None)` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-html-get-handle-is-text-false"></a>`pandas.io.html.get_handle(is_text=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-html-get-handle-is-text-true"></a>`pandas.io.html.get_handle(is_text=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-html-get-handle-memory-map-false"></a>`pandas.io.html.get_handle(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-html-get-handle-memory-map-true"></a>`pandas.io.html.get_handle(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-html-import-optional-dependency"></a>

## [`pandas.io.html.import_optional_dependency`](../../modules/pandas.io.html.md#io-html-import-optional-dependency)

- [ ] <a id="io-html-import-optional-dependency-errors-ignore"></a>`pandas.io.html.import_optional_dependency(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-html-import-optional-dependency-errors-raise"></a>`pandas.io.html.import_optional_dependency(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-html-import-optional-dependency-errors-warn"></a>`pandas.io.html.import_optional_dependency(errors='warn')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration

<a id="section-pandas-io-html-is-list-like"></a>

## [`pandas.io.html.is_list_like`](../../modules/pandas.io.html.md#io-html-is-list-like)

- [ ] <a id="io-html-is-list-like-allow-sets-false"></a>`pandas.io.html.is_list_like(allow_sets=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-html-is-list-like-allow-sets-true"></a>`pandas.io.html.is_list_like(allow_sets=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-html-isna"></a>

## [`pandas.io.html.isna`](../../modules/pandas.io.html.md#io-html-isna)

- [ ] <a id="io-html-isna-obj-false"></a>`pandas.io.html.isna(obj=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration
- [ ] <a id="io-html-isna-obj-true"></a>`pandas.io.html.isna(obj=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration

<a id="section-pandas-io-html-pprint-thing"></a>

## [`pandas.io.html.pprint_thing`](../../modules/pandas.io.html.md#io-html-pprint-thing)

- [ ] <a id="io-html-pprint-thing-default-escapes-false"></a>`pandas.io.html.pprint_thing(default_escapes=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-html-pprint-thing-default-escapes-true"></a>`pandas.io.html.pprint_thing(default_escapes=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-html-pprint-thing-quote-strings-false"></a>`pandas.io.html.pprint_thing(quote_strings=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-html-pprint-thing-quote-strings-true"></a>`pandas.io.html.pprint_thing(quote_strings=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-html-pprint-thing-use-display-precision-false"></a>`pandas.io.html.pprint_thing(use_display_precision=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-html-pprint-thing-use-display-precision-true"></a>`pandas.io.html.pprint_thing(use_display_precision=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-html-read-html"></a>

## [`pandas.io.html.read_html`](../../modules/pandas.io.html.md#io-html-read-html)

- [ ] <a id="io-html-read-html-displayed-only-false"></a>`pandas.io.html.read_html(displayed_only=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-html-read-html-displayed-only-true"></a>`pandas.io.html.read_html(displayed_only=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-html-read-html-dtype-backend-numpy-nullable"></a>`pandas.io.html.read_html(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-html-read-html-dtype-backend-pyarrow"></a>`pandas.io.html.read_html(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-html-read-html-extract-links-all"></a>`pandas.io.html.read_html(extract_links='all')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-html-read-html-extract-links-body"></a>`pandas.io.html.read_html(extract_links='body')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-html-read-html-extract-links-footer"></a>`pandas.io.html.read_html(extract_links='footer')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-html-read-html-extract-links-header"></a>`pandas.io.html.read_html(extract_links='header')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-html-read-html-extract-links-none"></a>`pandas.io.html.read_html(extract_links=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-html-read-html-flavor-bs4"></a>`pandas.io.html.read_html(flavor='bs4')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-html-read-html-flavor-html5lib"></a>`pandas.io.html.read_html(flavor='html5lib')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-html-read-html-flavor-lxml"></a>`pandas.io.html.read_html(flavor='lxml')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-html-read-html-flavor-none"></a>`pandas.io.html.read_html(flavor=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-html-read-html-keep-default-na-false"></a>`pandas.io.html.read_html(keep_default_na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-html-read-html-keep-default-na-true"></a>`pandas.io.html.read_html(keep_default_na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-html-read-html-parse-dates-false"></a>`pandas.io.html.read_html(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default
- [ ] <a id="io-html-read-html-parse-dates-true"></a>`pandas.io.html.read_html(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default

<a id="section-pandas-io-html-stringify-path"></a>

## [`pandas.io.html.stringify_path`](../../modules/pandas.io.html.md#io-html-stringify-path)

- [ ] <a id="io-html-stringify-path-convert-file-like-false"></a>`pandas.io.html.stringify_path(convert_file_like=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-html-stringify-path-convert-file-like-true"></a>`pandas.io.html.stringify_path(convert_file_like=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-iceberg-dataframe"></a>

## [`pandas.io.iceberg.DataFrame`](../../modules/pandas.io.iceberg.md#io-iceberg-dataframe)

- [ ] <a id="io-iceberg-dataframe-copy-false"></a>`pandas.io.iceberg.DataFrame(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-iceberg-dataframe-copy-none"></a>`pandas.io.iceberg.DataFrame(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-iceberg-dataframe-copy-true"></a>`pandas.io.iceberg.DataFrame(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-iceberg-arrow-table-to-pandas"></a>

## [`pandas.io.iceberg.arrow_table_to_pandas`](../../modules/pandas.io.iceberg.md#io-iceberg-arrow-table-to-pandas)

- [ ] <a id="io-iceberg-arrow-table-to-pandas-dtype-backend-numpy"></a>`pandas.io.iceberg.arrow_table_to_pandas(dtype_backend='numpy')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-iceberg-arrow-table-to-pandas-dtype-backend-numpy-nullable"></a>`pandas.io.iceberg.arrow_table_to_pandas(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-iceberg-arrow-table-to-pandas-dtype-backend-pyarrow"></a>`pandas.io.iceberg.arrow_table_to_pandas(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-iceberg-arrow-table-to-pandas-null-to-int64-false"></a>`pandas.io.iceberg.arrow_table_to_pandas(null_to_int64=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-iceberg-arrow-table-to-pandas-null-to-int64-true"></a>`pandas.io.iceberg.arrow_table_to_pandas(null_to_int64=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-iceberg-import-optional-dependency"></a>

## [`pandas.io.iceberg.import_optional_dependency`](../../modules/pandas.io.iceberg.md#io-iceberg-import-optional-dependency)

- [ ] <a id="io-iceberg-import-optional-dependency-errors-ignore"></a>`pandas.io.iceberg.import_optional_dependency(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-iceberg-import-optional-dependency-errors-raise"></a>`pandas.io.iceberg.import_optional_dependency(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-iceberg-import-optional-dependency-errors-warn"></a>`pandas.io.iceberg.import_optional_dependency(errors='warn')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration

<a id="section-pandas-io-iceberg-read-iceberg"></a>

## [`pandas.io.iceberg.read_iceberg`](../../modules/pandas.io.iceberg.md#io-iceberg-read-iceberg)

- [ ] <a id="io-iceberg-read-iceberg-case-sensitive-false"></a>`pandas.io.iceberg.read_iceberg(case_sensitive=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-iceberg-read-iceberg-case-sensitive-true"></a>`pandas.io.iceberg.read_iceberg(case_sensitive=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-iceberg-to-iceberg"></a>

## [`pandas.io.iceberg.to_iceberg`](../../modules/pandas.io.iceberg.md#io-iceberg-to-iceberg)

- [ ] <a id="io-iceberg-to-iceberg-append-false"></a>`pandas.io.iceberg.to_iceberg(append=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-iceberg-to-iceberg-append-true"></a>`pandas.io.iceberg.to_iceberg(append=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-orc-arrow-table-to-pandas"></a>

## [`pandas.io.orc.arrow_table_to_pandas`](../../modules/pandas.io.orc.md#io-orc-arrow-table-to-pandas)

- [ ] <a id="io-orc-arrow-table-to-pandas-dtype-backend-numpy"></a>`pandas.io.orc.arrow_table_to_pandas(dtype_backend='numpy')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-orc-arrow-table-to-pandas-dtype-backend-numpy-nullable"></a>`pandas.io.orc.arrow_table_to_pandas(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-orc-arrow-table-to-pandas-dtype-backend-pyarrow"></a>`pandas.io.orc.arrow_table_to_pandas(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-orc-arrow-table-to-pandas-null-to-int64-false"></a>`pandas.io.orc.arrow_table_to_pandas(null_to_int64=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-orc-arrow-table-to-pandas-null-to-int64-true"></a>`pandas.io.orc.arrow_table_to_pandas(null_to_int64=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-orc-check-dtype-backend"></a>

## [`pandas.io.orc.check_dtype_backend`](../../modules/pandas.io.orc.md#io-orc-check-dtype-backend)

- [ ] <a id="io-orc-check-dtype-backend-dtype-backend-numpy-nullable"></a>`pandas.io.orc.check_dtype_backend(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-orc-check-dtype-backend-dtype-backend-pyarrow"></a>`pandas.io.orc.check_dtype_backend(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation

<a id="section-pandas-io-orc-get-handle"></a>

## [`pandas.io.orc.get_handle`](../../modules/pandas.io.orc.md#io-orc-get-handle)

- [ ] <a id="io-orc-get-handle-compression-bz2"></a>`pandas.io.orc.get_handle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-orc-get-handle-compression-gzip"></a>`pandas.io.orc.get_handle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-orc-get-handle-compression-infer"></a>`pandas.io.orc.get_handle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-orc-get-handle-compression-tar"></a>`pandas.io.orc.get_handle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-orc-get-handle-compression-xz"></a>`pandas.io.orc.get_handle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-orc-get-handle-compression-zip"></a>`pandas.io.orc.get_handle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-orc-get-handle-compression-zstd"></a>`pandas.io.orc.get_handle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-orc-get-handle-compression-none"></a>`pandas.io.orc.get_handle(compression=None)` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-orc-get-handle-is-text-false"></a>`pandas.io.orc.get_handle(is_text=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-orc-get-handle-is-text-true"></a>`pandas.io.orc.get_handle(is_text=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-orc-get-handle-memory-map-false"></a>`pandas.io.orc.get_handle(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-orc-get-handle-memory-map-true"></a>`pandas.io.orc.get_handle(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-orc-import-optional-dependency"></a>

## [`pandas.io.orc.import_optional_dependency`](../../modules/pandas.io.orc.md#io-orc-import-optional-dependency)

- [ ] <a id="io-orc-import-optional-dependency-errors-ignore"></a>`pandas.io.orc.import_optional_dependency(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-orc-import-optional-dependency-errors-raise"></a>`pandas.io.orc.import_optional_dependency(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-orc-import-optional-dependency-errors-warn"></a>`pandas.io.orc.import_optional_dependency(errors='warn')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration

<a id="section-pandas-io-orc-read-orc"></a>

## [`pandas.io.orc.read_orc`](../../modules/pandas.io.orc.md#io-orc-read-orc)

- [ ] <a id="io-orc-read-orc-dtype-backend-numpy-nullable"></a>`pandas.io.orc.read_orc(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-orc-read-orc-dtype-backend-pyarrow"></a>`pandas.io.orc.read_orc(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation

<a id="section-pandas-io-orc-to-orc"></a>

## [`pandas.io.orc.to_orc`](../../modules/pandas.io.orc.md#io-orc-to-orc)

- [ ] <a id="io-orc-to-orc-engine-pyarrow"></a>`pandas.io.orc.to_orc(engine='pyarrow')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-orc-to-orc-index-false"></a>`pandas.io.orc.to_orc(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-orc-to-orc-index-none"></a>`pandas.io.orc.to_orc(index=None)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-orc-to-orc-index-true"></a>`pandas.io.orc.to_orc(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation

<a id="section-pandas-io-parquet-dataframe"></a>

## [`pandas.io.parquet.DataFrame`](../../modules/pandas.io.parquet.md#io-parquet-dataframe)

- [ ] <a id="io-parquet-dataframe-copy-false"></a>`pandas.io.parquet.DataFrame(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-parquet-dataframe-copy-none"></a>`pandas.io.parquet.DataFrame(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-parquet-dataframe-copy-true"></a>`pandas.io.parquet.DataFrame(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-parquet-iohandles"></a>

## [`pandas.io.parquet.IOHandles`](../../modules/pandas.io.parquet.md#io-parquet-iohandles)

- [ ] <a id="io-parquet-iohandles-is-wrapped-false"></a>`pandas.io.parquet.IOHandles(is_wrapped=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parquet-iohandles-is-wrapped-true"></a>`pandas.io.parquet.IOHandles(is_wrapped=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-parquet-arrow-table-to-pandas"></a>

## [`pandas.io.parquet.arrow_table_to_pandas`](../../modules/pandas.io.parquet.md#io-parquet-arrow-table-to-pandas)

- [ ] <a id="io-parquet-arrow-table-to-pandas-dtype-backend-numpy"></a>`pandas.io.parquet.arrow_table_to_pandas(dtype_backend='numpy')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-parquet-arrow-table-to-pandas-dtype-backend-numpy-nullable"></a>`pandas.io.parquet.arrow_table_to_pandas(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-parquet-arrow-table-to-pandas-dtype-backend-pyarrow"></a>`pandas.io.parquet.arrow_table_to_pandas(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-parquet-arrow-table-to-pandas-null-to-int64-false"></a>`pandas.io.parquet.arrow_table_to_pandas(null_to_int64=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parquet-arrow-table-to-pandas-null-to-int64-true"></a>`pandas.io.parquet.arrow_table_to_pandas(null_to_int64=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-parquet-catch-warnings"></a>

## [`pandas.io.parquet.catch_warnings`](../../modules/pandas.io.parquet.md#io-parquet-catch-warnings)

- [ ] <a id="io-parquet-catch-warnings-append-false"></a>`pandas.io.parquet.catch_warnings(append=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default
- [ ] <a id="io-parquet-catch-warnings-append-true"></a>`pandas.io.parquet.catch_warnings(append=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default
- [ ] <a id="io-parquet-catch-warnings-record-false"></a>`pandas.io.parquet.catch_warnings(record=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default
- [ ] <a id="io-parquet-catch-warnings-record-true"></a>`pandas.io.parquet.catch_warnings(record=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default

<a id="section-pandas-io-parquet-check-dtype-backend"></a>

## [`pandas.io.parquet.check_dtype_backend`](../../modules/pandas.io.parquet.md#io-parquet-check-dtype-backend)

- [ ] <a id="io-parquet-check-dtype-backend-dtype-backend-numpy-nullable"></a>`pandas.io.parquet.check_dtype_backend(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-parquet-check-dtype-backend-dtype-backend-pyarrow"></a>`pandas.io.parquet.check_dtype_backend(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation

<a id="section-pandas-io-parquet-filterwarnings"></a>

## [`pandas.io.parquet.filterwarnings`](../../modules/pandas.io.parquet.md#io-parquet-filterwarnings)

- [ ] <a id="io-parquet-filterwarnings-append-false"></a>`pandas.io.parquet.filterwarnings(append=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default
- [ ] <a id="io-parquet-filterwarnings-append-true"></a>`pandas.io.parquet.filterwarnings(append=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default

<a id="section-pandas-io-parquet-get-handle"></a>

## [`pandas.io.parquet.get_handle`](../../modules/pandas.io.parquet.md#io-parquet-get-handle)

- [ ] <a id="io-parquet-get-handle-compression-bz2"></a>`pandas.io.parquet.get_handle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-parquet-get-handle-compression-gzip"></a>`pandas.io.parquet.get_handle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-parquet-get-handle-compression-infer"></a>`pandas.io.parquet.get_handle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-parquet-get-handle-compression-tar"></a>`pandas.io.parquet.get_handle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-parquet-get-handle-compression-xz"></a>`pandas.io.parquet.get_handle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-parquet-get-handle-compression-zip"></a>`pandas.io.parquet.get_handle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-parquet-get-handle-compression-zstd"></a>`pandas.io.parquet.get_handle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-parquet-get-handle-compression-none"></a>`pandas.io.parquet.get_handle(compression=None)` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parquet-get-handle-is-text-false"></a>`pandas.io.parquet.get_handle(is_text=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-parquet-get-handle-is-text-true"></a>`pandas.io.parquet.get_handle(is_text=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-parquet-get-handle-memory-map-false"></a>`pandas.io.parquet.get_handle(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-parquet-get-handle-memory-map-true"></a>`pandas.io.parquet.get_handle(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-parquet-import-optional-dependency"></a>

## [`pandas.io.parquet.import_optional_dependency`](../../modules/pandas.io.parquet.md#io-parquet-import-optional-dependency)

- [ ] <a id="io-parquet-import-optional-dependency-errors-ignore"></a>`pandas.io.parquet.import_optional_dependency(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-parquet-import-optional-dependency-errors-raise"></a>`pandas.io.parquet.import_optional_dependency(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-parquet-import-optional-dependency-errors-warn"></a>`pandas.io.parquet.import_optional_dependency(errors='warn')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration

<a id="section-pandas-io-parquet-read-parquet"></a>

## [`pandas.io.parquet.read_parquet`](../../modules/pandas.io.parquet.md#io-parquet-read-parquet)

- [ ] <a id="io-parquet-read-parquet-dtype-backend-numpy-nullable"></a>`pandas.io.parquet.read_parquet(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-parquet-read-parquet-dtype-backend-pyarrow"></a>`pandas.io.parquet.read_parquet(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation

<a id="section-pandas-io-parquet-stringify-path"></a>

## [`pandas.io.parquet.stringify_path`](../../modules/pandas.io.parquet.md#io-parquet-stringify-path)

- [ ] <a id="io-parquet-stringify-path-convert-file-like-false"></a>`pandas.io.parquet.stringify_path(convert_file_like=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-parquet-stringify-path-convert-file-like-true"></a>`pandas.io.parquet.stringify_path(convert_file_like=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-parquet-to-parquet"></a>

## [`pandas.io.parquet.to_parquet`](../../modules/pandas.io.parquet.md#io-parquet-to-parquet)

- [ ] <a id="io-parquet-to-parquet-compression-brotli"></a>`pandas.io.parquet.to_parquet(compression='brotli')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parquet-to-parquet-compression-gzip"></a>`pandas.io.parquet.to_parquet(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parquet-to-parquet-compression-lz4"></a>`pandas.io.parquet.to_parquet(compression='lz4')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parquet-to-parquet-compression-snappy"></a>`pandas.io.parquet.to_parquet(compression='snappy')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parquet-to-parquet-compression-zstd"></a>`pandas.io.parquet.to_parquet(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parquet-to-parquet-index-false"></a>`pandas.io.parquet.to_parquet(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parquet-to-parquet-index-none"></a>`pandas.io.parquet.to_parquet(index=None)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parquet-to-parquet-index-true"></a>`pandas.io.parquet.to_parquet(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation

<a id="section-pandas-io-parsers-arrow-parser-wrapper-categoricaldtype"></a>

## [`pandas.io.parsers.arrow_parser_wrapper.CategoricalDtype`](../../modules/pandas.io.parsers.arrow_parser_wrapper.md#io-parsers-arrow-parser-wrapper-categoricaldtype)

- [ ] <a id="io-parsers-arrow-parser-wrapper-categoricaldtype-ordered-false"></a>`pandas.io.parsers.arrow_parser_wrapper.CategoricalDtype(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-arrow-parser-wrapper-categoricaldtype-ordered-true"></a>`pandas.io.parsers.arrow_parser_wrapper.CategoricalDtype(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-parsers-arrow-parser-wrapper-arrow-table-to-pandas"></a>

## [`pandas.io.parsers.arrow_parser_wrapper.arrow_table_to_pandas`](../../modules/pandas.io.parsers.arrow_parser_wrapper.md#io-parsers-arrow-parser-wrapper-arrow-table-to-pandas)

- [ ] <a id="io-parsers-arrow-parser-wrapper-arrow-table-to-pandas-dtype-backend-numpy"></a>`pandas.io.parsers.arrow_parser_wrapper.arrow_table_to_pandas(dtype_backend='numpy')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-parsers-arrow-parser-wrapper-arrow-table-to-pandas-dtype-backend-numpy-nullable"></a>`pandas.io.parsers.arrow_parser_wrapper.arrow_table_to_pandas(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-parsers-arrow-parser-wrapper-arrow-table-to-pandas-dtype-backend-pyarrow"></a>`pandas.io.parsers.arrow_parser_wrapper.arrow_table_to_pandas(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-parsers-arrow-parser-wrapper-arrow-table-to-pandas-null-to-int64-false"></a>`pandas.io.parsers.arrow_parser_wrapper.arrow_table_to_pandas(null_to_int64=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-arrow-parser-wrapper-arrow-table-to-pandas-null-to-int64-true"></a>`pandas.io.parsers.arrow_parser_wrapper.arrow_table_to_pandas(null_to_int64=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-parsers-arrow-parser-wrapper-date-converter"></a>

## [`pandas.io.parsers.arrow_parser_wrapper.date_converter`](../../modules/pandas.io.parsers.arrow_parser_wrapper.md#io-parsers-arrow-parser-wrapper-date-converter)

- [ ] <a id="io-parsers-arrow-parser-wrapper-date-converter-cache-dates-false"></a>`pandas.io.parsers.arrow_parser_wrapper.date_converter(cache_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-arrow-parser-wrapper-date-converter-cache-dates-true"></a>`pandas.io.parsers.arrow_parser_wrapper.date_converter(cache_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-arrow-parser-wrapper-date-converter-dayfirst-false"></a>`pandas.io.parsers.arrow_parser_wrapper.date_converter(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default
- [ ] <a id="io-parsers-arrow-parser-wrapper-date-converter-dayfirst-true"></a>`pandas.io.parsers.arrow_parser_wrapper.date_converter(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default

<a id="section-pandas-io-parsers-arrow-parser-wrapper-import-optional-dependency"></a>

## [`pandas.io.parsers.arrow_parser_wrapper.import_optional_dependency`](../../modules/pandas.io.parsers.arrow_parser_wrapper.md#io-parsers-arrow-parser-wrapper-import-optional-dependency)

- [ ] <a id="io-parsers-arrow-parser-wrapper-import-optional-dependency-errors-ignore"></a>`pandas.io.parsers.arrow_parser_wrapper.import_optional_dependency(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-parsers-arrow-parser-wrapper-import-optional-dependency-errors-raise"></a>`pandas.io.parsers.arrow_parser_wrapper.import_optional_dependency(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-parsers-arrow-parser-wrapper-import-optional-dependency-errors-warn"></a>`pandas.io.parsers.arrow_parser_wrapper.import_optional_dependency(errors='warn')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration

<a id="section-pandas-io-parsers-base-parser-basemaskedarray"></a>

## [`pandas.io.parsers.base_parser.BaseMaskedArray`](../../modules/pandas.io.parsers.base_parser.md#io-parsers-base-parser-basemaskedarray)

- [ ] <a id="io-parsers-base-parser-basemaskedarray-copy-false"></a>`pandas.io.parsers.base_parser.BaseMaskedArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-parsers-base-parser-basemaskedarray-copy-true"></a>`pandas.io.parsers.base_parser.BaseMaskedArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-parsers-base-parser-booleanarray"></a>

## [`pandas.io.parsers.base_parser.BooleanArray`](../../modules/pandas.io.parsers.base_parser.md#io-parsers-base-parser-booleanarray)

- [ ] <a id="io-parsers-base-parser-booleanarray-copy-false"></a>`pandas.io.parsers.base_parser.BooleanArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-parsers-base-parser-booleanarray-copy-true"></a>`pandas.io.parsers.base_parser.BooleanArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-parsers-base-parser-dataframe"></a>

## [`pandas.io.parsers.base_parser.DataFrame`](../../modules/pandas.io.parsers.base_parser.md#io-parsers-base-parser-dataframe)

- [ ] <a id="io-parsers-base-parser-dataframe-copy-false"></a>`pandas.io.parsers.base_parser.DataFrame(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-parsers-base-parser-dataframe-copy-none"></a>`pandas.io.parsers.base_parser.DataFrame(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-parsers-base-parser-dataframe-copy-true"></a>`pandas.io.parsers.base_parser.DataFrame(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-parsers-base-parser-datetimeindex"></a>

## [`pandas.io.parsers.base_parser.DatetimeIndex`](../../modules/pandas.io.parsers.base_parser.md#io-parsers-base-parser-datetimeindex)

- [ ] <a id="io-parsers-base-parser-datetimeindex-ambiguous-nat"></a>`pandas.io.parsers.base_parser.DatetimeIndex(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-parsers-base-parser-datetimeindex-ambiguous-infer"></a>`pandas.io.parsers.base_parser.DatetimeIndex(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-parsers-base-parser-datetimeindex-ambiguous-raise"></a>`pandas.io.parsers.base_parser.DatetimeIndex(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-parsers-base-parser-datetimeindex-ambiguous-false"></a>`pandas.io.parsers.base_parser.DatetimeIndex(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-parsers-base-parser-datetimeindex-ambiguous-true"></a>`pandas.io.parsers.base_parser.DatetimeIndex(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-parsers-base-parser-datetimeindex-copy-false"></a>`pandas.io.parsers.base_parser.DatetimeIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-parsers-base-parser-datetimeindex-copy-none"></a>`pandas.io.parsers.base_parser.DatetimeIndex(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-parsers-base-parser-datetimeindex-copy-true"></a>`pandas.io.parsers.base_parser.DatetimeIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-parsers-base-parser-datetimeindex-dayfirst-false"></a>`pandas.io.parsers.base_parser.DatetimeIndex(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-parsers-base-parser-datetimeindex-dayfirst-true"></a>`pandas.io.parsers.base_parser.DatetimeIndex(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-parsers-base-parser-datetimeindex-yearfirst-false"></a>`pandas.io.parsers.base_parser.DatetimeIndex(yearfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-parsers-base-parser-datetimeindex-yearfirst-true"></a>`pandas.io.parsers.base_parser.DatetimeIndex(yearfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation

<a id="section-pandas-io-parsers-base-parser-floatingarray"></a>

## [`pandas.io.parsers.base_parser.FloatingArray`](../../modules/pandas.io.parsers.base_parser.md#io-parsers-base-parser-floatingarray)

- [ ] <a id="io-parsers-base-parser-floatingarray-copy-false"></a>`pandas.io.parsers.base_parser.FloatingArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-parsers-base-parser-floatingarray-copy-true"></a>`pandas.io.parsers.base_parser.FloatingArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-parsers-base-parser-index"></a>

## [`pandas.io.parsers.base_parser.Index`](../../modules/pandas.io.parsers.base_parser.md#io-parsers-base-parser-index)

- [ ] <a id="io-parsers-base-parser-index-copy-false"></a>`pandas.io.parsers.base_parser.Index(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-parsers-base-parser-index-copy-none"></a>`pandas.io.parsers.base_parser.Index(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-parsers-base-parser-index-copy-true"></a>`pandas.io.parsers.base_parser.Index(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-parsers-base-parser-index-tupleize-cols-false"></a>`pandas.io.parsers.base_parser.Index(tupleize_cols=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-base-parser-index-tupleize-cols-true"></a>`pandas.io.parsers.base_parser.Index(tupleize_cols=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-parsers-base-parser-integerarray"></a>

## [`pandas.io.parsers.base_parser.IntegerArray`](../../modules/pandas.io.parsers.base_parser.md#io-parsers-base-parser-integerarray)

- [ ] <a id="io-parsers-base-parser-integerarray-copy-false"></a>`pandas.io.parsers.base_parser.IntegerArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-parsers-base-parser-integerarray-copy-true"></a>`pandas.io.parsers.base_parser.IntegerArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-parsers-base-parser-multiindex"></a>

## [`pandas.io.parsers.base_parser.MultiIndex`](../../modules/pandas.io.parsers.base_parser.md#io-parsers-base-parser-multiindex)

- [ ] <a id="io-parsers-base-parser-multiindex-copy-false"></a>`pandas.io.parsers.base_parser.MultiIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-parsers-base-parser-multiindex-copy-true"></a>`pandas.io.parsers.base_parser.MultiIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-parsers-base-parser-multiindex-verify-integrity-false"></a>`pandas.io.parsers.base_parser.MultiIndex(verify_integrity=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-base-parser-multiindex-verify-integrity-true"></a>`pandas.io.parsers.base_parser.MultiIndex(verify_integrity=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-parsers-base-parser-series"></a>

## [`pandas.io.parsers.base_parser.Series`](../../modules/pandas.io.parsers.base_parser.md#io-parsers-base-parser-series)

- [ ] <a id="io-parsers-base-parser-series-copy-false"></a>`pandas.io.parsers.base_parser.Series(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-parsers-base-parser-series-copy-none"></a>`pandas.io.parsers.base_parser.Series(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-parsers-base-parser-series-copy-true"></a>`pandas.io.parsers.base_parser.Series(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-parsers-base-parser-date-converter"></a>

## [`pandas.io.parsers.base_parser.date_converter`](../../modules/pandas.io.parsers.base_parser.md#io-parsers-base-parser-date-converter)

- [ ] <a id="io-parsers-base-parser-date-converter-cache-dates-false"></a>`pandas.io.parsers.base_parser.date_converter(cache_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-base-parser-date-converter-cache-dates-true"></a>`pandas.io.parsers.base_parser.date_converter(cache_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-base-parser-date-converter-dayfirst-false"></a>`pandas.io.parsers.base_parser.date_converter(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default
- [ ] <a id="io-parsers-base-parser-date-converter-dayfirst-true"></a>`pandas.io.parsers.base_parser.date_converter(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default

<a id="section-pandas-io-parsers-base-parser-get-na-values"></a>

## [`pandas.io.parsers.base_parser.get_na_values`](../../modules/pandas.io.parsers.base_parser.md#io-parsers-base-parser-get-na-values)

- [ ] <a id="io-parsers-base-parser-get-na-values-keep-default-na-false"></a>`pandas.io.parsers.base_parser.get_na_values(keep_default_na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-base-parser-get-na-values-keep-default-na-true"></a>`pandas.io.parsers.base_parser.get_na_values(keep_default_na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-io-parsers-base-parser-import-optional-dependency"></a>

## [`pandas.io.parsers.base_parser.import_optional_dependency`](../../modules/pandas.io.parsers.base_parser.md#io-parsers-base-parser-import-optional-dependency)

- [ ] <a id="io-parsers-base-parser-import-optional-dependency-errors-ignore"></a>`pandas.io.parsers.base_parser.import_optional_dependency(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-parsers-base-parser-import-optional-dependency-errors-raise"></a>`pandas.io.parsers.base_parser.import_optional_dependency(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-parsers-base-parser-import-optional-dependency-errors-warn"></a>`pandas.io.parsers.base_parser.import_optional_dependency(errors='warn')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration

<a id="section-pandas-io-parsers-base-parser-is-list-like"></a>

## [`pandas.io.parsers.base_parser.is_list_like`](../../modules/pandas.io.parsers.base_parser.md#io-parsers-base-parser-is-list-like)

- [ ] <a id="io-parsers-base-parser-is-list-like-allow-sets-false"></a>`pandas.io.parsers.base_parser.is_list_like(allow_sets=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-base-parser-is-list-like-allow-sets-true"></a>`pandas.io.parsers.base_parser.is_list_like(allow_sets=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-parsers-base-parser-is-potential-multi-index"></a>

## [`pandas.io.parsers.base_parser.is_potential_multi_index`](../../modules/pandas.io.parsers.base_parser.md#io-parsers-base-parser-is-potential-multi-index)

- [ ] <a id="io-parsers-base-parser-is-potential-multi-index-index-col-false"></a>`pandas.io.parsers.base_parser.is_potential_multi_index(index_col=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-base-parser-is-potential-multi-index-index-col-none"></a>`pandas.io.parsers.base_parser.is_potential_multi_index(index_col=None)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-base-parser-is-potential-multi-index-index-col-true"></a>`pandas.io.parsers.base_parser.is_potential_multi_index(index_col=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation

<a id="section-pandas-io-parsers-base-parser-isna"></a>

## [`pandas.io.parsers.base_parser.isna`](../../modules/pandas.io.parsers.base_parser.md#io-parsers-base-parser-isna)

- [ ] <a id="io-parsers-base-parser-isna-obj-false"></a>`pandas.io.parsers.base_parser.isna(obj=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration
- [ ] <a id="io-parsers-base-parser-isna-obj-true"></a>`pandas.io.parsers.base_parser.isna(obj=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration

<a id="section-pandas-io-parsers-base-parser-validate-parse-dates-presence"></a>

## [`pandas.io.parsers.base_parser.validate_parse_dates_presence`](../../modules/pandas.io.parsers.base_parser.md#io-parsers-base-parser-validate-parse-dates-presence)

- [ ] <a id="io-parsers-base-parser-validate-parse-dates-presence-parse-dates-false"></a>`pandas.io.parsers.base_parser.validate_parse_dates_presence(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-parsers-base-parser-validate-parse-dates-presence-parse-dates-true"></a>`pandas.io.parsers.base_parser.validate_parse_dates_presence(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation

<a id="section-pandas-io-parsers-c-parser-wrapper-categoricaldtype"></a>

## [`pandas.io.parsers.c_parser_wrapper.CategoricalDtype`](../../modules/pandas.io.parsers.c_parser_wrapper.md#io-parsers-c-parser-wrapper-categoricaldtype)

- [ ] <a id="io-parsers-c-parser-wrapper-categoricaldtype-ordered-false"></a>`pandas.io.parsers.c_parser_wrapper.CategoricalDtype(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-c-parser-wrapper-categoricaldtype-ordered-true"></a>`pandas.io.parsers.c_parser_wrapper.CategoricalDtype(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-parsers-c-parser-wrapper-concat-compat"></a>

## [`pandas.io.parsers.c_parser_wrapper.concat_compat`](../../modules/pandas.io.parsers.c_parser_wrapper.md#io-parsers-c-parser-wrapper-concat-compat)

- [ ] <a id="io-parsers-c-parser-wrapper-concat-compat-ea-compat-axis-false"></a>`pandas.io.parsers.c_parser_wrapper.concat_compat(ea_compat_axis=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-c-parser-wrapper-concat-compat-ea-compat-axis-true"></a>`pandas.io.parsers.c_parser_wrapper.concat_compat(ea_compat_axis=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-c-parser-wrapper-concat-compat-union-categories-false"></a>`pandas.io.parsers.c_parser_wrapper.concat_compat(union_categories=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-c-parser-wrapper-concat-compat-union-categories-true"></a>`pandas.io.parsers.c_parser_wrapper.concat_compat(union_categories=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-parsers-c-parser-wrapper-date-converter"></a>

## [`pandas.io.parsers.c_parser_wrapper.date_converter`](../../modules/pandas.io.parsers.c_parser_wrapper.md#io-parsers-c-parser-wrapper-date-converter)

- [ ] <a id="io-parsers-c-parser-wrapper-date-converter-cache-dates-false"></a>`pandas.io.parsers.c_parser_wrapper.date_converter(cache_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-c-parser-wrapper-date-converter-cache-dates-true"></a>`pandas.io.parsers.c_parser_wrapper.date_converter(cache_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-c-parser-wrapper-date-converter-dayfirst-false"></a>`pandas.io.parsers.c_parser_wrapper.date_converter(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default
- [ ] <a id="io-parsers-c-parser-wrapper-date-converter-dayfirst-true"></a>`pandas.io.parsers.c_parser_wrapper.date_converter(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default

<a id="section-pandas-io-parsers-c-parser-wrapper-dedup-names"></a>

## [`pandas.io.parsers.c_parser_wrapper.dedup_names`](../../modules/pandas.io.parsers.c_parser_wrapper.md#io-parsers-c-parser-wrapper-dedup-names)

- [ ] <a id="io-parsers-c-parser-wrapper-dedup-names-is-potential-multiindex-false"></a>`pandas.io.parsers.c_parser_wrapper.dedup_names(is_potential_multiindex=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-c-parser-wrapper-dedup-names-is-potential-multiindex-true"></a>`pandas.io.parsers.c_parser_wrapper.dedup_names(is_potential_multiindex=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-io-parsers-c-parser-wrapper-import-optional-dependency"></a>

## [`pandas.io.parsers.c_parser_wrapper.import_optional_dependency`](../../modules/pandas.io.parsers.c_parser_wrapper.md#io-parsers-c-parser-wrapper-import-optional-dependency)

- [ ] <a id="io-parsers-c-parser-wrapper-import-optional-dependency-errors-ignore"></a>`pandas.io.parsers.c_parser_wrapper.import_optional_dependency(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-parsers-c-parser-wrapper-import-optional-dependency-errors-raise"></a>`pandas.io.parsers.c_parser_wrapper.import_optional_dependency(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-parsers-c-parser-wrapper-import-optional-dependency-errors-warn"></a>`pandas.io.parsers.c_parser_wrapper.import_optional_dependency(errors='warn')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration

<a id="section-pandas-io-parsers-c-parser-wrapper-is-potential-multi-index"></a>

## [`pandas.io.parsers.c_parser_wrapper.is_potential_multi_index`](../../modules/pandas.io.parsers.c_parser_wrapper.md#io-parsers-c-parser-wrapper-is-potential-multi-index)

- [ ] <a id="io-parsers-c-parser-wrapper-is-potential-multi-index-index-col-false"></a>`pandas.io.parsers.c_parser_wrapper.is_potential_multi_index(index_col=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-c-parser-wrapper-is-potential-multi-index-index-col-none"></a>`pandas.io.parsers.c_parser_wrapper.is_potential_multi_index(index_col=None)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-c-parser-wrapper-is-potential-multi-index-index-col-true"></a>`pandas.io.parsers.c_parser_wrapper.is_potential_multi_index(index_col=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation

<a id="section-pandas-io-parsers-c-parser-wrapper-union-categoricals"></a>

## [`pandas.io.parsers.c_parser_wrapper.union_categoricals`](../../modules/pandas.io.parsers.c_parser_wrapper.md#io-parsers-c-parser-wrapper-union-categoricals)

- [ ] <a id="io-parsers-c-parser-wrapper-union-categoricals-ignore-order-false"></a>`pandas.io.parsers.c_parser_wrapper.union_categoricals(ignore_order=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-c-parser-wrapper-union-categoricals-ignore-order-true"></a>`pandas.io.parsers.c_parser_wrapper.union_categoricals(ignore_order=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-c-parser-wrapper-union-categoricals-sort-categories-false"></a>`pandas.io.parsers.c_parser_wrapper.union_categoricals(sort_categories=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-c-parser-wrapper-union-categoricals-sort-categories-true"></a>`pandas.io.parsers.c_parser_wrapper.union_categoricals(sort_categories=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-parsers-c-parser-wrapper-validate-parse-dates-presence"></a>

## [`pandas.io.parsers.c_parser_wrapper.validate_parse_dates_presence`](../../modules/pandas.io.parsers.c_parser_wrapper.md#io-parsers-c-parser-wrapper-validate-parse-dates-presence)

- [ ] <a id="io-parsers-c-parser-wrapper-validate-parse-dates-presence-parse-dates-false"></a>`pandas.io.parsers.c_parser_wrapper.validate_parse_dates_presence(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-parsers-c-parser-wrapper-validate-parse-dates-presence-parse-dates-true"></a>`pandas.io.parsers.c_parser_wrapper.validate_parse_dates_presence(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation

<a id="section-pandas-io-parsers-python-parser-categorical"></a>

## [`pandas.io.parsers.python_parser.Categorical`](../../modules/pandas.io.parsers.python_parser.md#io-parsers-python-parser-categorical)

- [ ] <a id="io-parsers-python-parser-categorical-copy-false"></a>`pandas.io.parsers.python_parser.Categorical(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-parsers-python-parser-categorical-copy-true"></a>`pandas.io.parsers.python_parser.Categorical(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-parsers-python-parser-categoricaldtype"></a>

## [`pandas.io.parsers.python_parser.CategoricalDtype`](../../modules/pandas.io.parsers.python_parser.md#io-parsers-python-parser-categoricaldtype)

- [ ] <a id="io-parsers-python-parser-categoricaldtype-ordered-false"></a>`pandas.io.parsers.python_parser.CategoricalDtype(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-python-parser-categoricaldtype-ordered-true"></a>`pandas.io.parsers.python_parser.CategoricalDtype(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-parsers-python-parser-fixedwidthreader"></a>

## [`pandas.io.parsers.python_parser.FixedWidthReader`](../../modules/pandas.io.parsers.python_parser.md#io-parsers-python-parser-fixedwidthreader)

- [ ] <a id="io-parsers-python-parser-fixedwidthreader-colspecs-infer"></a>`pandas.io.parsers.python_parser.FixedWidthReader(colspecs='infer')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-io-parsers-python-parser-index"></a>

## [`pandas.io.parsers.python_parser.Index`](../../modules/pandas.io.parsers.python_parser.md#io-parsers-python-parser-index)

- [ ] <a id="io-parsers-python-parser-index-copy-false"></a>`pandas.io.parsers.python_parser.Index(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-parsers-python-parser-index-copy-none"></a>`pandas.io.parsers.python_parser.Index(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-parsers-python-parser-index-copy-true"></a>`pandas.io.parsers.python_parser.Index(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-parsers-python-parser-index-tupleize-cols-false"></a>`pandas.io.parsers.python_parser.Index(tupleize_cols=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-python-parser-index-tupleize-cols-true"></a>`pandas.io.parsers.python_parser.Index(tupleize_cols=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-parsers-python-parser-astype-array"></a>

## [`pandas.io.parsers.python_parser.astype_array`](../../modules/pandas.io.parsers.python_parser.md#io-parsers-python-parser-astype-array)

- [ ] <a id="io-parsers-python-parser-astype-array-copy-false"></a>`pandas.io.parsers.python_parser.astype_array(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-parsers-python-parser-astype-array-copy-true"></a>`pandas.io.parsers.python_parser.astype_array(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-parsers-python-parser-dedup-names"></a>

## [`pandas.io.parsers.python_parser.dedup_names`](../../modules/pandas.io.parsers.python_parser.md#io-parsers-python-parser-dedup-names)

- [ ] <a id="io-parsers-python-parser-dedup-names-is-potential-multiindex-false"></a>`pandas.io.parsers.python_parser.dedup_names(is_potential_multiindex=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-python-parser-dedup-names-is-potential-multiindex-true"></a>`pandas.io.parsers.python_parser.dedup_names(is_potential_multiindex=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-io-parsers-python-parser-get-na-values"></a>

## [`pandas.io.parsers.python_parser.get_na_values`](../../modules/pandas.io.parsers.python_parser.md#io-parsers-python-parser-get-na-values)

- [ ] <a id="io-parsers-python-parser-get-na-values-keep-default-na-false"></a>`pandas.io.parsers.python_parser.get_na_values(keep_default_na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-python-parser-get-na-values-keep-default-na-true"></a>`pandas.io.parsers.python_parser.get_na_values(keep_default_na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-io-parsers-python-parser-is-potential-multi-index"></a>

## [`pandas.io.parsers.python_parser.is_potential_multi_index`](../../modules/pandas.io.parsers.python_parser.md#io-parsers-python-parser-is-potential-multi-index)

- [ ] <a id="io-parsers-python-parser-is-potential-multi-index-index-col-false"></a>`pandas.io.parsers.python_parser.is_potential_multi_index(index_col=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-python-parser-is-potential-multi-index-index-col-none"></a>`pandas.io.parsers.python_parser.is_potential_multi_index(index_col=None)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-python-parser-is-potential-multi-index-index-col-true"></a>`pandas.io.parsers.python_parser.is_potential_multi_index(index_col=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation

<a id="section-pandas-io-parsers-python-parser-validate-parse-dates-presence"></a>

## [`pandas.io.parsers.python_parser.validate_parse_dates_presence`](../../modules/pandas.io.parsers.python_parser.md#io-parsers-python-parser-validate-parse-dates-presence)

- [ ] <a id="io-parsers-python-parser-validate-parse-dates-presence-parse-dates-false"></a>`pandas.io.parsers.python_parser.validate_parse_dates_presence(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-parsers-python-parser-validate-parse-dates-presence-parse-dates-true"></a>`pandas.io.parsers.python_parser.validate_parse_dates_presence(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation

<a id="section-pandas-io-parsers-readers-blockmanager"></a>

## [`pandas.io.parsers.readers.BlockManager`](../../modules/pandas.io.parsers.readers.md#io-parsers-readers-blockmanager)

- [ ] <a id="io-parsers-readers-blockmanager-verify-integrity-false"></a>`pandas.io.parsers.readers.BlockManager(verify_integrity=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-blockmanager-verify-integrity-true"></a>`pandas.io.parsers.readers.BlockManager(verify_integrity=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-parsers-readers-dataframe"></a>

## [`pandas.io.parsers.readers.DataFrame`](../../modules/pandas.io.parsers.readers.md#io-parsers-readers-dataframe)

- [ ] <a id="io-parsers-readers-dataframe-copy-false"></a>`pandas.io.parsers.readers.DataFrame(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-parsers-readers-dataframe-copy-none"></a>`pandas.io.parsers.readers.DataFrame(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-parsers-readers-dataframe-copy-true"></a>`pandas.io.parsers.readers.DataFrame(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-parsers-readers-datetimearray"></a>

## [`pandas.io.parsers.readers.DatetimeArray`](../../modules/pandas.io.parsers.readers.md#io-parsers-readers-datetimearray)

- [ ] <a id="io-parsers-readers-datetimearray-copy-false"></a>`pandas.io.parsers.readers.DatetimeArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-parsers-readers-datetimearray-copy-true"></a>`pandas.io.parsers.readers.DatetimeArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-parsers-readers-iohandles"></a>

## [`pandas.io.parsers.readers.IOHandles`](../../modules/pandas.io.parsers.readers.md#io-parsers-readers-iohandles)

- [ ] <a id="io-parsers-readers-iohandles-is-wrapped-false"></a>`pandas.io.parsers.readers.IOHandles(is_wrapped=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-iohandles-is-wrapped-true"></a>`pandas.io.parsers.readers.IOHandles(is_wrapped=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-parsers-readers-multiindex"></a>

## [`pandas.io.parsers.readers.MultiIndex`](../../modules/pandas.io.parsers.readers.md#io-parsers-readers-multiindex)

- [ ] <a id="io-parsers-readers-multiindex-copy-false"></a>`pandas.io.parsers.readers.MultiIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-parsers-readers-multiindex-copy-true"></a>`pandas.io.parsers.readers.MultiIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-parsers-readers-multiindex-verify-integrity-false"></a>`pandas.io.parsers.readers.MultiIndex(verify_integrity=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-multiindex-verify-integrity-true"></a>`pandas.io.parsers.readers.MultiIndex(verify_integrity=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-parsers-readers-rangeindex"></a>

## [`pandas.io.parsers.readers.RangeIndex`](../../modules/pandas.io.parsers.readers.md#io-parsers-readers-rangeindex)

- [ ] <a id="io-parsers-readers-rangeindex-copy-false"></a>`pandas.io.parsers.readers.RangeIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-parsers-readers-rangeindex-copy-true"></a>`pandas.io.parsers.readers.RangeIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-parsers-readers-series"></a>

## [`pandas.io.parsers.readers.Series`](../../modules/pandas.io.parsers.readers.md#io-parsers-readers-series)

- [ ] <a id="io-parsers-readers-series-copy-false"></a>`pandas.io.parsers.readers.Series(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-parsers-readers-series-copy-none"></a>`pandas.io.parsers.readers.Series(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-parsers-readers-series-copy-true"></a>`pandas.io.parsers.readers.Series(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-parsers-readers-timedeltaarray"></a>

## [`pandas.io.parsers.readers.TimedeltaArray`](../../modules/pandas.io.parsers.readers.md#io-parsers-readers-timedeltaarray)

- [ ] <a id="io-parsers-readers-timedeltaarray-copy-false"></a>`pandas.io.parsers.readers.TimedeltaArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-parsers-readers-timedeltaarray-copy-true"></a>`pandas.io.parsers.readers.TimedeltaArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-parsers-readers-typeddict"></a>

## [`pandas.io.parsers.readers.TypedDict`](../../modules/pandas.io.parsers.readers.md#io-parsers-readers-typeddict)

- [ ] <a id="io-parsers-readers-typeddict-total-false"></a>`pandas.io.parsers.readers.TypedDict(total=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default
- [ ] <a id="io-parsers-readers-typeddict-total-true"></a>`pandas.io.parsers.readers.TypedDict(total=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default

<a id="section-pandas-io-parsers-readers-check-dtype-backend"></a>

## [`pandas.io.parsers.readers.check_dtype_backend`](../../modules/pandas.io.parsers.readers.md#io-parsers-readers-check-dtype-backend)

- [ ] <a id="io-parsers-readers-check-dtype-backend-dtype-backend-numpy-nullable"></a>`pandas.io.parsers.readers.check_dtype_backend(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-parsers-readers-check-dtype-backend-dtype-backend-pyarrow"></a>`pandas.io.parsers.readers.check_dtype_backend(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation

<a id="section-pandas-io-parsers-readers-ensure-index"></a>

## [`pandas.io.parsers.readers.ensure_index`](../../modules/pandas.io.parsers.readers.md#io-parsers-readers-ensure-index)

- [ ] <a id="io-parsers-readers-ensure-index-copy-false"></a>`pandas.io.parsers.readers.ensure_index(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-parsers-readers-ensure-index-copy-true"></a>`pandas.io.parsers.readers.ensure_index(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-parsers-readers-get-handle"></a>

## [`pandas.io.parsers.readers.get_handle`](../../modules/pandas.io.parsers.readers.md#io-parsers-readers-get-handle)

- [ ] <a id="io-parsers-readers-get-handle-compression-bz2"></a>`pandas.io.parsers.readers.get_handle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-parsers-readers-get-handle-compression-gzip"></a>`pandas.io.parsers.readers.get_handle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-parsers-readers-get-handle-compression-infer"></a>`pandas.io.parsers.readers.get_handle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-parsers-readers-get-handle-compression-tar"></a>`pandas.io.parsers.readers.get_handle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-parsers-readers-get-handle-compression-xz"></a>`pandas.io.parsers.readers.get_handle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-parsers-readers-get-handle-compression-zip"></a>`pandas.io.parsers.readers.get_handle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-parsers-readers-get-handle-compression-zstd"></a>`pandas.io.parsers.readers.get_handle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-parsers-readers-get-handle-compression-none"></a>`pandas.io.parsers.readers.get_handle(compression=None)` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-readers-get-handle-is-text-false"></a>`pandas.io.parsers.readers.get_handle(is_text=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-parsers-readers-get-handle-is-text-true"></a>`pandas.io.parsers.readers.get_handle(is_text=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-parsers-readers-get-handle-memory-map-false"></a>`pandas.io.parsers.readers.get_handle(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-parsers-readers-get-handle-memory-map-true"></a>`pandas.io.parsers.readers.get_handle(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-parsers-readers-is-list-like"></a>

## [`pandas.io.parsers.readers.is_list_like`](../../modules/pandas.io.parsers.readers.md#io-parsers-readers-is-list-like)

- [ ] <a id="io-parsers-readers-is-list-like-allow-sets-false"></a>`pandas.io.parsers.readers.is_list_like(allow_sets=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-is-list-like-allow-sets-true"></a>`pandas.io.parsers.readers.is_list_like(allow_sets=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-parsers-readers-is-potential-multi-index"></a>

## [`pandas.io.parsers.readers.is_potential_multi_index`](../../modules/pandas.io.parsers.readers.md#io-parsers-readers-is-potential-multi-index)

- [ ] <a id="io-parsers-readers-is-potential-multi-index-index-col-false"></a>`pandas.io.parsers.readers.is_potential_multi_index(index_col=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-readers-is-potential-multi-index-index-col-none"></a>`pandas.io.parsers.readers.is_potential_multi_index(index_col=None)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-readers-is-potential-multi-index-index-col-true"></a>`pandas.io.parsers.readers.is_potential_multi_index(index_col=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation

<a id="section-pandas-io-parsers-readers-read-csv"></a>

## [`pandas.io.parsers.readers.read_csv`](../../modules/pandas.io.parsers.readers.md#io-parsers-readers-read-csv)

- [ ] <a id="io-parsers-readers-read-csv-cache-dates-false"></a>`pandas.io.parsers.readers.read_csv(cache_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-csv-cache-dates-true"></a>`pandas.io.parsers.readers.read_csv(cache_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-csv-compression-bz2"></a>`pandas.io.parsers.readers.read_csv(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-readers-read-csv-compression-gzip"></a>`pandas.io.parsers.readers.read_csv(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-readers-read-csv-compression-infer"></a>`pandas.io.parsers.readers.read_csv(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-readers-read-csv-compression-tar"></a>`pandas.io.parsers.readers.read_csv(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-readers-read-csv-compression-xz"></a>`pandas.io.parsers.readers.read_csv(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-readers-read-csv-compression-zip"></a>`pandas.io.parsers.readers.read_csv(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-readers-read-csv-compression-zstd"></a>`pandas.io.parsers.readers.read_csv(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-readers-read-csv-dayfirst-false"></a>`pandas.io.parsers.readers.read_csv(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-csv-dayfirst-true"></a>`pandas.io.parsers.readers.read_csv(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-csv-doublequote-false"></a>`pandas.io.parsers.readers.read_csv(doublequote=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-csv-doublequote-true"></a>`pandas.io.parsers.readers.read_csv(doublequote=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-csv-dtype-backend-numpy-nullable"></a>`pandas.io.parsers.readers.read_csv(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-parsers-readers-read-csv-dtype-backend-pyarrow"></a>`pandas.io.parsers.readers.read_csv(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-parsers-readers-read-csv-engine-c"></a>`pandas.io.parsers.readers.read_csv(engine='c')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-readers-read-csv-engine-pyarrow"></a>`pandas.io.parsers.readers.read_csv(engine='pyarrow')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-readers-read-csv-engine-python"></a>`pandas.io.parsers.readers.read_csv(engine='python')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-readers-read-csv-engine-python-fwf"></a>`pandas.io.parsers.readers.read_csv(engine='python-fwf')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-readers-read-csv-engine-none"></a>`pandas.io.parsers.readers.read_csv(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-readers-read-csv-float-precision-high"></a>`pandas.io.parsers.readers.read_csv(float_precision='high')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-readers-read-csv-float-precision-legacy"></a>`pandas.io.parsers.readers.read_csv(float_precision='legacy')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-readers-read-csv-float-precision-round-trip"></a>`pandas.io.parsers.readers.read_csv(float_precision='round_trip')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-readers-read-csv-float-precision-none"></a>`pandas.io.parsers.readers.read_csv(float_precision=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-readers-read-csv-header-infer"></a>`pandas.io.parsers.readers.read_csv(header='infer')` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-readers-read-csv-index-col-false"></a>`pandas.io.parsers.readers.read_csv(index_col=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-readers-read-csv-index-col-none"></a>`pandas.io.parsers.readers.read_csv(index_col=None)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-readers-read-csv-iterator-false"></a>`pandas.io.parsers.readers.read_csv(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration
- [ ] <a id="io-parsers-readers-read-csv-iterator-true"></a>`pandas.io.parsers.readers.read_csv(iterator=True)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration
- [ ] <a id="io-parsers-readers-read-csv-keep-default-na-false"></a>`pandas.io.parsers.readers.read_csv(keep_default_na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-csv-keep-default-na-true"></a>`pandas.io.parsers.readers.read_csv(keep_default_na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-csv-low-memory-false"></a>`pandas.io.parsers.readers.read_csv(low_memory=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-csv-low-memory-true"></a>`pandas.io.parsers.readers.read_csv(low_memory=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-csv-memory-map-false"></a>`pandas.io.parsers.readers.read_csv(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-csv-memory-map-true"></a>`pandas.io.parsers.readers.read_csv(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-csv-na-filter-false"></a>`pandas.io.parsers.readers.read_csv(na_filter=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-csv-na-filter-true"></a>`pandas.io.parsers.readers.read_csv(na_filter=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-csv-parse-dates-false"></a>`pandas.io.parsers.readers.read_csv(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-parsers-readers-read-csv-parse-dates-none"></a>`pandas.io.parsers.readers.read_csv(parse_dates=None)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-parsers-readers-read-csv-parse-dates-true"></a>`pandas.io.parsers.readers.read_csv(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-parsers-readers-read-csv-skip-blank-lines-false"></a>`pandas.io.parsers.readers.read_csv(skip_blank_lines=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-csv-skip-blank-lines-true"></a>`pandas.io.parsers.readers.read_csv(skip_blank_lines=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-csv-skipinitialspace-false"></a>`pandas.io.parsers.readers.read_csv(skipinitialspace=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-csv-skipinitialspace-true"></a>`pandas.io.parsers.readers.read_csv(skipinitialspace=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-parsers-readers-read-fwf"></a>

## [`pandas.io.parsers.readers.read_fwf`](../../modules/pandas.io.parsers.readers.md#io-parsers-readers-read-fwf)

- [ ] <a id="io-parsers-readers-read-fwf-iterator-false"></a>`pandas.io.parsers.readers.read_fwf(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration
- [ ] <a id="io-parsers-readers-read-fwf-iterator-true"></a>`pandas.io.parsers.readers.read_fwf(iterator=True)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration

<a id="section-pandas-io-parsers-readers-read-table"></a>

## [`pandas.io.parsers.readers.read_table`](../../modules/pandas.io.parsers.readers.md#io-parsers-readers-read-table)

- [ ] <a id="io-parsers-readers-read-table-cache-dates-false"></a>`pandas.io.parsers.readers.read_table(cache_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-table-cache-dates-true"></a>`pandas.io.parsers.readers.read_table(cache_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-table-compression-bz2"></a>`pandas.io.parsers.readers.read_table(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-readers-read-table-compression-gzip"></a>`pandas.io.parsers.readers.read_table(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-readers-read-table-compression-infer"></a>`pandas.io.parsers.readers.read_table(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-readers-read-table-compression-tar"></a>`pandas.io.parsers.readers.read_table(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-readers-read-table-compression-xz"></a>`pandas.io.parsers.readers.read_table(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-readers-read-table-compression-zip"></a>`pandas.io.parsers.readers.read_table(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-readers-read-table-compression-zstd"></a>`pandas.io.parsers.readers.read_table(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-readers-read-table-dayfirst-false"></a>`pandas.io.parsers.readers.read_table(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-table-dayfirst-true"></a>`pandas.io.parsers.readers.read_table(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-table-doublequote-false"></a>`pandas.io.parsers.readers.read_table(doublequote=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-table-doublequote-true"></a>`pandas.io.parsers.readers.read_table(doublequote=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-table-dtype-backend-numpy-nullable"></a>`pandas.io.parsers.readers.read_table(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-parsers-readers-read-table-dtype-backend-pyarrow"></a>`pandas.io.parsers.readers.read_table(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-parsers-readers-read-table-engine-c"></a>`pandas.io.parsers.readers.read_table(engine='c')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-readers-read-table-engine-pyarrow"></a>`pandas.io.parsers.readers.read_table(engine='pyarrow')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-readers-read-table-engine-python"></a>`pandas.io.parsers.readers.read_table(engine='python')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-readers-read-table-engine-python-fwf"></a>`pandas.io.parsers.readers.read_table(engine='python-fwf')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-readers-read-table-engine-none"></a>`pandas.io.parsers.readers.read_table(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-readers-read-table-float-precision-high"></a>`pandas.io.parsers.readers.read_table(float_precision='high')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-readers-read-table-float-precision-legacy"></a>`pandas.io.parsers.readers.read_table(float_precision='legacy')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-readers-read-table-float-precision-round-trip"></a>`pandas.io.parsers.readers.read_table(float_precision='round_trip')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-readers-read-table-float-precision-none"></a>`pandas.io.parsers.readers.read_table(float_precision=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-readers-read-table-header-infer"></a>`pandas.io.parsers.readers.read_table(header='infer')` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-readers-read-table-index-col-false"></a>`pandas.io.parsers.readers.read_table(index_col=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-readers-read-table-index-col-none"></a>`pandas.io.parsers.readers.read_table(index_col=None)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-readers-read-table-iterator-false"></a>`pandas.io.parsers.readers.read_table(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration
- [ ] <a id="io-parsers-readers-read-table-iterator-true"></a>`pandas.io.parsers.readers.read_table(iterator=True)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration
- [ ] <a id="io-parsers-readers-read-table-keep-default-na-false"></a>`pandas.io.parsers.readers.read_table(keep_default_na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-table-keep-default-na-true"></a>`pandas.io.parsers.readers.read_table(keep_default_na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-table-low-memory-false"></a>`pandas.io.parsers.readers.read_table(low_memory=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-table-low-memory-true"></a>`pandas.io.parsers.readers.read_table(low_memory=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-table-memory-map-false"></a>`pandas.io.parsers.readers.read_table(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-table-memory-map-true"></a>`pandas.io.parsers.readers.read_table(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-table-na-filter-false"></a>`pandas.io.parsers.readers.read_table(na_filter=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-table-na-filter-true"></a>`pandas.io.parsers.readers.read_table(na_filter=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-table-parse-dates-false"></a>`pandas.io.parsers.readers.read_table(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-parsers-readers-read-table-parse-dates-none"></a>`pandas.io.parsers.readers.read_table(parse_dates=None)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-parsers-readers-read-table-parse-dates-true"></a>`pandas.io.parsers.readers.read_table(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-parsers-readers-read-table-skip-blank-lines-false"></a>`pandas.io.parsers.readers.read_table(skip_blank_lines=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-table-skip-blank-lines-true"></a>`pandas.io.parsers.readers.read_table(skip_blank_lines=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-table-skipinitialspace-false"></a>`pandas.io.parsers.readers.read_table(skipinitialspace=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-read-table-skipinitialspace-true"></a>`pandas.io.parsers.readers.read_table(skipinitialspace=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-parsers-readers-stringify-path"></a>

## [`pandas.io.parsers.readers.stringify_path`](../../modules/pandas.io.parsers.readers.md#io-parsers-readers-stringify-path)

- [ ] <a id="io-parsers-readers-stringify-path-convert-file-like-false"></a>`pandas.io.parsers.readers.stringify_path(convert_file_like=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-parsers-readers-stringify-path-convert-file-like-true"></a>`pandas.io.parsers.readers.stringify_path(convert_file_like=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-parsers-readers-validate-bool-kwarg"></a>

## [`pandas.io.parsers.readers.validate_bool_kwarg`](../../modules/pandas.io.parsers.readers.md#io-parsers-readers-validate-bool-kwarg)

- [ ] <a id="io-parsers-readers-validate-bool-kwarg-int-allowed-false"></a>`pandas.io.parsers.readers.validate_bool_kwarg(int_allowed=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-validate-bool-kwarg-int-allowed-true"></a>`pandas.io.parsers.readers.validate_bool_kwarg(int_allowed=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-validate-bool-kwarg-none-allowed-false"></a>`pandas.io.parsers.readers.validate_bool_kwarg(none_allowed=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-readers-validate-bool-kwarg-none-allowed-true"></a>`pandas.io.parsers.readers.validate_bool_kwarg(none_allowed=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-pickle-get-handle"></a>

## [`pandas.io.pickle.get_handle`](../../modules/pandas.io.pickle.md#io-pickle-get-handle)

- [ ] <a id="io-pickle-get-handle-compression-bz2"></a>`pandas.io.pickle.get_handle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-pickle-get-handle-compression-gzip"></a>`pandas.io.pickle.get_handle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-pickle-get-handle-compression-infer"></a>`pandas.io.pickle.get_handle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-pickle-get-handle-compression-tar"></a>`pandas.io.pickle.get_handle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-pickle-get-handle-compression-xz"></a>`pandas.io.pickle.get_handle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-pickle-get-handle-compression-zip"></a>`pandas.io.pickle.get_handle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-pickle-get-handle-compression-zstd"></a>`pandas.io.pickle.get_handle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-pickle-get-handle-compression-none"></a>`pandas.io.pickle.get_handle(compression=None)` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-pickle-get-handle-is-text-false"></a>`pandas.io.pickle.get_handle(is_text=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-pickle-get-handle-is-text-true"></a>`pandas.io.pickle.get_handle(is_text=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-pickle-get-handle-memory-map-false"></a>`pandas.io.pickle.get_handle(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-pickle-get-handle-memory-map-true"></a>`pandas.io.pickle.get_handle(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-pickle-read-pickle"></a>

## [`pandas.io.pickle.read_pickle`](../../modules/pandas.io.pickle.md#io-pickle-read-pickle)

- [ ] <a id="io-pickle-read-pickle-compression-bz2"></a>`pandas.io.pickle.read_pickle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-pickle-read-pickle-compression-gzip"></a>`pandas.io.pickle.read_pickle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-pickle-read-pickle-compression-infer"></a>`pandas.io.pickle.read_pickle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-pickle-read-pickle-compression-tar"></a>`pandas.io.pickle.read_pickle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-pickle-read-pickle-compression-xz"></a>`pandas.io.pickle.read_pickle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-pickle-read-pickle-compression-zip"></a>`pandas.io.pickle.read_pickle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-pickle-read-pickle-compression-zstd"></a>`pandas.io.pickle.read_pickle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation

<a id="section-pandas-io-pickle-to-pickle"></a>

## [`pandas.io.pickle.to_pickle`](../../modules/pandas.io.pickle.md#io-pickle-to-pickle)

- [ ] <a id="io-pickle-to-pickle-compression-bz2"></a>`pandas.io.pickle.to_pickle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-pickle-to-pickle-compression-gzip"></a>`pandas.io.pickle.to_pickle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-pickle-to-pickle-compression-infer"></a>`pandas.io.pickle.to_pickle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-pickle-to-pickle-compression-tar"></a>`pandas.io.pickle.to_pickle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-pickle-to-pickle-compression-xz"></a>`pandas.io.pickle.to_pickle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-pickle-to-pickle-compression-zip"></a>`pandas.io.pickle.to_pickle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-pickle-to-pickle-compression-zstd"></a>`pandas.io.pickle.to_pickle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation

<a id="section-pandas-io-pytables-categorical"></a>

## [`pandas.io.pytables.Categorical`](../../modules/pandas.io.pytables.md#io-pytables-categorical)

- [ ] <a id="io-pytables-categorical-copy-false"></a>`pandas.io.pytables.Categorical(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-pytables-categorical-copy-true"></a>`pandas.io.pytables.Categorical(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-pytables-categoricaldtype"></a>

## [`pandas.io.pytables.CategoricalDtype`](../../modules/pandas.io.pytables.md#io-pytables-categoricaldtype)

- [ ] <a id="io-pytables-categoricaldtype-ordered-false"></a>`pandas.io.pytables.CategoricalDtype(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-pytables-categoricaldtype-ordered-true"></a>`pandas.io.pytables.CategoricalDtype(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-pytables-categoricalindex"></a>

## [`pandas.io.pytables.CategoricalIndex`](../../modules/pandas.io.pytables.md#io-pytables-categoricalindex)

- [ ] <a id="io-pytables-categoricalindex-copy-false"></a>`pandas.io.pytables.CategoricalIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-pytables-categoricalindex-copy-true"></a>`pandas.io.pytables.CategoricalIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-pytables-categoricalindex-ordered-false"></a>`pandas.io.pytables.CategoricalIndex(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-pytables-categoricalindex-ordered-none"></a>`pandas.io.pytables.CategoricalIndex(ordered=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-pytables-categoricalindex-ordered-true"></a>`pandas.io.pytables.CategoricalIndex(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-io-pytables-dataframe"></a>

## [`pandas.io.pytables.DataFrame`](../../modules/pandas.io.pytables.md#io-pytables-dataframe)

- [ ] <a id="io-pytables-dataframe-copy-false"></a>`pandas.io.pytables.DataFrame(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-pytables-dataframe-copy-none"></a>`pandas.io.pytables.DataFrame(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-pytables-dataframe-copy-true"></a>`pandas.io.pytables.DataFrame(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-pytables-datetimearray"></a>

## [`pandas.io.pytables.DatetimeArray`](../../modules/pandas.io.pytables.md#io-pytables-datetimearray)

- [ ] <a id="io-pytables-datetimearray-copy-false"></a>`pandas.io.pytables.DatetimeArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-pytables-datetimearray-copy-true"></a>`pandas.io.pytables.DatetimeArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-pytables-datetimeindex"></a>

## [`pandas.io.pytables.DatetimeIndex`](../../modules/pandas.io.pytables.md#io-pytables-datetimeindex)

- [ ] <a id="io-pytables-datetimeindex-ambiguous-nat"></a>`pandas.io.pytables.DatetimeIndex(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-pytables-datetimeindex-ambiguous-infer"></a>`pandas.io.pytables.DatetimeIndex(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-pytables-datetimeindex-ambiguous-raise"></a>`pandas.io.pytables.DatetimeIndex(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-pytables-datetimeindex-ambiguous-false"></a>`pandas.io.pytables.DatetimeIndex(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-pytables-datetimeindex-ambiguous-true"></a>`pandas.io.pytables.DatetimeIndex(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-pytables-datetimeindex-copy-false"></a>`pandas.io.pytables.DatetimeIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-pytables-datetimeindex-copy-none"></a>`pandas.io.pytables.DatetimeIndex(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-pytables-datetimeindex-copy-true"></a>`pandas.io.pytables.DatetimeIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-pytables-datetimeindex-dayfirst-false"></a>`pandas.io.pytables.DatetimeIndex(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-pytables-datetimeindex-dayfirst-true"></a>`pandas.io.pytables.DatetimeIndex(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-pytables-datetimeindex-yearfirst-false"></a>`pandas.io.pytables.DatetimeIndex(yearfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-pytables-datetimeindex-yearfirst-true"></a>`pandas.io.pytables.DatetimeIndex(yearfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation

<a id="section-pandas-io-pytables-datetimetzdtype"></a>

## [`pandas.io.pytables.DatetimeTZDtype`](../../modules/pandas.io.pytables.md#io-pytables-datetimetzdtype)

- [ ] <a id="io-pytables-datetimetzdtype-unit-ms"></a>`pandas.io.pytables.DatetimeTZDtype(unit='ms')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="io-pytables-datetimetzdtype-unit-ns"></a>`pandas.io.pytables.DatetimeTZDtype(unit='ns')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="io-pytables-datetimetzdtype-unit-s"></a>`pandas.io.pytables.DatetimeTZDtype(unit='s')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="io-pytables-datetimetzdtype-unit-us"></a>`pandas.io.pytables.DatetimeTZDtype(unit='us')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation

<a id="section-pandas-io-pytables-hdfstore"></a>

## [`pandas.io.pytables.HDFStore`](../../modules/pandas.io.pytables.md#io-pytables-hdfstore)

- [ ] <a id="io-pytables-hdfstore-fletcher32-false"></a>`pandas.io.pytables.HDFStore(fletcher32=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-pytables-hdfstore-fletcher32-true"></a>`pandas.io.pytables.HDFStore(fletcher32=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-pytables-index"></a>

## [`pandas.io.pytables.Index`](../../modules/pandas.io.pytables.md#io-pytables-index)

- [ ] <a id="io-pytables-index-copy-false"></a>`pandas.io.pytables.Index(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-pytables-index-copy-none"></a>`pandas.io.pytables.Index(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-pytables-index-copy-true"></a>`pandas.io.pytables.Index(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-pytables-index-tupleize-cols-false"></a>`pandas.io.pytables.Index(tupleize_cols=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-pytables-index-tupleize-cols-true"></a>`pandas.io.pytables.Index(tupleize_cols=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-pytables-multiindex"></a>

## [`pandas.io.pytables.MultiIndex`](../../modules/pandas.io.pytables.md#io-pytables-multiindex)

- [ ] <a id="io-pytables-multiindex-copy-false"></a>`pandas.io.pytables.MultiIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-pytables-multiindex-copy-true"></a>`pandas.io.pytables.MultiIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-pytables-multiindex-verify-integrity-false"></a>`pandas.io.pytables.MultiIndex(verify_integrity=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-pytables-multiindex-verify-integrity-true"></a>`pandas.io.pytables.MultiIndex(verify_integrity=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-pytables-periodarray"></a>

## [`pandas.io.pytables.PeriodArray`](../../modules/pandas.io.pytables.md#io-pytables-periodarray)

- [ ] <a id="io-pytables-periodarray-copy-false"></a>`pandas.io.pytables.PeriodArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-pytables-periodarray-copy-true"></a>`pandas.io.pytables.PeriodArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-pytables-periodindex"></a>

## [`pandas.io.pytables.PeriodIndex`](../../modules/pandas.io.pytables.md#io-pytables-periodindex)

- [ ] <a id="io-pytables-periodindex-copy-false"></a>`pandas.io.pytables.PeriodIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-pytables-periodindex-copy-none"></a>`pandas.io.pytables.PeriodIndex(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-pytables-periodindex-copy-true"></a>`pandas.io.pytables.PeriodIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-pytables-rangeindex"></a>

## [`pandas.io.pytables.RangeIndex`](../../modules/pandas.io.pytables.md#io-pytables-rangeindex)

- [ ] <a id="io-pytables-rangeindex-copy-false"></a>`pandas.io.pytables.RangeIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-pytables-rangeindex-copy-true"></a>`pandas.io.pytables.RangeIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-pytables-series"></a>

## [`pandas.io.pytables.Series`](../../modules/pandas.io.pytables.md#io-pytables-series)

- [ ] <a id="io-pytables-series-copy-false"></a>`pandas.io.pytables.Series(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-pytables-series-copy-none"></a>`pandas.io.pytables.Series(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-pytables-series-copy-true"></a>`pandas.io.pytables.Series(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-pytables-tableiterator"></a>

## [`pandas.io.pytables.TableIterator`](../../modules/pandas.io.pytables.md#io-pytables-tableiterator)

- [ ] <a id="io-pytables-tableiterator-auto-close-false"></a>`pandas.io.pytables.TableIterator(auto_close=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-pytables-tableiterator-auto-close-true"></a>`pandas.io.pytables.TableIterator(auto_close=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-pytables-tableiterator-iterator-false"></a>`pandas.io.pytables.TableIterator(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default
- [ ] <a id="io-pytables-tableiterator-iterator-true"></a>`pandas.io.pytables.TableIterator(iterator=True)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default

<a id="section-pandas-io-pytables-timedeltaindex"></a>

## [`pandas.io.pytables.TimedeltaIndex`](../../modules/pandas.io.pytables.md#io-pytables-timedeltaindex)

- [ ] <a id="io-pytables-timedeltaindex-copy-false"></a>`pandas.io.pytables.TimedeltaIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-pytables-timedeltaindex-copy-none"></a>`pandas.io.pytables.TimedeltaIndex(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-pytables-timedeltaindex-copy-true"></a>`pandas.io.pytables.TimedeltaIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-pytables-array-equivalent"></a>

## [`pandas.io.pytables.array_equivalent`](../../modules/pandas.io.pytables.md#io-pytables-array-equivalent)

- [ ] <a id="io-pytables-array-equivalent-dtype-equal-false"></a>`pandas.io.pytables.array_equivalent(dtype_equal=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-pytables-array-equivalent-dtype-equal-true"></a>`pandas.io.pytables.array_equivalent(dtype_equal=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-pytables-array-equivalent-strict-nan-false"></a>`pandas.io.pytables.array_equivalent(strict_nan=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-pytables-array-equivalent-strict-nan-true"></a>`pandas.io.pytables.array_equivalent(strict_nan=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-pytables-concat"></a>

## [`pandas.io.pytables.concat`](../../modules/pandas.io.pytables.md#io-pytables-concat)

- [ ] <a id="io-pytables-concat-axis-columns"></a>`pandas.io.pytables.concat(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="io-pytables-concat-axis-index"></a>`pandas.io.pytables.concat(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="io-pytables-concat-axis-rows"></a>`pandas.io.pytables.concat(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="io-pytables-concat-axis-0"></a>`pandas.io.pytables.concat(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. declaration
- [ ] <a id="io-pytables-concat-axis-1"></a>`pandas.io.pytables.concat(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. declaration
- [ ] <a id="io-pytables-concat-copy-false"></a>`pandas.io.pytables.concat(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, declaration
- [ ] <a id="io-pytables-concat-copy-true"></a>`pandas.io.pytables.concat(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, declaration
- [ ] <a id="io-pytables-concat-ignore-index-false"></a>`pandas.io.pytables.concat(ignore_index=False)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration
- [ ] <a id="io-pytables-concat-ignore-index-true"></a>`pandas.io.pytables.concat(ignore_index=True)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration
- [ ] <a id="io-pytables-concat-sort-false"></a>`pandas.io.pytables.concat(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, declaration
- [ ] <a id="io-pytables-concat-sort-true"></a>`pandas.io.pytables.concat(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, declaration
- [ ] <a id="io-pytables-concat-union-categories-false"></a>`pandas.io.pytables.concat(union_categories=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-pytables-concat-union-categories-true"></a>`pandas.io.pytables.concat(union_categories=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-pytables-concat-verify-integrity-false"></a>`pandas.io.pytables.concat(verify_integrity=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-pytables-concat-verify-integrity-true"></a>`pandas.io.pytables.concat(verify_integrity=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-pytables-ensure-index"></a>

## [`pandas.io.pytables.ensure_index`](../../modules/pandas.io.pytables.md#io-pytables-ensure-index)

- [ ] <a id="io-pytables-ensure-index-copy-false"></a>`pandas.io.pytables.ensure_index(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-pytables-ensure-index-copy-true"></a>`pandas.io.pytables.ensure_index(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-pytables-extract-array"></a>

## [`pandas.io.pytables.extract_array`](../../modules/pandas.io.pytables.md#io-pytables-extract-array)

- [ ] <a id="io-pytables-extract-array-extract-numpy-false"></a>`pandas.io.pytables.extract_array(extract_numpy=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-pytables-extract-array-extract-numpy-true"></a>`pandas.io.pytables.extract_array(extract_numpy=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-pytables-extract-array-extract-range-false"></a>`pandas.io.pytables.extract_array(extract_range=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-pytables-extract-array-extract-range-true"></a>`pandas.io.pytables.extract_array(extract_range=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-pytables-import-optional-dependency"></a>

## [`pandas.io.pytables.import_optional_dependency`](../../modules/pandas.io.pytables.md#io-pytables-import-optional-dependency)

- [ ] <a id="io-pytables-import-optional-dependency-errors-ignore"></a>`pandas.io.pytables.import_optional_dependency(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-pytables-import-optional-dependency-errors-raise"></a>`pandas.io.pytables.import_optional_dependency(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-pytables-import-optional-dependency-errors-warn"></a>`pandas.io.pytables.import_optional_dependency(errors='warn')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration

<a id="section-pandas-io-pytables-is-list-like"></a>

## [`pandas.io.pytables.is_list_like`](../../modules/pandas.io.pytables.md#io-pytables-is-list-like)

- [ ] <a id="io-pytables-is-list-like-allow-sets-false"></a>`pandas.io.pytables.is_list_like(allow_sets=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-pytables-is-list-like-allow-sets-true"></a>`pandas.io.pytables.is_list_like(allow_sets=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-pytables-is-string-array"></a>

## [`pandas.io.pytables.is_string_array`](../../modules/pandas.io.pytables.md#io-pytables-is-string-array)

- [ ] <a id="io-pytables-is-string-array-skipna-false"></a>`pandas.io.pytables.is_string_array(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. boolean default, declaration
- [ ] <a id="io-pytables-is-string-array-skipna-true"></a>`pandas.io.pytables.is_string_array(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. boolean default, declaration

<a id="section-pandas-io-pytables-isna"></a>

## [`pandas.io.pytables.isna`](../../modules/pandas.io.pytables.md#io-pytables-isna)

- [ ] <a id="io-pytables-isna-obj-false"></a>`pandas.io.pytables.isna(obj=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration
- [ ] <a id="io-pytables-isna-obj-true"></a>`pandas.io.pytables.isna(obj=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration

<a id="section-pandas-io-pytables-pd-array"></a>

## [`pandas.io.pytables.pd_array`](../../modules/pandas.io.pytables.md#io-pytables-pd-array)

- [ ] <a id="io-pytables-pd-array-copy-false"></a>`pandas.io.pytables.pd_array(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-pytables-pd-array-copy-true"></a>`pandas.io.pytables.pd_array(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-pytables-pprint-thing"></a>

## [`pandas.io.pytables.pprint_thing`](../../modules/pandas.io.pytables.md#io-pytables-pprint-thing)

- [ ] <a id="io-pytables-pprint-thing-default-escapes-false"></a>`pandas.io.pytables.pprint_thing(default_escapes=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-pytables-pprint-thing-default-escapes-true"></a>`pandas.io.pytables.pprint_thing(default_escapes=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-pytables-pprint-thing-quote-strings-false"></a>`pandas.io.pytables.pprint_thing(quote_strings=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-pytables-pprint-thing-quote-strings-true"></a>`pandas.io.pytables.pprint_thing(quote_strings=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-pytables-pprint-thing-use-display-precision-false"></a>`pandas.io.pytables.pprint_thing(use_display_precision=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-pytables-pprint-thing-use-display-precision-true"></a>`pandas.io.pytables.pprint_thing(use_display_precision=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-pytables-read-hdf"></a>

## [`pandas.io.pytables.read_hdf`](../../modules/pandas.io.pytables.md#io-pytables-read-hdf)

- [ ] <a id="io-pytables-read-hdf-iterator-false"></a>`pandas.io.pytables.read_hdf(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default
- [ ] <a id="io-pytables-read-hdf-iterator-true"></a>`pandas.io.pytables.read_hdf(iterator=True)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default

<a id="section-pandas-io-pytables-stringify-path"></a>

## [`pandas.io.pytables.stringify_path`](../../modules/pandas.io.pytables.md#io-pytables-stringify-path)

- [ ] <a id="io-pytables-stringify-path-convert-file-like-false"></a>`pandas.io.pytables.stringify_path(convert_file_like=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-pytables-stringify-path-convert-file-like-true"></a>`pandas.io.pytables.stringify_path(convert_file_like=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-pytables-to-hdf"></a>

## [`pandas.io.pytables.to_hdf`](../../modules/pandas.io.pytables.md#io-pytables-to-hdf)

- [ ] <a id="io-pytables-to-hdf-append-false"></a>`pandas.io.pytables.to_hdf(append=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-pytables-to-hdf-append-true"></a>`pandas.io.pytables.to_hdf(append=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-pytables-to-hdf-data-columns-none"></a>`pandas.io.pytables.to_hdf(data_columns=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-pytables-to-hdf-data-columns-true"></a>`pandas.io.pytables.to_hdf(data_columns=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-pytables-to-hdf-dropna-false"></a>`pandas.io.pytables.to_hdf(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation
- [ ] <a id="io-pytables-to-hdf-dropna-true"></a>`pandas.io.pytables.to_hdf(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation
- [ ] <a id="io-pytables-to-hdf-index-false"></a>`pandas.io.pytables.to_hdf(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-pytables-to-hdf-index-true"></a>`pandas.io.pytables.to_hdf(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default

<a id="section-pandas-io-pytables-tz-to-dtype"></a>

## [`pandas.io.pytables.tz_to_dtype`](../../modules/pandas.io.pytables.md#io-pytables-tz-to-dtype)

- [ ] <a id="io-pytables-tz-to-dtype-unit-ms"></a>`pandas.io.pytables.tz_to_dtype(unit='ms')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, declaration
- [ ] <a id="io-pytables-tz-to-dtype-unit-ns"></a>`pandas.io.pytables.tz_to_dtype(unit='ns')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, declaration
- [ ] <a id="io-pytables-tz-to-dtype-unit-s"></a>`pandas.io.pytables.tz_to_dtype(unit='s')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, declaration
- [ ] <a id="io-pytables-tz-to-dtype-unit-us"></a>`pandas.io.pytables.tz_to_dtype(unit='us')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, declaration

<a id="section-pandas-io-sas-sas7bdat-dataframe"></a>

## [`pandas.io.sas.sas7bdat.DataFrame`](../../modules/pandas.io.sas.sas7bdat.md#io-sas-sas7bdat-dataframe)

- [ ] <a id="io-sas-sas7bdat-dataframe-copy-false"></a>`pandas.io.sas.sas7bdat.DataFrame(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-sas-sas7bdat-dataframe-copy-none"></a>`pandas.io.sas.sas7bdat.DataFrame(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-sas-sas7bdat-dataframe-copy-true"></a>`pandas.io.sas.sas7bdat.DataFrame(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-sas-sas7bdat-get-handle"></a>

## [`pandas.io.sas.sas7bdat.get_handle`](../../modules/pandas.io.sas.sas7bdat.md#io-sas-sas7bdat-get-handle)

- [ ] <a id="io-sas-sas7bdat-get-handle-compression-bz2"></a>`pandas.io.sas.sas7bdat.get_handle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sas7bdat-get-handle-compression-gzip"></a>`pandas.io.sas.sas7bdat.get_handle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sas7bdat-get-handle-compression-infer"></a>`pandas.io.sas.sas7bdat.get_handle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sas7bdat-get-handle-compression-tar"></a>`pandas.io.sas.sas7bdat.get_handle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sas7bdat-get-handle-compression-xz"></a>`pandas.io.sas.sas7bdat.get_handle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sas7bdat-get-handle-compression-zip"></a>`pandas.io.sas.sas7bdat.get_handle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sas7bdat-get-handle-compression-zstd"></a>`pandas.io.sas.sas7bdat.get_handle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sas7bdat-get-handle-compression-none"></a>`pandas.io.sas.sas7bdat.get_handle(compression=None)` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-sas-sas7bdat-get-handle-is-text-false"></a>`pandas.io.sas.sas7bdat.get_handle(is_text=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-sas-sas7bdat-get-handle-is-text-true"></a>`pandas.io.sas.sas7bdat.get_handle(is_text=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-sas-sas7bdat-get-handle-memory-map-false"></a>`pandas.io.sas.sas7bdat.get_handle(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-sas-sas7bdat-get-handle-memory-map-true"></a>`pandas.io.sas.sas7bdat.get_handle(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-sas-sas7bdat-read-double-with-byteswap"></a>

## [`pandas.io.sas.sas7bdat.read_double_with_byteswap`](../../modules/pandas.io.sas.sas7bdat.md#io-sas-sas7bdat-read-double-with-byteswap)

- [ ] <a id="io-sas-sas7bdat-read-double-with-byteswap-byteswap-false"></a>`pandas.io.sas.sas7bdat.read_double_with_byteswap(byteswap=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration
- [ ] <a id="io-sas-sas7bdat-read-double-with-byteswap-byteswap-true"></a>`pandas.io.sas.sas7bdat.read_double_with_byteswap(byteswap=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration

<a id="section-pandas-io-sas-sas7bdat-read-float-with-byteswap"></a>

## [`pandas.io.sas.sas7bdat.read_float_with_byteswap`](../../modules/pandas.io.sas.sas7bdat.md#io-sas-sas7bdat-read-float-with-byteswap)

- [ ] <a id="io-sas-sas7bdat-read-float-with-byteswap-byteswap-false"></a>`pandas.io.sas.sas7bdat.read_float_with_byteswap(byteswap=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration
- [ ] <a id="io-sas-sas7bdat-read-float-with-byteswap-byteswap-true"></a>`pandas.io.sas.sas7bdat.read_float_with_byteswap(byteswap=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration

<a id="section-pandas-io-sas-sas7bdat-read-uint16-with-byteswap"></a>

## [`pandas.io.sas.sas7bdat.read_uint16_with_byteswap`](../../modules/pandas.io.sas.sas7bdat.md#io-sas-sas7bdat-read-uint16-with-byteswap)

- [ ] <a id="io-sas-sas7bdat-read-uint16-with-byteswap-byteswap-false"></a>`pandas.io.sas.sas7bdat.read_uint16_with_byteswap(byteswap=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration
- [ ] <a id="io-sas-sas7bdat-read-uint16-with-byteswap-byteswap-true"></a>`pandas.io.sas.sas7bdat.read_uint16_with_byteswap(byteswap=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration

<a id="section-pandas-io-sas-sas7bdat-read-uint32-with-byteswap"></a>

## [`pandas.io.sas.sas7bdat.read_uint32_with_byteswap`](../../modules/pandas.io.sas.sas7bdat.md#io-sas-sas7bdat-read-uint32-with-byteswap)

- [ ] <a id="io-sas-sas7bdat-read-uint32-with-byteswap-byteswap-false"></a>`pandas.io.sas.sas7bdat.read_uint32_with_byteswap(byteswap=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration
- [ ] <a id="io-sas-sas7bdat-read-uint32-with-byteswap-byteswap-true"></a>`pandas.io.sas.sas7bdat.read_uint32_with_byteswap(byteswap=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration

<a id="section-pandas-io-sas-sas7bdat-read-uint64-with-byteswap"></a>

## [`pandas.io.sas.sas7bdat.read_uint64_with_byteswap`](../../modules/pandas.io.sas.sas7bdat.md#io-sas-sas7bdat-read-uint64-with-byteswap)

- [ ] <a id="io-sas-sas7bdat-read-uint64-with-byteswap-byteswap-false"></a>`pandas.io.sas.sas7bdat.read_uint64_with_byteswap(byteswap=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration
- [ ] <a id="io-sas-sas7bdat-read-uint64-with-byteswap-byteswap-true"></a>`pandas.io.sas.sas7bdat.read_uint64_with_byteswap(byteswap=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration

<a id="section-pandas-io-sas-sas-xport-get-handle"></a>

## [`pandas.io.sas.sas_xport.get_handle`](../../modules/pandas.io.sas.sas_xport.md#io-sas-sas-xport-get-handle)

- [ ] <a id="io-sas-sas-xport-get-handle-compression-bz2"></a>`pandas.io.sas.sas_xport.get_handle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sas-xport-get-handle-compression-gzip"></a>`pandas.io.sas.sas_xport.get_handle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sas-xport-get-handle-compression-infer"></a>`pandas.io.sas.sas_xport.get_handle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sas-xport-get-handle-compression-tar"></a>`pandas.io.sas.sas_xport.get_handle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sas-xport-get-handle-compression-xz"></a>`pandas.io.sas.sas_xport.get_handle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sas-xport-get-handle-compression-zip"></a>`pandas.io.sas.sas_xport.get_handle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sas-xport-get-handle-compression-zstd"></a>`pandas.io.sas.sas_xport.get_handle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sas-xport-get-handle-compression-none"></a>`pandas.io.sas.sas_xport.get_handle(compression=None)` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-sas-sas-xport-get-handle-is-text-false"></a>`pandas.io.sas.sas_xport.get_handle(is_text=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-sas-sas-xport-get-handle-is-text-true"></a>`pandas.io.sas.sas_xport.get_handle(is_text=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-sas-sas-xport-get-handle-memory-map-false"></a>`pandas.io.sas.sas_xport.get_handle(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-sas-sas-xport-get-handle-memory-map-true"></a>`pandas.io.sas.sas_xport.get_handle(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-sas-sasreader-read-sas"></a>

## [`pandas.io.sas.sasreader.read_sas`](../../modules/pandas.io.sas.sasreader.md#io-sas-sasreader-read-sas)

- [ ] <a id="io-sas-sasreader-read-sas-compression-bz2"></a>`pandas.io.sas.sasreader.read_sas(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sasreader-read-sas-compression-gzip"></a>`pandas.io.sas.sasreader.read_sas(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sasreader-read-sas-compression-infer"></a>`pandas.io.sas.sasreader.read_sas(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sasreader-read-sas-compression-tar"></a>`pandas.io.sas.sasreader.read_sas(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sasreader-read-sas-compression-xz"></a>`pandas.io.sas.sasreader.read_sas(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sasreader-read-sas-compression-zip"></a>`pandas.io.sas.sasreader.read_sas(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sasreader-read-sas-compression-zstd"></a>`pandas.io.sas.sasreader.read_sas(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-sas-sasreader-read-sas-iterator-false"></a>`pandas.io.sas.sasreader.read_sas(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration
- [ ] <a id="io-sas-sasreader-read-sas-iterator-true"></a>`pandas.io.sas.sasreader.read_sas(iterator=True)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration

<a id="section-pandas-io-sas-sasreader-stringify-path"></a>

## [`pandas.io.sas.sasreader.stringify_path`](../../modules/pandas.io.sas.sasreader.md#io-sas-sasreader-stringify-path)

- [ ] <a id="io-sas-sasreader-stringify-path-convert-file-like-false"></a>`pandas.io.sas.sasreader.stringify_path(convert_file_like=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-sas-sasreader-stringify-path-convert-file-like-true"></a>`pandas.io.sas.sasreader.stringify_path(convert_file_like=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-spss-check-dtype-backend"></a>

## [`pandas.io.spss.check_dtype_backend`](../../modules/pandas.io.spss.md#io-spss-check-dtype-backend)

- [ ] <a id="io-spss-check-dtype-backend-dtype-backend-numpy-nullable"></a>`pandas.io.spss.check_dtype_backend(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-spss-check-dtype-backend-dtype-backend-pyarrow"></a>`pandas.io.spss.check_dtype_backend(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation

<a id="section-pandas-io-spss-import-optional-dependency"></a>

## [`pandas.io.spss.import_optional_dependency`](../../modules/pandas.io.spss.md#io-spss-import-optional-dependency)

- [ ] <a id="io-spss-import-optional-dependency-errors-ignore"></a>`pandas.io.spss.import_optional_dependency(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-spss-import-optional-dependency-errors-raise"></a>`pandas.io.spss.import_optional_dependency(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-spss-import-optional-dependency-errors-warn"></a>`pandas.io.spss.import_optional_dependency(errors='warn')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration

<a id="section-pandas-io-spss-is-list-like"></a>

## [`pandas.io.spss.is_list_like`](../../modules/pandas.io.spss.md#io-spss-is-list-like)

- [ ] <a id="io-spss-is-list-like-allow-sets-false"></a>`pandas.io.spss.is_list_like(allow_sets=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-spss-is-list-like-allow-sets-true"></a>`pandas.io.spss.is_list_like(allow_sets=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-spss-read-spss"></a>

## [`pandas.io.spss.read_spss`](../../modules/pandas.io.spss.md#io-spss-read-spss)

- [ ] <a id="io-spss-read-spss-convert-categoricals-false"></a>`pandas.io.spss.read_spss(convert_categoricals=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-spss-read-spss-convert-categoricals-true"></a>`pandas.io.spss.read_spss(convert_categoricals=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-spss-read-spss-dtype-backend-numpy-nullable"></a>`pandas.io.spss.read_spss(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-spss-read-spss-dtype-backend-pyarrow"></a>`pandas.io.spss.read_spss(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation

<a id="section-pandas-io-spss-stringify-path"></a>

## [`pandas.io.spss.stringify_path`](../../modules/pandas.io.spss.md#io-spss-stringify-path)

- [ ] <a id="io-spss-stringify-path-convert-file-like-false"></a>`pandas.io.spss.stringify_path(convert_file_like=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-spss-stringify-path-convert-file-like-true"></a>`pandas.io.spss.stringify_path(convert_file_like=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-sql-dataframe"></a>

## [`pandas.io.sql.DataFrame`](../../modules/pandas.io.sql.md#io-sql-dataframe)

- [ ] <a id="io-sql-dataframe-copy-false"></a>`pandas.io.sql.DataFrame(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-sql-dataframe-copy-none"></a>`pandas.io.sql.DataFrame(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-sql-dataframe-copy-true"></a>`pandas.io.sql.DataFrame(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-sql-datetimetzdtype"></a>

## [`pandas.io.sql.DatetimeTZDtype`](../../modules/pandas.io.sql.md#io-sql-datetimetzdtype)

- [ ] <a id="io-sql-datetimetzdtype-unit-ms"></a>`pandas.io.sql.DatetimeTZDtype(unit='ms')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="io-sql-datetimetzdtype-unit-ns"></a>`pandas.io.sql.DatetimeTZDtype(unit='ns')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="io-sql-datetimetzdtype-unit-s"></a>`pandas.io.sql.DatetimeTZDtype(unit='s')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="io-sql-datetimetzdtype-unit-us"></a>`pandas.io.sql.DatetimeTZDtype(unit='us')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation

<a id="section-pandas-io-sql-sqldatabase"></a>

## [`pandas.io.sql.SQLDatabase`](../../modules/pandas.io.sql.md#io-sql-sqldatabase)

- [ ] <a id="io-sql-sqldatabase-need-transaction-false"></a>`pandas.io.sql.SQLDatabase(need_transaction=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-sql-sqldatabase-need-transaction-true"></a>`pandas.io.sql.SQLDatabase(need_transaction=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-sql-series"></a>

## [`pandas.io.sql.Series`](../../modules/pandas.io.sql.md#io-sql-series)

- [ ] <a id="io-sql-series-copy-false"></a>`pandas.io.sql.Series(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-sql-series-copy-none"></a>`pandas.io.sql.Series(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-sql-series-copy-true"></a>`pandas.io.sql.Series(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-sql-arrow-table-to-pandas"></a>

## [`pandas.io.sql.arrow_table_to_pandas`](../../modules/pandas.io.sql.md#io-sql-arrow-table-to-pandas)

- [ ] <a id="io-sql-arrow-table-to-pandas-dtype-backend-numpy"></a>`pandas.io.sql.arrow_table_to_pandas(dtype_backend='numpy')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-sql-arrow-table-to-pandas-dtype-backend-numpy-nullable"></a>`pandas.io.sql.arrow_table_to_pandas(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-sql-arrow-table-to-pandas-dtype-backend-pyarrow"></a>`pandas.io.sql.arrow_table_to_pandas(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-sql-arrow-table-to-pandas-null-to-int64-false"></a>`pandas.io.sql.arrow_table_to_pandas(null_to_int64=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-sql-arrow-table-to-pandas-null-to-int64-true"></a>`pandas.io.sql.arrow_table_to_pandas(null_to_int64=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-sql-check-dtype-backend"></a>

## [`pandas.io.sql.check_dtype_backend`](../../modules/pandas.io.sql.md#io-sql-check-dtype-backend)

- [ ] <a id="io-sql-check-dtype-backend-dtype-backend-numpy-nullable"></a>`pandas.io.sql.check_dtype_backend(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-sql-check-dtype-backend-dtype-backend-pyarrow"></a>`pandas.io.sql.check_dtype_backend(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation

<a id="section-pandas-io-sql-convert-object-array"></a>

## [`pandas.io.sql.convert_object_array`](../../modules/pandas.io.sql.md#io-sql-convert-object-array)

- [ ] <a id="io-sql-convert-object-array-coerce-float-false"></a>`pandas.io.sql.convert_object_array(coerce_float=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-sql-convert-object-array-coerce-float-true"></a>`pandas.io.sql.convert_object_array(coerce_float=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-sql-import-optional-dependency"></a>

## [`pandas.io.sql.import_optional_dependency`](../../modules/pandas.io.sql.md#io-sql-import-optional-dependency)

- [ ] <a id="io-sql-import-optional-dependency-errors-ignore"></a>`pandas.io.sql.import_optional_dependency(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-sql-import-optional-dependency-errors-raise"></a>`pandas.io.sql.import_optional_dependency(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-sql-import-optional-dependency-errors-warn"></a>`pandas.io.sql.import_optional_dependency(errors='warn')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration

<a id="section-pandas-io-sql-is-list-like"></a>

## [`pandas.io.sql.is_list_like`](../../modules/pandas.io.sql.md#io-sql-is-list-like)

- [ ] <a id="io-sql-is-list-like-allow-sets-false"></a>`pandas.io.sql.is_list_like(allow_sets=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-sql-is-list-like-allow-sets-true"></a>`pandas.io.sql.is_list_like(allow_sets=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-sql-isna"></a>

## [`pandas.io.sql.isna`](../../modules/pandas.io.sql.md#io-sql-isna)

- [ ] <a id="io-sql-isna-obj-false"></a>`pandas.io.sql.isna(obj=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration
- [ ] <a id="io-sql-isna-obj-true"></a>`pandas.io.sql.isna(obj=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration

<a id="section-pandas-io-sql-pandassql-builder"></a>

## [`pandas.io.sql.pandasSQL_builder`](../../modules/pandas.io.sql.md#io-sql-pandassql-builder)

- [ ] <a id="io-sql-pandassql-builder-need-transaction-false"></a>`pandas.io.sql.pandasSQL_builder(need_transaction=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-sql-pandassql-builder-need-transaction-true"></a>`pandas.io.sql.pandasSQL_builder(need_transaction=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-sql-read-sql"></a>

## [`pandas.io.sql.read_sql`](../../modules/pandas.io.sql.md#io-sql-read-sql)

- [ ] <a id="io-sql-read-sql-coerce-float-false"></a>`pandas.io.sql.read_sql(coerce_float=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-sql-read-sql-coerce-float-true"></a>`pandas.io.sql.read_sql(coerce_float=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-sql-read-sql-dtype-backend-numpy-nullable"></a>`pandas.io.sql.read_sql(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration
- [ ] <a id="io-sql-read-sql-dtype-backend-pyarrow"></a>`pandas.io.sql.read_sql(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration

<a id="section-pandas-io-sql-read-sql-query"></a>

## [`pandas.io.sql.read_sql_query`](../../modules/pandas.io.sql.md#io-sql-read-sql-query)

- [ ] <a id="io-sql-read-sql-query-coerce-float-false"></a>`pandas.io.sql.read_sql_query(coerce_float=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-sql-read-sql-query-coerce-float-true"></a>`pandas.io.sql.read_sql_query(coerce_float=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-sql-read-sql-query-dtype-backend-numpy-nullable"></a>`pandas.io.sql.read_sql_query(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration
- [ ] <a id="io-sql-read-sql-query-dtype-backend-pyarrow"></a>`pandas.io.sql.read_sql_query(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration

<a id="section-pandas-io-sql-read-sql-table"></a>

## [`pandas.io.sql.read_sql_table`](../../modules/pandas.io.sql.md#io-sql-read-sql-table)

- [ ] <a id="io-sql-read-sql-table-coerce-float-false"></a>`pandas.io.sql.read_sql_table(coerce_float=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-sql-read-sql-table-coerce-float-true"></a>`pandas.io.sql.read_sql_table(coerce_float=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-sql-read-sql-table-dtype-backend-numpy-nullable"></a>`pandas.io.sql.read_sql_table(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration
- [ ] <a id="io-sql-read-sql-table-dtype-backend-pyarrow"></a>`pandas.io.sql.read_sql_table(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration

<a id="section-pandas-io-sql-to-datetime"></a>

## [`pandas.io.sql.to_datetime`](../../modules/pandas.io.sql.md#io-sql-to-datetime)

- [ ] <a id="io-sql-to-datetime-cache-false"></a>`pandas.io.sql.to_datetime(cache=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-sql-to-datetime-cache-true"></a>`pandas.io.sql.to_datetime(cache=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-sql-to-datetime-dayfirst-false"></a>`pandas.io.sql.to_datetime(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, declaration
- [ ] <a id="io-sql-to-datetime-dayfirst-true"></a>`pandas.io.sql.to_datetime(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, declaration
- [ ] <a id="io-sql-to-datetime-errors-coerce"></a>`pandas.io.sql.to_datetime(errors='coerce')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-sql-to-datetime-errors-raise"></a>`pandas.io.sql.to_datetime(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-sql-to-datetime-exact-false"></a>`pandas.io.sql.to_datetime(exact=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration
- [ ] <a id="io-sql-to-datetime-exact-true"></a>`pandas.io.sql.to_datetime(exact=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration
- [ ] <a id="io-sql-to-datetime-utc-false"></a>`pandas.io.sql.to_datetime(utc=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-sql-to-datetime-utc-true"></a>`pandas.io.sql.to_datetime(utc=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-sql-to-datetime-yearfirst-false"></a>`pandas.io.sql.to_datetime(yearfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, declaration
- [ ] <a id="io-sql-to-datetime-yearfirst-true"></a>`pandas.io.sql.to_datetime(yearfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, declaration

<a id="section-pandas-io-sql-to-sql"></a>

## [`pandas.io.sql.to_sql`](../../modules/pandas.io.sql.md#io-sql-to-sql)

- [ ] <a id="io-sql-to-sql-if-exists-append"></a>`pandas.io.sql.to_sql(if_exists='append')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-sql-to-sql-if-exists-delete-rows"></a>`pandas.io.sql.to_sql(if_exists='delete_rows')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-sql-to-sql-if-exists-fail"></a>`pandas.io.sql.to_sql(if_exists='fail')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-sql-to-sql-if-exists-replace"></a>`pandas.io.sql.to_sql(if_exists='replace')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-sql-to-sql-index-false"></a>`pandas.io.sql.to_sql(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-sql-to-sql-index-true"></a>`pandas.io.sql.to_sql(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-sql-to-sql-method-multi"></a>`pandas.io.sql.to_sql(method='multi')` Use an isolated transaction. Check identifier quoting, type mapping, index columns, conflict handling and rollback. annotation
- [ ] <a id="io-sql-to-sql-method-none"></a>`pandas.io.sql.to_sql(method=None)` Use an isolated transaction. Check identifier quoting, type mapping, index columns, conflict handling and rollback. annotation

<a id="section-pandas-io-stata-categorical"></a>

## [`pandas.io.stata.Categorical`](../../modules/pandas.io.stata.md#io-stata-categorical)

- [ ] <a id="io-stata-categorical-copy-false"></a>`pandas.io.stata.Categorical(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-stata-categorical-copy-true"></a>`pandas.io.stata.Categorical(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-stata-categoricaldtype"></a>

## [`pandas.io.stata.CategoricalDtype`](../../modules/pandas.io.stata.md#io-stata-categoricaldtype)

- [ ] <a id="io-stata-categoricaldtype-ordered-false"></a>`pandas.io.stata.CategoricalDtype(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-stata-categoricaldtype-ordered-true"></a>`pandas.io.stata.CategoricalDtype(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-stata-dataframe"></a>

## [`pandas.io.stata.DataFrame`](../../modules/pandas.io.stata.md#io-stata-dataframe)

- [ ] <a id="io-stata-dataframe-copy-false"></a>`pandas.io.stata.DataFrame(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-stata-dataframe-copy-none"></a>`pandas.io.stata.DataFrame(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-stata-dataframe-copy-true"></a>`pandas.io.stata.DataFrame(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-stata-datetimeindex"></a>

## [`pandas.io.stata.DatetimeIndex`](../../modules/pandas.io.stata.md#io-stata-datetimeindex)

- [ ] <a id="io-stata-datetimeindex-ambiguous-nat"></a>`pandas.io.stata.DatetimeIndex(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-stata-datetimeindex-ambiguous-infer"></a>`pandas.io.stata.DatetimeIndex(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-stata-datetimeindex-ambiguous-raise"></a>`pandas.io.stata.DatetimeIndex(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-stata-datetimeindex-ambiguous-false"></a>`pandas.io.stata.DatetimeIndex(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-stata-datetimeindex-ambiguous-true"></a>`pandas.io.stata.DatetimeIndex(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="io-stata-datetimeindex-copy-false"></a>`pandas.io.stata.DatetimeIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-stata-datetimeindex-copy-none"></a>`pandas.io.stata.DatetimeIndex(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-stata-datetimeindex-copy-true"></a>`pandas.io.stata.DatetimeIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-stata-datetimeindex-dayfirst-false"></a>`pandas.io.stata.DatetimeIndex(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-stata-datetimeindex-dayfirst-true"></a>`pandas.io.stata.DatetimeIndex(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-stata-datetimeindex-yearfirst-false"></a>`pandas.io.stata.DatetimeIndex(yearfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-stata-datetimeindex-yearfirst-true"></a>`pandas.io.stata.DatetimeIndex(yearfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation

<a id="section-pandas-io-stata-index"></a>

## [`pandas.io.stata.Index`](../../modules/pandas.io.stata.md#io-stata-index)

- [ ] <a id="io-stata-index-copy-false"></a>`pandas.io.stata.Index(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-stata-index-copy-none"></a>`pandas.io.stata.Index(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-stata-index-copy-true"></a>`pandas.io.stata.Index(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-stata-index-tupleize-cols-false"></a>`pandas.io.stata.Index(tupleize_cols=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-stata-index-tupleize-cols-true"></a>`pandas.io.stata.Index(tupleize_cols=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-stata-rangeindex"></a>

## [`pandas.io.stata.RangeIndex`](../../modules/pandas.io.stata.md#io-stata-rangeindex)

- [ ] <a id="io-stata-rangeindex-copy-false"></a>`pandas.io.stata.RangeIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="io-stata-rangeindex-copy-true"></a>`pandas.io.stata.RangeIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-io-stata-series"></a>

## [`pandas.io.stata.Series`](../../modules/pandas.io.stata.md#io-stata-series)

- [ ] <a id="io-stata-series-copy-false"></a>`pandas.io.stata.Series(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-stata-series-copy-none"></a>`pandas.io.stata.Series(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="io-stata-series-copy-true"></a>`pandas.io.stata.Series(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-io-stata-statanoncatvaluelabel"></a>

## [`pandas.io.stata.StataNonCatValueLabel`](../../modules/pandas.io.stata.md#io-stata-statanoncatvaluelabel)

- [ ] <a id="io-stata-statanoncatvaluelabel-encoding-latin-1"></a>`pandas.io.stata.StataNonCatValueLabel(encoding='latin-1')` Round trip non-ASCII text. Check malformed input, replacement policy and buffer type. annotation
- [ ] <a id="io-stata-statanoncatvaluelabel-encoding-utf-8"></a>`pandas.io.stata.StataNonCatValueLabel(encoding='utf-8')` Round trip non-ASCII text. Check malformed input, replacement policy and buffer type. annotation

<a id="section-pandas-io-stata-statavaluelabel"></a>

## [`pandas.io.stata.StataValueLabel`](../../modules/pandas.io.stata.md#io-stata-statavaluelabel)

- [ ] <a id="io-stata-statavaluelabel-encoding-latin-1"></a>`pandas.io.stata.StataValueLabel(encoding='latin-1')` Round trip non-ASCII text. Check malformed input, replacement policy and buffer type. annotation
- [ ] <a id="io-stata-statavaluelabel-encoding-utf-8"></a>`pandas.io.stata.StataValueLabel(encoding='utf-8')` Round trip non-ASCII text. Check malformed input, replacement policy and buffer type. annotation

<a id="section-pandas-io-stata-statawriter117"></a>

## [`pandas.io.stata.StataWriter117`](../../modules/pandas.io.stata.md#io-stata-statawriter117)

- [ ] <a id="io-stata-statawriter117-compression-bz2"></a>`pandas.io.stata.StataWriter117(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-statawriter117-compression-gzip"></a>`pandas.io.stata.StataWriter117(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-statawriter117-compression-infer"></a>`pandas.io.stata.StataWriter117(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-statawriter117-compression-tar"></a>`pandas.io.stata.StataWriter117(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-statawriter117-compression-xz"></a>`pandas.io.stata.StataWriter117(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-statawriter117-compression-zip"></a>`pandas.io.stata.StataWriter117(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-statawriter117-compression-zstd"></a>`pandas.io.stata.StataWriter117(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-statawriter117-write-index-false"></a>`pandas.io.stata.StataWriter117(write_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-stata-statawriter117-write-index-true"></a>`pandas.io.stata.StataWriter117(write_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-stata-statawriterutf8"></a>

## [`pandas.io.stata.StataWriterUTF8`](../../modules/pandas.io.stata.md#io-stata-statawriterutf8)

- [ ] <a id="io-stata-statawriterutf8-compression-bz2"></a>`pandas.io.stata.StataWriterUTF8(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-statawriterutf8-compression-gzip"></a>`pandas.io.stata.StataWriterUTF8(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-statawriterutf8-compression-infer"></a>`pandas.io.stata.StataWriterUTF8(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-statawriterutf8-compression-tar"></a>`pandas.io.stata.StataWriterUTF8(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-statawriterutf8-compression-xz"></a>`pandas.io.stata.StataWriterUTF8(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-statawriterutf8-compression-zip"></a>`pandas.io.stata.StataWriterUTF8(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-statawriterutf8-compression-zstd"></a>`pandas.io.stata.StataWriterUTF8(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-statawriterutf8-write-index-false"></a>`pandas.io.stata.StataWriterUTF8(write_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-stata-statawriterutf8-write-index-true"></a>`pandas.io.stata.StataWriterUTF8(write_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-stata-get-handle"></a>

## [`pandas.io.stata.get_handle`](../../modules/pandas.io.stata.md#io-stata-get-handle)

- [ ] <a id="io-stata-get-handle-compression-bz2"></a>`pandas.io.stata.get_handle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-stata-get-handle-compression-gzip"></a>`pandas.io.stata.get_handle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-stata-get-handle-compression-infer"></a>`pandas.io.stata.get_handle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-stata-get-handle-compression-tar"></a>`pandas.io.stata.get_handle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-stata-get-handle-compression-xz"></a>`pandas.io.stata.get_handle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-stata-get-handle-compression-zip"></a>`pandas.io.stata.get_handle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-stata-get-handle-compression-zstd"></a>`pandas.io.stata.get_handle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-stata-get-handle-compression-none"></a>`pandas.io.stata.get_handle(compression=None)` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-get-handle-is-text-false"></a>`pandas.io.stata.get_handle(is_text=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-stata-get-handle-is-text-true"></a>`pandas.io.stata.get_handle(is_text=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-stata-get-handle-memory-map-false"></a>`pandas.io.stata.get_handle(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-stata-get-handle-memory-map-true"></a>`pandas.io.stata.get_handle(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-stata-infer-dtype"></a>

## [`pandas.io.stata.infer_dtype`](../../modules/pandas.io.stata.md#io-stata-infer-dtype)

- [ ] <a id="io-stata-infer-dtype-skipna-false"></a>`pandas.io.stata.infer_dtype(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration
- [ ] <a id="io-stata-infer-dtype-skipna-true"></a>`pandas.io.stata.infer_dtype(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration

<a id="section-pandas-io-stata-isna"></a>

## [`pandas.io.stata.isna`](../../modules/pandas.io.stata.md#io-stata-isna)

- [ ] <a id="io-stata-isna-obj-false"></a>`pandas.io.stata.isna(obj=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration
- [ ] <a id="io-stata-isna-obj-true"></a>`pandas.io.stata.isna(obj=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration

<a id="section-pandas-io-stata-read-stata"></a>

## [`pandas.io.stata.read_stata`](../../modules/pandas.io.stata.md#io-stata-read-stata)

- [ ] <a id="io-stata-read-stata-compression-bz2"></a>`pandas.io.stata.read_stata(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-read-stata-compression-gzip"></a>`pandas.io.stata.read_stata(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-read-stata-compression-infer"></a>`pandas.io.stata.read_stata(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-read-stata-compression-tar"></a>`pandas.io.stata.read_stata(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-read-stata-compression-xz"></a>`pandas.io.stata.read_stata(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-read-stata-compression-zip"></a>`pandas.io.stata.read_stata(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-read-stata-compression-zstd"></a>`pandas.io.stata.read_stata(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-stata-read-stata-convert-categoricals-false"></a>`pandas.io.stata.read_stata(convert_categoricals=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-stata-read-stata-convert-categoricals-true"></a>`pandas.io.stata.read_stata(convert_categoricals=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-stata-read-stata-convert-dates-false"></a>`pandas.io.stata.read_stata(convert_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-stata-read-stata-convert-dates-true"></a>`pandas.io.stata.read_stata(convert_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-stata-read-stata-convert-missing-false"></a>`pandas.io.stata.read_stata(convert_missing=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-stata-read-stata-convert-missing-true"></a>`pandas.io.stata.read_stata(convert_missing=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-stata-read-stata-iterator-false"></a>`pandas.io.stata.read_stata(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default
- [ ] <a id="io-stata-read-stata-iterator-true"></a>`pandas.io.stata.read_stata(iterator=True)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default
- [ ] <a id="io-stata-read-stata-order-categoricals-false"></a>`pandas.io.stata.read_stata(order_categoricals=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-stata-read-stata-order-categoricals-true"></a>`pandas.io.stata.read_stata(order_categoricals=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-stata-read-stata-preserve-dtypes-false"></a>`pandas.io.stata.read_stata(preserve_dtypes=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-stata-read-stata-preserve-dtypes-true"></a>`pandas.io.stata.read_stata(preserve_dtypes=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-stata-to-datetime"></a>

## [`pandas.io.stata.to_datetime`](../../modules/pandas.io.stata.md#io-stata-to-datetime)

- [ ] <a id="io-stata-to-datetime-cache-false"></a>`pandas.io.stata.to_datetime(cache=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-stata-to-datetime-cache-true"></a>`pandas.io.stata.to_datetime(cache=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-stata-to-datetime-dayfirst-false"></a>`pandas.io.stata.to_datetime(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, declaration
- [ ] <a id="io-stata-to-datetime-dayfirst-true"></a>`pandas.io.stata.to_datetime(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, declaration
- [ ] <a id="io-stata-to-datetime-errors-coerce"></a>`pandas.io.stata.to_datetime(errors='coerce')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-stata-to-datetime-errors-raise"></a>`pandas.io.stata.to_datetime(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-stata-to-datetime-exact-false"></a>`pandas.io.stata.to_datetime(exact=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration
- [ ] <a id="io-stata-to-datetime-exact-true"></a>`pandas.io.stata.to_datetime(exact=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration
- [ ] <a id="io-stata-to-datetime-utc-false"></a>`pandas.io.stata.to_datetime(utc=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-stata-to-datetime-utc-true"></a>`pandas.io.stata.to_datetime(utc=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-stata-to-datetime-yearfirst-false"></a>`pandas.io.stata.to_datetime(yearfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, declaration
- [ ] <a id="io-stata-to-datetime-yearfirst-true"></a>`pandas.io.stata.to_datetime(yearfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, declaration

<a id="section-pandas-io-xml-check-dtype-backend"></a>

## [`pandas.io.xml.check_dtype_backend`](../../modules/pandas.io.xml.md#io-xml-check-dtype-backend)

- [ ] <a id="io-xml-check-dtype-backend-dtype-backend-numpy-nullable"></a>`pandas.io.xml.check_dtype_backend(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-xml-check-dtype-backend-dtype-backend-pyarrow"></a>`pandas.io.xml.check_dtype_backend(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation

<a id="section-pandas-io-xml-get-data-from-filepath"></a>

## [`pandas.io.xml.get_data_from_filepath`](../../modules/pandas.io.xml.md#io-xml-get-data-from-filepath)

- [ ] <a id="io-xml-get-data-from-filepath-compression-bz2"></a>`pandas.io.xml.get_data_from_filepath(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-xml-get-data-from-filepath-compression-gzip"></a>`pandas.io.xml.get_data_from_filepath(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-xml-get-data-from-filepath-compression-infer"></a>`pandas.io.xml.get_data_from_filepath(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-xml-get-data-from-filepath-compression-tar"></a>`pandas.io.xml.get_data_from_filepath(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-xml-get-data-from-filepath-compression-xz"></a>`pandas.io.xml.get_data_from_filepath(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-xml-get-data-from-filepath-compression-zip"></a>`pandas.io.xml.get_data_from_filepath(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-xml-get-data-from-filepath-compression-zstd"></a>`pandas.io.xml.get_data_from_filepath(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation

<a id="section-pandas-io-xml-get-handle"></a>

## [`pandas.io.xml.get_handle`](../../modules/pandas.io.xml.md#io-xml-get-handle)

- [ ] <a id="io-xml-get-handle-compression-bz2"></a>`pandas.io.xml.get_handle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-xml-get-handle-compression-gzip"></a>`pandas.io.xml.get_handle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-xml-get-handle-compression-infer"></a>`pandas.io.xml.get_handle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-xml-get-handle-compression-tar"></a>`pandas.io.xml.get_handle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-xml-get-handle-compression-xz"></a>`pandas.io.xml.get_handle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-xml-get-handle-compression-zip"></a>`pandas.io.xml.get_handle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-xml-get-handle-compression-zstd"></a>`pandas.io.xml.get_handle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-xml-get-handle-compression-none"></a>`pandas.io.xml.get_handle(compression=None)` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-xml-get-handle-is-text-false"></a>`pandas.io.xml.get_handle(is_text=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-xml-get-handle-is-text-true"></a>`pandas.io.xml.get_handle(is_text=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-xml-get-handle-memory-map-false"></a>`pandas.io.xml.get_handle(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-xml-get-handle-memory-map-true"></a>`pandas.io.xml.get_handle(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-xml-import-optional-dependency"></a>

## [`pandas.io.xml.import_optional_dependency`](../../modules/pandas.io.xml.md#io-xml-import-optional-dependency)

- [ ] <a id="io-xml-import-optional-dependency-errors-ignore"></a>`pandas.io.xml.import_optional_dependency(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-xml-import-optional-dependency-errors-raise"></a>`pandas.io.xml.import_optional_dependency(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="io-xml-import-optional-dependency-errors-warn"></a>`pandas.io.xml.import_optional_dependency(errors='warn')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration

<a id="section-pandas-io-xml-is-list-like"></a>

## [`pandas.io.xml.is_list_like`](../../modules/pandas.io.xml.md#io-xml-is-list-like)

- [ ] <a id="io-xml-is-list-like-allow-sets-false"></a>`pandas.io.xml.is_list_like(allow_sets=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-xml-is-list-like-allow-sets-true"></a>`pandas.io.xml.is_list_like(allow_sets=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-xml-read-xml"></a>

## [`pandas.io.xml.read_xml`](../../modules/pandas.io.xml.md#io-xml-read-xml)

- [ ] <a id="io-xml-read-xml-attrs-only-false"></a>`pandas.io.xml.read_xml(attrs_only=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-xml-read-xml-attrs-only-true"></a>`pandas.io.xml.read_xml(attrs_only=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-xml-read-xml-compression-bz2"></a>`pandas.io.xml.read_xml(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-xml-read-xml-compression-gzip"></a>`pandas.io.xml.read_xml(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-xml-read-xml-compression-infer"></a>`pandas.io.xml.read_xml(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-xml-read-xml-compression-tar"></a>`pandas.io.xml.read_xml(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-xml-read-xml-compression-xz"></a>`pandas.io.xml.read_xml(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-xml-read-xml-compression-zip"></a>`pandas.io.xml.read_xml(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-xml-read-xml-compression-zstd"></a>`pandas.io.xml.read_xml(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-xml-read-xml-dtype-backend-numpy-nullable"></a>`pandas.io.xml.read_xml(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-xml-read-xml-dtype-backend-pyarrow"></a>`pandas.io.xml.read_xml(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-xml-read-xml-elems-only-false"></a>`pandas.io.xml.read_xml(elems_only=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-xml-read-xml-elems-only-true"></a>`pandas.io.xml.read_xml(elems_only=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-xml-read-xml-parse-dates-false"></a>`pandas.io.xml.read_xml(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-xml-read-xml-parse-dates-none"></a>`pandas.io.xml.read_xml(parse_dates=None)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-xml-read-xml-parse-dates-true"></a>`pandas.io.xml.read_xml(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-xml-read-xml-parser-etree"></a>`pandas.io.xml.read_xml(parser='etree')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-xml-read-xml-parser-lxml"></a>`pandas.io.xml.read_xml(parser='lxml')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-io-xml-stringify-path"></a>

## [`pandas.io.xml.stringify_path`](../../modules/pandas.io.xml.md#io-xml-stringify-path)

- [ ] <a id="io-xml-stringify-path-convert-file-like-false"></a>`pandas.io.xml.stringify_path(convert_file_like=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-xml-stringify-path-convert-file-like-true"></a>`pandas.io.xml.stringify_path(convert_file_like=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-tseries-frequencies-datetimetzdtype"></a>

## [`pandas.tseries.frequencies.DatetimeTZDtype`](../../modules/pandas.tseries.frequencies.md#tseries-frequencies-datetimetzdtype)

- [ ] <a id="tseries-frequencies-datetimetzdtype-unit-ms"></a>`pandas.tseries.frequencies.DatetimeTZDtype(unit='ms')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="tseries-frequencies-datetimetzdtype-unit-ns"></a>`pandas.tseries.frequencies.DatetimeTZDtype(unit='ns')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="tseries-frequencies-datetimetzdtype-unit-s"></a>`pandas.tseries.frequencies.DatetimeTZDtype(unit='s')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="tseries-frequencies-datetimetzdtype-unit-us"></a>`pandas.tseries.frequencies.DatetimeTZDtype(unit='us')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation

<a id="section-pandas-tseries-holiday-datetimeindex"></a>

## [`pandas.tseries.holiday.DatetimeIndex`](../../modules/pandas.tseries.holiday.md#tseries-holiday-datetimeindex)

- [ ] <a id="tseries-holiday-datetimeindex-ambiguous-nat"></a>`pandas.tseries.holiday.DatetimeIndex(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="tseries-holiday-datetimeindex-ambiguous-infer"></a>`pandas.tseries.holiday.DatetimeIndex(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="tseries-holiday-datetimeindex-ambiguous-raise"></a>`pandas.tseries.holiday.DatetimeIndex(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="tseries-holiday-datetimeindex-ambiguous-false"></a>`pandas.tseries.holiday.DatetimeIndex(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="tseries-holiday-datetimeindex-ambiguous-true"></a>`pandas.tseries.holiday.DatetimeIndex(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="tseries-holiday-datetimeindex-copy-false"></a>`pandas.tseries.holiday.DatetimeIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="tseries-holiday-datetimeindex-copy-none"></a>`pandas.tseries.holiday.DatetimeIndex(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="tseries-holiday-datetimeindex-copy-true"></a>`pandas.tseries.holiday.DatetimeIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="tseries-holiday-datetimeindex-dayfirst-false"></a>`pandas.tseries.holiday.DatetimeIndex(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="tseries-holiday-datetimeindex-dayfirst-true"></a>`pandas.tseries.holiday.DatetimeIndex(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="tseries-holiday-datetimeindex-yearfirst-false"></a>`pandas.tseries.holiday.DatetimeIndex(yearfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="tseries-holiday-datetimeindex-yearfirst-true"></a>`pandas.tseries.holiday.DatetimeIndex(yearfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation

<a id="section-pandas-tseries-holiday-series"></a>

## [`pandas.tseries.holiday.Series`](../../modules/pandas.tseries.holiday.md#tseries-holiday-series)

- [ ] <a id="tseries-holiday-series-copy-false"></a>`pandas.tseries.holiday.Series(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="tseries-holiday-series-copy-none"></a>`pandas.tseries.holiday.Series(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="tseries-holiday-series-copy-true"></a>`pandas.tseries.holiday.Series(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-tseries-holiday-concat"></a>

## [`pandas.tseries.holiday.concat`](../../modules/pandas.tseries.holiday.md#tseries-holiday-concat)

- [ ] <a id="tseries-holiday-concat-axis-columns"></a>`pandas.tseries.holiday.concat(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="tseries-holiday-concat-axis-index"></a>`pandas.tseries.holiday.concat(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="tseries-holiday-concat-axis-rows"></a>`pandas.tseries.holiday.concat(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="tseries-holiday-concat-axis-0"></a>`pandas.tseries.holiday.concat(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. declaration
- [ ] <a id="tseries-holiday-concat-axis-1"></a>`pandas.tseries.holiday.concat(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. declaration
- [ ] <a id="tseries-holiday-concat-copy-false"></a>`pandas.tseries.holiday.concat(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, declaration
- [ ] <a id="tseries-holiday-concat-copy-true"></a>`pandas.tseries.holiday.concat(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, declaration
- [ ] <a id="tseries-holiday-concat-ignore-index-false"></a>`pandas.tseries.holiday.concat(ignore_index=False)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration
- [ ] <a id="tseries-holiday-concat-ignore-index-true"></a>`pandas.tseries.holiday.concat(ignore_index=True)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration
- [ ] <a id="tseries-holiday-concat-sort-false"></a>`pandas.tseries.holiday.concat(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, declaration
- [ ] <a id="tseries-holiday-concat-sort-true"></a>`pandas.tseries.holiday.concat(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, declaration
- [ ] <a id="tseries-holiday-concat-union-categories-false"></a>`pandas.tseries.holiday.concat(union_categories=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="tseries-holiday-concat-union-categories-true"></a>`pandas.tseries.holiday.concat(union_categories=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="tseries-holiday-concat-verify-integrity-false"></a>`pandas.tseries.holiday.concat(verify_integrity=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="tseries-holiday-concat-verify-integrity-true"></a>`pandas.tseries.holiday.concat(verify_integrity=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-tseries-holiday-date-range"></a>

## [`pandas.tseries.holiday.date_range`](../../modules/pandas.tseries.holiday.md#tseries-holiday-date-range)

- [ ] <a id="tseries-holiday-date-range-ambiguous-nat"></a>`pandas.tseries.holiday.date_range(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="tseries-holiday-date-range-ambiguous-infer"></a>`pandas.tseries.holiday.date_range(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="tseries-holiday-date-range-ambiguous-raise"></a>`pandas.tseries.holiday.date_range(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="tseries-holiday-date-range-ambiguous-false"></a>`pandas.tseries.holiday.date_range(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="tseries-holiday-date-range-ambiguous-true"></a>`pandas.tseries.holiday.date_range(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="tseries-holiday-date-range-inclusive-both"></a>`pandas.tseries.holiday.date_range(inclusive='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="tseries-holiday-date-range-inclusive-left"></a>`pandas.tseries.holiday.date_range(inclusive='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="tseries-holiday-date-range-inclusive-neither"></a>`pandas.tseries.holiday.date_range(inclusive='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="tseries-holiday-date-range-inclusive-right"></a>`pandas.tseries.holiday.date_range(inclusive='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="tseries-holiday-date-range-nonexistent-nat"></a>`pandas.tseries.holiday.date_range(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="tseries-holiday-date-range-nonexistent-raise"></a>`pandas.tseries.holiday.date_range(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="tseries-holiday-date-range-nonexistent-shift-backward"></a>`pandas.tseries.holiday.date_range(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="tseries-holiday-date-range-nonexistent-shift-forward"></a>`pandas.tseries.holiday.date_range(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="tseries-holiday-date-range-normalize-false"></a>`pandas.tseries.holiday.date_range(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. annotation, boolean default
- [ ] <a id="tseries-holiday-date-range-normalize-true"></a>`pandas.tseries.holiday.date_range(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. annotation, boolean default
- [ ] <a id="tseries-holiday-date-range-unit-ms"></a>`pandas.tseries.holiday.date_range(unit='ms')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="tseries-holiday-date-range-unit-ns"></a>`pandas.tseries.holiday.date_range(unit='ns')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="tseries-holiday-date-range-unit-s"></a>`pandas.tseries.holiday.date_range(unit='s')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="tseries-holiday-date-range-unit-us"></a>`pandas.tseries.holiday.date_range(unit='us')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="tseries-holiday-date-range-unit-none"></a>`pandas.tseries.holiday.date_range(unit=None)` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
