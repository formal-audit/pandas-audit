# Parameter choices for Other members in io.parsers

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

[io.parsers.TextParser](#section-pandas-io-parsers-textparser) · [io.parsers.read_csv](#section-pandas-io-parsers-read-csv) · [io.parsers.read_fwf](#section-pandas-io-parsers-read-fwf) · [io.parsers.read_table](#section-pandas-io-parsers-read-table)

<a id="section-pandas-io-parsers-textparser"></a>

## [`pandas.io.parsers.TextParser`](../../modules/pandas.io.parsers.md#io-parsers-textparser)

- [ ] <a id="io-parsers-textparser-has-index-names-false"></a>`pandas.io.parsers.TextParser(has_index_names=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-parsers-textparser-has-index-names-true"></a>`pandas.io.parsers.TextParser(has_index_names=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-parsers-textparser-keep-default-na-false"></a>`pandas.io.parsers.TextParser(keep_default_na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-parsers-textparser-keep-default-na-true"></a>`pandas.io.parsers.TextParser(keep_default_na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-parsers-textparser-parse-dates-false"></a>`pandas.io.parsers.TextParser(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. docstring
- [ ] <a id="io-parsers-textparser-parse-dates-true"></a>`pandas.io.parsers.TextParser(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. docstring

<a id="section-pandas-io-parsers-read-csv"></a>

## [`pandas.io.parsers.read_csv`](../../modules/pandas.io.parsers.md#io-parsers-read-csv)

- [ ] <a id="io-parsers-read-csv-cache-dates-false"></a>`pandas.io.parsers.read_csv(cache_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-csv-cache-dates-true"></a>`pandas.io.parsers.read_csv(cache_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-csv-compression-bz2"></a>`pandas.io.parsers.read_csv(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-read-csv-compression-gzip"></a>`pandas.io.parsers.read_csv(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-read-csv-compression-infer"></a>`pandas.io.parsers.read_csv(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-read-csv-compression-tar"></a>`pandas.io.parsers.read_csv(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-read-csv-compression-xz"></a>`pandas.io.parsers.read_csv(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-read-csv-compression-zip"></a>`pandas.io.parsers.read_csv(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-read-csv-compression-zstd"></a>`pandas.io.parsers.read_csv(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-read-csv-dayfirst-false"></a>`pandas.io.parsers.read_csv(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default
- [ ] <a id="io-parsers-read-csv-dayfirst-true"></a>`pandas.io.parsers.read_csv(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default
- [ ] <a id="io-parsers-read-csv-doublequote-false"></a>`pandas.io.parsers.read_csv(doublequote=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-csv-doublequote-true"></a>`pandas.io.parsers.read_csv(doublequote=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-csv-dtype-backend-numpy-nullable"></a>`pandas.io.parsers.read_csv(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-parsers-read-csv-dtype-backend-pyarrow"></a>`pandas.io.parsers.read_csv(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-parsers-read-csv-engine-c"></a>`pandas.io.parsers.read_csv(engine='c')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-read-csv-engine-pyarrow"></a>`pandas.io.parsers.read_csv(engine='pyarrow')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-read-csv-engine-python"></a>`pandas.io.parsers.read_csv(engine='python')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-read-csv-engine-python-fwf"></a>`pandas.io.parsers.read_csv(engine='python-fwf')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-read-csv-engine-none"></a>`pandas.io.parsers.read_csv(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-read-csv-float-precision-high"></a>`pandas.io.parsers.read_csv(float_precision='high')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-read-csv-float-precision-legacy"></a>`pandas.io.parsers.read_csv(float_precision='legacy')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-read-csv-float-precision-round-trip"></a>`pandas.io.parsers.read_csv(float_precision='round_trip')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-read-csv-float-precision-none"></a>`pandas.io.parsers.read_csv(float_precision=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-read-csv-header-infer"></a>`pandas.io.parsers.read_csv(header='infer')` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-read-csv-index-col-false"></a>`pandas.io.parsers.read_csv(index_col=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-read-csv-index-col-none"></a>`pandas.io.parsers.read_csv(index_col=None)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-read-csv-iterator-false"></a>`pandas.io.parsers.read_csv(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration
- [ ] <a id="io-parsers-read-csv-iterator-true"></a>`pandas.io.parsers.read_csv(iterator=True)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration
- [ ] <a id="io-parsers-read-csv-keep-default-na-false"></a>`pandas.io.parsers.read_csv(keep_default_na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-csv-keep-default-na-true"></a>`pandas.io.parsers.read_csv(keep_default_na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-csv-low-memory-false"></a>`pandas.io.parsers.read_csv(low_memory=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-csv-low-memory-true"></a>`pandas.io.parsers.read_csv(low_memory=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-csv-memory-map-false"></a>`pandas.io.parsers.read_csv(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-csv-memory-map-true"></a>`pandas.io.parsers.read_csv(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-csv-na-filter-false"></a>`pandas.io.parsers.read_csv(na_filter=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-csv-na-filter-true"></a>`pandas.io.parsers.read_csv(na_filter=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-csv-on-bad-lines-error"></a>`pandas.io.parsers.read_csv(on_bad_lines='error')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-parsers-read-csv-on-bad-lines-skip"></a>`pandas.io.parsers.read_csv(on_bad_lines='skip')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-parsers-read-csv-on-bad-lines-warn"></a>`pandas.io.parsers.read_csv(on_bad_lines='warn')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-parsers-read-csv-parse-dates-false"></a>`pandas.io.parsers.read_csv(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-parsers-read-csv-parse-dates-none"></a>`pandas.io.parsers.read_csv(parse_dates=None)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-parsers-read-csv-parse-dates-true"></a>`pandas.io.parsers.read_csv(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-parsers-read-csv-quoting-0"></a>`pandas.io.parsers.read_csv(quoting=0)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-parsers-read-csv-quoting-1"></a>`pandas.io.parsers.read_csv(quoting=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-parsers-read-csv-quoting-2"></a>`pandas.io.parsers.read_csv(quoting=2)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-parsers-read-csv-quoting-3"></a>`pandas.io.parsers.read_csv(quoting=3)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-parsers-read-csv-skip-blank-lines-false"></a>`pandas.io.parsers.read_csv(skip_blank_lines=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-csv-skip-blank-lines-true"></a>`pandas.io.parsers.read_csv(skip_blank_lines=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-csv-skipinitialspace-false"></a>`pandas.io.parsers.read_csv(skipinitialspace=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-csv-skipinitialspace-true"></a>`pandas.io.parsers.read_csv(skipinitialspace=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-parsers-read-fwf"></a>

## [`pandas.io.parsers.read_fwf`](../../modules/pandas.io.parsers.md#io-parsers-read-fwf)

- [ ] <a id="io-parsers-read-fwf-colspecs-infer"></a>`pandas.io.parsers.read_fwf(colspecs='infer')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-parsers-read-fwf-iterator-false"></a>`pandas.io.parsers.read_fwf(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration
- [ ] <a id="io-parsers-read-fwf-iterator-true"></a>`pandas.io.parsers.read_fwf(iterator=True)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration

<a id="section-pandas-io-parsers-read-table"></a>

## [`pandas.io.parsers.read_table`](../../modules/pandas.io.parsers.md#io-parsers-read-table)

- [ ] <a id="io-parsers-read-table-cache-dates-false"></a>`pandas.io.parsers.read_table(cache_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-table-cache-dates-true"></a>`pandas.io.parsers.read_table(cache_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-table-compression-bz2"></a>`pandas.io.parsers.read_table(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-read-table-compression-gzip"></a>`pandas.io.parsers.read_table(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-read-table-compression-infer"></a>`pandas.io.parsers.read_table(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-read-table-compression-tar"></a>`pandas.io.parsers.read_table(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-read-table-compression-xz"></a>`pandas.io.parsers.read_table(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-read-table-compression-zip"></a>`pandas.io.parsers.read_table(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-read-table-compression-zstd"></a>`pandas.io.parsers.read_table(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-parsers-read-table-dayfirst-false"></a>`pandas.io.parsers.read_table(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default
- [ ] <a id="io-parsers-read-table-dayfirst-true"></a>`pandas.io.parsers.read_table(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default
- [ ] <a id="io-parsers-read-table-doublequote-false"></a>`pandas.io.parsers.read_table(doublequote=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-table-doublequote-true"></a>`pandas.io.parsers.read_table(doublequote=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-table-dtype-backend-numpy-nullable"></a>`pandas.io.parsers.read_table(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-parsers-read-table-dtype-backend-pyarrow"></a>`pandas.io.parsers.read_table(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-parsers-read-table-engine-c"></a>`pandas.io.parsers.read_table(engine='c')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-read-table-engine-pyarrow"></a>`pandas.io.parsers.read_table(engine='pyarrow')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-read-table-engine-python"></a>`pandas.io.parsers.read_table(engine='python')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-read-table-engine-python-fwf"></a>`pandas.io.parsers.read_table(engine='python-fwf')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-read-table-engine-none"></a>`pandas.io.parsers.read_table(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-parsers-read-table-float-precision-high"></a>`pandas.io.parsers.read_table(float_precision='high')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-read-table-float-precision-legacy"></a>`pandas.io.parsers.read_table(float_precision='legacy')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-read-table-float-precision-round-trip"></a>`pandas.io.parsers.read_table(float_precision='round_trip')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-read-table-float-precision-none"></a>`pandas.io.parsers.read_table(float_precision=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-parsers-read-table-header-infer"></a>`pandas.io.parsers.read_table(header='infer')` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-read-table-index-col-false"></a>`pandas.io.parsers.read_table(index_col=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-read-table-index-col-none"></a>`pandas.io.parsers.read_table(index_col=None)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-parsers-read-table-iterator-false"></a>`pandas.io.parsers.read_table(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration
- [ ] <a id="io-parsers-read-table-iterator-true"></a>`pandas.io.parsers.read_table(iterator=True)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration
- [ ] <a id="io-parsers-read-table-keep-default-na-false"></a>`pandas.io.parsers.read_table(keep_default_na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-table-keep-default-na-true"></a>`pandas.io.parsers.read_table(keep_default_na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-table-low-memory-false"></a>`pandas.io.parsers.read_table(low_memory=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-table-low-memory-true"></a>`pandas.io.parsers.read_table(low_memory=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-table-memory-map-false"></a>`pandas.io.parsers.read_table(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-table-memory-map-true"></a>`pandas.io.parsers.read_table(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-table-na-filter-false"></a>`pandas.io.parsers.read_table(na_filter=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-table-na-filter-true"></a>`pandas.io.parsers.read_table(na_filter=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-table-on-bad-lines-error"></a>`pandas.io.parsers.read_table(on_bad_lines='error')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-parsers-read-table-on-bad-lines-skip"></a>`pandas.io.parsers.read_table(on_bad_lines='skip')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-parsers-read-table-on-bad-lines-warn"></a>`pandas.io.parsers.read_table(on_bad_lines='warn')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-parsers-read-table-parse-dates-false"></a>`pandas.io.parsers.read_table(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-parsers-read-table-parse-dates-none"></a>`pandas.io.parsers.read_table(parse_dates=None)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-parsers-read-table-parse-dates-true"></a>`pandas.io.parsers.read_table(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-parsers-read-table-quoting-0"></a>`pandas.io.parsers.read_table(quoting=0)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-parsers-read-table-quoting-1"></a>`pandas.io.parsers.read_table(quoting=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-parsers-read-table-quoting-2"></a>`pandas.io.parsers.read_table(quoting=2)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-parsers-read-table-quoting-3"></a>`pandas.io.parsers.read_table(quoting=3)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-parsers-read-table-skip-blank-lines-false"></a>`pandas.io.parsers.read_table(skip_blank_lines=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-table-skip-blank-lines-true"></a>`pandas.io.parsers.read_table(skip_blank_lines=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-table-skipinitialspace-false"></a>`pandas.io.parsers.read_table(skipinitialspace=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-parsers-read-table-skipinitialspace-true"></a>`pandas.io.parsers.read_table(skipinitialspace=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
