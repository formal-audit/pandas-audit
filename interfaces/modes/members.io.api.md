# Parameter choices for Other members in io.api

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

[io.api.ExcelWriter](#section-pandas-io-api-excelwriter) · [io.api.HDFStore](#section-pandas-io-api-hdfstore) · [io.api.read_clipboard](#section-pandas-io-api-read-clipboard) · [io.api.read_csv](#section-pandas-io-api-read-csv) · [io.api.read_excel](#section-pandas-io-api-read-excel) · [io.api.read_feather](#section-pandas-io-api-read-feather) · [io.api.read_fwf](#section-pandas-io-api-read-fwf) · [io.api.read_hdf](#section-pandas-io-api-read-hdf) · [io.api.read_html](#section-pandas-io-api-read-html) · [io.api.read_iceberg](#section-pandas-io-api-read-iceberg) · [io.api.read_json](#section-pandas-io-api-read-json) · [io.api.read_orc](#section-pandas-io-api-read-orc) · [io.api.read_parquet](#section-pandas-io-api-read-parquet) · [io.api.read_pickle](#section-pandas-io-api-read-pickle) · [io.api.read_sas](#section-pandas-io-api-read-sas) · [io.api.read_spss](#section-pandas-io-api-read-spss) · [io.api.read_sql](#section-pandas-io-api-read-sql) · [io.api.read_sql_query](#section-pandas-io-api-read-sql-query) · [io.api.read_sql_table](#section-pandas-io-api-read-sql-table) · [io.api.read_stata](#section-pandas-io-api-read-stata) · [io.api.read_table](#section-pandas-io-api-read-table) · [io.api.read_xml](#section-pandas-io-api-read-xml) · [io.api.to_pickle](#section-pandas-io-api-to-pickle)

<a id="section-pandas-io-api-excelwriter"></a>

## [`pandas.io.api.ExcelWriter`](../../modules/pandas.io.api.md#io-api-excelwriter)

- [ ] <a id="io-api-excelwriter-engine-odf"></a>`pandas.io.api.ExcelWriter(engine='odf')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. docstring
- [ ] <a id="io-api-excelwriter-engine-openpyxl"></a>`pandas.io.api.ExcelWriter(engine='openpyxl')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. docstring
- [ ] <a id="io-api-excelwriter-engine-xlsxwriter"></a>`pandas.io.api.ExcelWriter(engine='xlsxwriter')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. docstring
- [ ] <a id="io-api-excelwriter-engine-none"></a>`pandas.io.api.ExcelWriter(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-api-excelwriter-if-sheet-exists-error"></a>`pandas.io.api.ExcelWriter(if_sheet_exists='error')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-excelwriter-if-sheet-exists-new"></a>`pandas.io.api.ExcelWriter(if_sheet_exists='new')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-excelwriter-if-sheet-exists-overlay"></a>`pandas.io.api.ExcelWriter(if_sheet_exists='overlay')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-excelwriter-if-sheet-exists-replace"></a>`pandas.io.api.ExcelWriter(if_sheet_exists='replace')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-excelwriter-if-sheet-exists-none"></a>`pandas.io.api.ExcelWriter(if_sheet_exists=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-excelwriter-mode-a"></a>`pandas.io.api.ExcelWriter(mode='a')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-excelwriter-mode-w"></a>`pandas.io.api.ExcelWriter(mode='w')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring

<a id="section-pandas-io-api-hdfstore"></a>

## [`pandas.io.api.HDFStore`](../../modules/pandas.io.api.md#io-api-hdfstore)

- [ ] <a id="io-api-hdfstore-complib-blosc"></a>`pandas.io.api.HDFStore(complib='blosc')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-hdfstore-complib-bzip2"></a>`pandas.io.api.HDFStore(complib='bzip2')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-hdfstore-complib-lzo"></a>`pandas.io.api.HDFStore(complib='lzo')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-hdfstore-complib-zlib"></a>`pandas.io.api.HDFStore(complib='zlib')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-hdfstore-fletcher32-false"></a>`pandas.io.api.HDFStore(fletcher32=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-hdfstore-fletcher32-true"></a>`pandas.io.api.HDFStore(fletcher32=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-hdfstore-mode-a"></a>`pandas.io.api.HDFStore(mode='a')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-hdfstore-mode-r"></a>`pandas.io.api.HDFStore(mode='r')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-hdfstore-mode-r-2"></a>`pandas.io.api.HDFStore(mode='r+')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-hdfstore-mode-w"></a>`pandas.io.api.HDFStore(mode='w')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring

<a id="section-pandas-io-api-read-clipboard"></a>

## [`pandas.io.api.read_clipboard`](../../modules/pandas.io.api.md#io-api-read-clipboard)

- [ ] <a id="io-api-read-clipboard-dtype-backend-numpy-nullable"></a>`pandas.io.api.read_clipboard(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-api-read-clipboard-dtype-backend-pyarrow"></a>`pandas.io.api.read_clipboard(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation

<a id="section-pandas-io-api-read-csv"></a>

## [`pandas.io.api.read_csv`](../../modules/pandas.io.api.md#io-api-read-csv)

- [ ] <a id="io-api-read-csv-cache-dates-false"></a>`pandas.io.api.read_csv(cache_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-csv-cache-dates-true"></a>`pandas.io.api.read_csv(cache_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-csv-compression-bz2"></a>`pandas.io.api.read_csv(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-csv-compression-gzip"></a>`pandas.io.api.read_csv(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-csv-compression-infer"></a>`pandas.io.api.read_csv(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-csv-compression-tar"></a>`pandas.io.api.read_csv(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-csv-compression-xz"></a>`pandas.io.api.read_csv(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-csv-compression-zip"></a>`pandas.io.api.read_csv(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-csv-compression-zstd"></a>`pandas.io.api.read_csv(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-csv-dayfirst-false"></a>`pandas.io.api.read_csv(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default
- [ ] <a id="io-api-read-csv-dayfirst-true"></a>`pandas.io.api.read_csv(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default
- [ ] <a id="io-api-read-csv-doublequote-false"></a>`pandas.io.api.read_csv(doublequote=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-csv-doublequote-true"></a>`pandas.io.api.read_csv(doublequote=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-csv-dtype-backend-numpy-nullable"></a>`pandas.io.api.read_csv(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-api-read-csv-dtype-backend-pyarrow"></a>`pandas.io.api.read_csv(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-api-read-csv-engine-c"></a>`pandas.io.api.read_csv(engine='c')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-api-read-csv-engine-pyarrow"></a>`pandas.io.api.read_csv(engine='pyarrow')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-api-read-csv-engine-python"></a>`pandas.io.api.read_csv(engine='python')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-api-read-csv-engine-python-fwf"></a>`pandas.io.api.read_csv(engine='python-fwf')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-api-read-csv-engine-none"></a>`pandas.io.api.read_csv(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-api-read-csv-float-precision-high"></a>`pandas.io.api.read_csv(float_precision='high')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-csv-float-precision-legacy"></a>`pandas.io.api.read_csv(float_precision='legacy')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-csv-float-precision-round-trip"></a>`pandas.io.api.read_csv(float_precision='round_trip')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-csv-float-precision-none"></a>`pandas.io.api.read_csv(float_precision=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-csv-header-infer"></a>`pandas.io.api.read_csv(header='infer')` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-api-read-csv-index-col-false"></a>`pandas.io.api.read_csv(index_col=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-api-read-csv-index-col-none"></a>`pandas.io.api.read_csv(index_col=None)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-api-read-csv-iterator-false"></a>`pandas.io.api.read_csv(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration
- [ ] <a id="io-api-read-csv-iterator-true"></a>`pandas.io.api.read_csv(iterator=True)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration
- [ ] <a id="io-api-read-csv-keep-default-na-false"></a>`pandas.io.api.read_csv(keep_default_na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-csv-keep-default-na-true"></a>`pandas.io.api.read_csv(keep_default_na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-csv-low-memory-false"></a>`pandas.io.api.read_csv(low_memory=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-csv-low-memory-true"></a>`pandas.io.api.read_csv(low_memory=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-csv-memory-map-false"></a>`pandas.io.api.read_csv(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-csv-memory-map-true"></a>`pandas.io.api.read_csv(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-csv-na-filter-false"></a>`pandas.io.api.read_csv(na_filter=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-csv-na-filter-true"></a>`pandas.io.api.read_csv(na_filter=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-csv-on-bad-lines-error"></a>`pandas.io.api.read_csv(on_bad_lines='error')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-read-csv-on-bad-lines-skip"></a>`pandas.io.api.read_csv(on_bad_lines='skip')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-read-csv-on-bad-lines-warn"></a>`pandas.io.api.read_csv(on_bad_lines='warn')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-read-csv-parse-dates-false"></a>`pandas.io.api.read_csv(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-api-read-csv-parse-dates-none"></a>`pandas.io.api.read_csv(parse_dates=None)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-api-read-csv-parse-dates-true"></a>`pandas.io.api.read_csv(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-api-read-csv-quoting-0"></a>`pandas.io.api.read_csv(quoting=0)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-read-csv-quoting-1"></a>`pandas.io.api.read_csv(quoting=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-read-csv-quoting-2"></a>`pandas.io.api.read_csv(quoting=2)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-read-csv-quoting-3"></a>`pandas.io.api.read_csv(quoting=3)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-read-csv-skip-blank-lines-false"></a>`pandas.io.api.read_csv(skip_blank_lines=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-csv-skip-blank-lines-true"></a>`pandas.io.api.read_csv(skip_blank_lines=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-csv-skipinitialspace-false"></a>`pandas.io.api.read_csv(skipinitialspace=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-csv-skipinitialspace-true"></a>`pandas.io.api.read_csv(skipinitialspace=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-api-read-excel"></a>

## [`pandas.io.api.read_excel`](../../modules/pandas.io.api.md#io-api-read-excel)

- [ ] <a id="io-api-read-excel-dtype-backend-numpy-nullable"></a>`pandas.io.api.read_excel(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration
- [ ] <a id="io-api-read-excel-dtype-backend-pyarrow"></a>`pandas.io.api.read_excel(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration
- [ ] <a id="io-api-read-excel-engine-calamine"></a>`pandas.io.api.read_excel(engine='calamine')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration
- [ ] <a id="io-api-read-excel-engine-odf"></a>`pandas.io.api.read_excel(engine='odf')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration
- [ ] <a id="io-api-read-excel-engine-openpyxl"></a>`pandas.io.api.read_excel(engine='openpyxl')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration
- [ ] <a id="io-api-read-excel-engine-pyxlsb"></a>`pandas.io.api.read_excel(engine='pyxlsb')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration
- [ ] <a id="io-api-read-excel-engine-xlrd"></a>`pandas.io.api.read_excel(engine='xlrd')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration
- [ ] <a id="io-api-read-excel-engine-none"></a>`pandas.io.api.read_excel(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-api-read-excel-keep-default-na-false"></a>`pandas.io.api.read_excel(keep_default_na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-api-read-excel-keep-default-na-true"></a>`pandas.io.api.read_excel(keep_default_na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-api-read-excel-na-filter-false"></a>`pandas.io.api.read_excel(na_filter=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-api-read-excel-na-filter-true"></a>`pandas.io.api.read_excel(na_filter=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-api-read-excel-parse-dates-false"></a>`pandas.io.api.read_excel(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, declaration
- [ ] <a id="io-api-read-excel-parse-dates-true"></a>`pandas.io.api.read_excel(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, declaration
- [ ] <a id="io-api-read-excel-verbose-false"></a>`pandas.io.api.read_excel(verbose=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-api-read-excel-verbose-true"></a>`pandas.io.api.read_excel(verbose=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-io-api-read-feather"></a>

## [`pandas.io.api.read_feather`](../../modules/pandas.io.api.md#io-api-read-feather)

- [ ] <a id="io-api-read-feather-dtype-backend-numpy-nullable"></a>`pandas.io.api.read_feather(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-api-read-feather-dtype-backend-pyarrow"></a>`pandas.io.api.read_feather(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-api-read-feather-use-threads-false"></a>`pandas.io.api.read_feather(use_threads=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-feather-use-threads-true"></a>`pandas.io.api.read_feather(use_threads=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-api-read-fwf"></a>

## [`pandas.io.api.read_fwf`](../../modules/pandas.io.api.md#io-api-read-fwf)

- [ ] <a id="io-api-read-fwf-colspecs-infer"></a>`pandas.io.api.read_fwf(colspecs='infer')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-read-fwf-iterator-false"></a>`pandas.io.api.read_fwf(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration
- [ ] <a id="io-api-read-fwf-iterator-true"></a>`pandas.io.api.read_fwf(iterator=True)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration

<a id="section-pandas-io-api-read-hdf"></a>

## [`pandas.io.api.read_hdf`](../../modules/pandas.io.api.md#io-api-read-hdf)

- [ ] <a id="io-api-read-hdf-iterator-false"></a>`pandas.io.api.read_hdf(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default
- [ ] <a id="io-api-read-hdf-iterator-true"></a>`pandas.io.api.read_hdf(iterator=True)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default
- [ ] <a id="io-api-read-hdf-mode-a"></a>`pandas.io.api.read_hdf(mode='a')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-read-hdf-mode-r"></a>`pandas.io.api.read_hdf(mode='r')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-read-hdf-mode-r-2"></a>`pandas.io.api.read_hdf(mode='r+')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring

<a id="section-pandas-io-api-read-html"></a>

## [`pandas.io.api.read_html`](../../modules/pandas.io.api.md#io-api-read-html)

- [ ] <a id="io-api-read-html-displayed-only-false"></a>`pandas.io.api.read_html(displayed_only=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-html-displayed-only-true"></a>`pandas.io.api.read_html(displayed_only=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-html-dtype-backend-numpy-nullable"></a>`pandas.io.api.read_html(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-api-read-html-dtype-backend-pyarrow"></a>`pandas.io.api.read_html(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-api-read-html-extract-links-all"></a>`pandas.io.api.read_html(extract_links='all')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-html-extract-links-body"></a>`pandas.io.api.read_html(extract_links='body')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-html-extract-links-footer"></a>`pandas.io.api.read_html(extract_links='footer')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-html-extract-links-header"></a>`pandas.io.api.read_html(extract_links='header')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-html-extract-links-none"></a>`pandas.io.api.read_html(extract_links=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-html-flavor-bs4"></a>`pandas.io.api.read_html(flavor='bs4')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-html-flavor-html5lib"></a>`pandas.io.api.read_html(flavor='html5lib')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-html-flavor-lxml"></a>`pandas.io.api.read_html(flavor='lxml')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-html-flavor-none"></a>`pandas.io.api.read_html(flavor=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-html-keep-default-na-false"></a>`pandas.io.api.read_html(keep_default_na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-html-keep-default-na-true"></a>`pandas.io.api.read_html(keep_default_na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-html-parse-dates-false"></a>`pandas.io.api.read_html(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default
- [ ] <a id="io-api-read-html-parse-dates-true"></a>`pandas.io.api.read_html(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default

<a id="section-pandas-io-api-read-iceberg"></a>

## [`pandas.io.api.read_iceberg`](../../modules/pandas.io.api.md#io-api-read-iceberg)

- [ ] <a id="io-api-read-iceberg-case-sensitive-false"></a>`pandas.io.api.read_iceberg(case_sensitive=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-iceberg-case-sensitive-true"></a>`pandas.io.api.read_iceberg(case_sensitive=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-api-read-json"></a>

## [`pandas.io.api.read_json`](../../modules/pandas.io.api.md#io-api-read-json)

- [ ] <a id="io-api-read-json-compression-bz2"></a>`pandas.io.api.read_json(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-api-read-json-compression-gzip"></a>`pandas.io.api.read_json(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-api-read-json-compression-infer"></a>`pandas.io.api.read_json(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-api-read-json-compression-tar"></a>`pandas.io.api.read_json(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-api-read-json-compression-xz"></a>`pandas.io.api.read_json(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-api-read-json-compression-zip"></a>`pandas.io.api.read_json(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-api-read-json-compression-zstd"></a>`pandas.io.api.read_json(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-api-read-json-convert-axes-false"></a>`pandas.io.api.read_json(convert_axes=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration
- [ ] <a id="io-api-read-json-convert-axes-none"></a>`pandas.io.api.read_json(convert_axes=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-json-convert-axes-true"></a>`pandas.io.api.read_json(convert_axes=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration
- [ ] <a id="io-api-read-json-convert-dates-false"></a>`pandas.io.api.read_json(convert_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration
- [ ] <a id="io-api-read-json-convert-dates-true"></a>`pandas.io.api.read_json(convert_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration
- [ ] <a id="io-api-read-json-dtype-false"></a>`pandas.io.api.read_json(dtype=False)` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. docstring
- [ ] <a id="io-api-read-json-dtype-none"></a>`pandas.io.api.read_json(dtype=None)` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-api-read-json-dtype-true"></a>`pandas.io.api.read_json(dtype=True)` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. docstring
- [ ] <a id="io-api-read-json-dtype-backend-numpy-nullable"></a>`pandas.io.api.read_json(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration
- [ ] <a id="io-api-read-json-dtype-backend-pyarrow"></a>`pandas.io.api.read_json(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration
- [ ] <a id="io-api-read-json-engine-pyarrow"></a>`pandas.io.api.read_json(engine='pyarrow')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration
- [ ] <a id="io-api-read-json-engine-ujson"></a>`pandas.io.api.read_json(engine='ujson')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration
- [ ] <a id="io-api-read-json-keep-default-dates-false"></a>`pandas.io.api.read_json(keep_default_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration
- [ ] <a id="io-api-read-json-keep-default-dates-true"></a>`pandas.io.api.read_json(keep_default_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration
- [ ] <a id="io-api-read-json-lines-false"></a>`pandas.io.api.read_json(lines=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-api-read-json-lines-true"></a>`pandas.io.api.read_json(lines=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-api-read-json-precise-float-false"></a>`pandas.io.api.read_json(precise_float=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-api-read-json-precise-float-true"></a>`pandas.io.api.read_json(precise_float=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-api-read-json-typ-frame"></a>`pandas.io.api.read_json(typ='frame')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration
- [ ] <a id="io-api-read-json-typ-series"></a>`pandas.io.api.read_json(typ='series')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration

<a id="section-pandas-io-api-read-orc"></a>

## [`pandas.io.api.read_orc`](../../modules/pandas.io.api.md#io-api-read-orc)

- [ ] <a id="io-api-read-orc-dtype-backend-numpy-nullable"></a>`pandas.io.api.read_orc(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-api-read-orc-dtype-backend-pyarrow"></a>`pandas.io.api.read_orc(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation

<a id="section-pandas-io-api-read-parquet"></a>

## [`pandas.io.api.read_parquet`](../../modules/pandas.io.api.md#io-api-read-parquet)

- [ ] <a id="io-api-read-parquet-dtype-backend-numpy-nullable"></a>`pandas.io.api.read_parquet(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-api-read-parquet-dtype-backend-pyarrow"></a>`pandas.io.api.read_parquet(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-api-read-parquet-engine-auto"></a>`pandas.io.api.read_parquet(engine='auto')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. docstring
- [ ] <a id="io-api-read-parquet-engine-fastparquet"></a>`pandas.io.api.read_parquet(engine='fastparquet')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. docstring
- [ ] <a id="io-api-read-parquet-engine-pyarrow"></a>`pandas.io.api.read_parquet(engine='pyarrow')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. docstring

<a id="section-pandas-io-api-read-pickle"></a>

## [`pandas.io.api.read_pickle`](../../modules/pandas.io.api.md#io-api-read-pickle)

- [ ] <a id="io-api-read-pickle-compression-bz2"></a>`pandas.io.api.read_pickle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-pickle-compression-gzip"></a>`pandas.io.api.read_pickle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-pickle-compression-infer"></a>`pandas.io.api.read_pickle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-pickle-compression-tar"></a>`pandas.io.api.read_pickle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-pickle-compression-xz"></a>`pandas.io.api.read_pickle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-pickle-compression-zip"></a>`pandas.io.api.read_pickle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-pickle-compression-zstd"></a>`pandas.io.api.read_pickle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation

<a id="section-pandas-io-api-read-sas"></a>

## [`pandas.io.api.read_sas`](../../modules/pandas.io.api.md#io-api-read-sas)

- [ ] <a id="io-api-read-sas-compression-bz2"></a>`pandas.io.api.read_sas(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-api-read-sas-compression-gzip"></a>`pandas.io.api.read_sas(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-api-read-sas-compression-infer"></a>`pandas.io.api.read_sas(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-api-read-sas-compression-tar"></a>`pandas.io.api.read_sas(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-api-read-sas-compression-xz"></a>`pandas.io.api.read_sas(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-api-read-sas-compression-zip"></a>`pandas.io.api.read_sas(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-api-read-sas-compression-zstd"></a>`pandas.io.api.read_sas(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="io-api-read-sas-encoding-infer"></a>`pandas.io.api.read_sas(encoding='infer')` Round trip non-ASCII text. Check malformed input, replacement policy and buffer type. docstring
- [ ] <a id="io-api-read-sas-format-sas7bdat"></a>`pandas.io.api.read_sas(format='sas7bdat')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-read-sas-format-xport"></a>`pandas.io.api.read_sas(format='xport')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-read-sas-format-none"></a>`pandas.io.api.read_sas(format=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-sas-iterator-false"></a>`pandas.io.api.read_sas(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration
- [ ] <a id="io-api-read-sas-iterator-true"></a>`pandas.io.api.read_sas(iterator=True)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration

<a id="section-pandas-io-api-read-spss"></a>

## [`pandas.io.api.read_spss`](../../modules/pandas.io.api.md#io-api-read-spss)

- [ ] <a id="io-api-read-spss-convert-categoricals-false"></a>`pandas.io.api.read_spss(convert_categoricals=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-spss-convert-categoricals-true"></a>`pandas.io.api.read_spss(convert_categoricals=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-spss-dtype-backend-numpy-nullable"></a>`pandas.io.api.read_spss(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-api-read-spss-dtype-backend-pyarrow"></a>`pandas.io.api.read_spss(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation

<a id="section-pandas-io-api-read-sql"></a>

## [`pandas.io.api.read_sql`](../../modules/pandas.io.api.md#io-api-read-sql)

- [ ] <a id="io-api-read-sql-coerce-float-false"></a>`pandas.io.api.read_sql(coerce_float=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-sql-coerce-float-true"></a>`pandas.io.api.read_sql(coerce_float=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-sql-dtype-backend-numpy-nullable"></a>`pandas.io.api.read_sql(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration
- [ ] <a id="io-api-read-sql-dtype-backend-pyarrow"></a>`pandas.io.api.read_sql(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration

<a id="section-pandas-io-api-read-sql-query"></a>

## [`pandas.io.api.read_sql_query`](../../modules/pandas.io.api.md#io-api-read-sql-query)

- [ ] <a id="io-api-read-sql-query-coerce-float-false"></a>`pandas.io.api.read_sql_query(coerce_float=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-sql-query-coerce-float-true"></a>`pandas.io.api.read_sql_query(coerce_float=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-sql-query-dtype-backend-numpy-nullable"></a>`pandas.io.api.read_sql_query(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration
- [ ] <a id="io-api-read-sql-query-dtype-backend-pyarrow"></a>`pandas.io.api.read_sql_query(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration

<a id="section-pandas-io-api-read-sql-table"></a>

## [`pandas.io.api.read_sql_table`](../../modules/pandas.io.api.md#io-api-read-sql-table)

- [ ] <a id="io-api-read-sql-table-coerce-float-false"></a>`pandas.io.api.read_sql_table(coerce_float=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-sql-table-coerce-float-true"></a>`pandas.io.api.read_sql_table(coerce_float=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-sql-table-dtype-backend-numpy-nullable"></a>`pandas.io.api.read_sql_table(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration
- [ ] <a id="io-api-read-sql-table-dtype-backend-pyarrow"></a>`pandas.io.api.read_sql_table(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration

<a id="section-pandas-io-api-read-stata"></a>

## [`pandas.io.api.read_stata`](../../modules/pandas.io.api.md#io-api-read-stata)

- [ ] <a id="io-api-read-stata-compression-bz2"></a>`pandas.io.api.read_stata(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-stata-compression-gzip"></a>`pandas.io.api.read_stata(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-stata-compression-infer"></a>`pandas.io.api.read_stata(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-stata-compression-tar"></a>`pandas.io.api.read_stata(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-stata-compression-xz"></a>`pandas.io.api.read_stata(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-stata-compression-zip"></a>`pandas.io.api.read_stata(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-stata-compression-zstd"></a>`pandas.io.api.read_stata(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-stata-convert-categoricals-false"></a>`pandas.io.api.read_stata(convert_categoricals=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-stata-convert-categoricals-true"></a>`pandas.io.api.read_stata(convert_categoricals=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-stata-convert-dates-false"></a>`pandas.io.api.read_stata(convert_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-stata-convert-dates-true"></a>`pandas.io.api.read_stata(convert_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-stata-convert-missing-false"></a>`pandas.io.api.read_stata(convert_missing=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-stata-convert-missing-true"></a>`pandas.io.api.read_stata(convert_missing=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-stata-iterator-false"></a>`pandas.io.api.read_stata(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default
- [ ] <a id="io-api-read-stata-iterator-true"></a>`pandas.io.api.read_stata(iterator=True)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default
- [ ] <a id="io-api-read-stata-order-categoricals-false"></a>`pandas.io.api.read_stata(order_categoricals=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-stata-order-categoricals-true"></a>`pandas.io.api.read_stata(order_categoricals=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-stata-preserve-dtypes-false"></a>`pandas.io.api.read_stata(preserve_dtypes=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-stata-preserve-dtypes-true"></a>`pandas.io.api.read_stata(preserve_dtypes=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-api-read-table"></a>

## [`pandas.io.api.read_table`](../../modules/pandas.io.api.md#io-api-read-table)

- [ ] <a id="io-api-read-table-cache-dates-false"></a>`pandas.io.api.read_table(cache_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-table-cache-dates-true"></a>`pandas.io.api.read_table(cache_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-table-compression-bz2"></a>`pandas.io.api.read_table(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-table-compression-gzip"></a>`pandas.io.api.read_table(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-table-compression-infer"></a>`pandas.io.api.read_table(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-table-compression-tar"></a>`pandas.io.api.read_table(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-table-compression-xz"></a>`pandas.io.api.read_table(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-table-compression-zip"></a>`pandas.io.api.read_table(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-table-compression-zstd"></a>`pandas.io.api.read_table(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-table-dayfirst-false"></a>`pandas.io.api.read_table(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default
- [ ] <a id="io-api-read-table-dayfirst-true"></a>`pandas.io.api.read_table(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default
- [ ] <a id="io-api-read-table-doublequote-false"></a>`pandas.io.api.read_table(doublequote=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-table-doublequote-true"></a>`pandas.io.api.read_table(doublequote=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-table-dtype-backend-numpy-nullable"></a>`pandas.io.api.read_table(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-api-read-table-dtype-backend-pyarrow"></a>`pandas.io.api.read_table(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-api-read-table-engine-c"></a>`pandas.io.api.read_table(engine='c')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-api-read-table-engine-pyarrow"></a>`pandas.io.api.read_table(engine='pyarrow')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-api-read-table-engine-python"></a>`pandas.io.api.read_table(engine='python')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-api-read-table-engine-python-fwf"></a>`pandas.io.api.read_table(engine='python-fwf')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-api-read-table-engine-none"></a>`pandas.io.api.read_table(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-api-read-table-float-precision-high"></a>`pandas.io.api.read_table(float_precision='high')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-table-float-precision-legacy"></a>`pandas.io.api.read_table(float_precision='legacy')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-table-float-precision-round-trip"></a>`pandas.io.api.read_table(float_precision='round_trip')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-table-float-precision-none"></a>`pandas.io.api.read_table(float_precision=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-table-header-infer"></a>`pandas.io.api.read_table(header='infer')` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-api-read-table-index-col-false"></a>`pandas.io.api.read_table(index_col=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-api-read-table-index-col-none"></a>`pandas.io.api.read_table(index_col=None)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="io-api-read-table-iterator-false"></a>`pandas.io.api.read_table(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration
- [ ] <a id="io-api-read-table-iterator-true"></a>`pandas.io.api.read_table(iterator=True)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration
- [ ] <a id="io-api-read-table-keep-default-na-false"></a>`pandas.io.api.read_table(keep_default_na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-table-keep-default-na-true"></a>`pandas.io.api.read_table(keep_default_na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-table-low-memory-false"></a>`pandas.io.api.read_table(low_memory=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-table-low-memory-true"></a>`pandas.io.api.read_table(low_memory=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-table-memory-map-false"></a>`pandas.io.api.read_table(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-table-memory-map-true"></a>`pandas.io.api.read_table(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-table-na-filter-false"></a>`pandas.io.api.read_table(na_filter=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-table-na-filter-true"></a>`pandas.io.api.read_table(na_filter=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-table-on-bad-lines-error"></a>`pandas.io.api.read_table(on_bad_lines='error')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-read-table-on-bad-lines-skip"></a>`pandas.io.api.read_table(on_bad_lines='skip')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-read-table-on-bad-lines-warn"></a>`pandas.io.api.read_table(on_bad_lines='warn')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-read-table-parse-dates-false"></a>`pandas.io.api.read_table(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-api-read-table-parse-dates-none"></a>`pandas.io.api.read_table(parse_dates=None)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-api-read-table-parse-dates-true"></a>`pandas.io.api.read_table(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-api-read-table-quoting-0"></a>`pandas.io.api.read_table(quoting=0)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-read-table-quoting-1"></a>`pandas.io.api.read_table(quoting=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-read-table-quoting-2"></a>`pandas.io.api.read_table(quoting=2)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-read-table-quoting-3"></a>`pandas.io.api.read_table(quoting=3)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-api-read-table-skip-blank-lines-false"></a>`pandas.io.api.read_table(skip_blank_lines=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-table-skip-blank-lines-true"></a>`pandas.io.api.read_table(skip_blank_lines=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-table-skipinitialspace-false"></a>`pandas.io.api.read_table(skipinitialspace=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-table-skipinitialspace-true"></a>`pandas.io.api.read_table(skipinitialspace=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-api-read-xml"></a>

## [`pandas.io.api.read_xml`](../../modules/pandas.io.api.md#io-api-read-xml)

- [ ] <a id="io-api-read-xml-attrs-only-false"></a>`pandas.io.api.read_xml(attrs_only=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-xml-attrs-only-true"></a>`pandas.io.api.read_xml(attrs_only=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-xml-compression-bz2"></a>`pandas.io.api.read_xml(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-xml-compression-gzip"></a>`pandas.io.api.read_xml(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-xml-compression-infer"></a>`pandas.io.api.read_xml(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-xml-compression-tar"></a>`pandas.io.api.read_xml(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-xml-compression-xz"></a>`pandas.io.api.read_xml(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-xml-compression-zip"></a>`pandas.io.api.read_xml(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-xml-compression-zstd"></a>`pandas.io.api.read_xml(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-read-xml-dtype-backend-numpy-nullable"></a>`pandas.io.api.read_xml(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-api-read-xml-dtype-backend-pyarrow"></a>`pandas.io.api.read_xml(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-api-read-xml-elems-only-false"></a>`pandas.io.api.read_xml(elems_only=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-xml-elems-only-true"></a>`pandas.io.api.read_xml(elems_only=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-api-read-xml-parse-dates-false"></a>`pandas.io.api.read_xml(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-api-read-xml-parse-dates-none"></a>`pandas.io.api.read_xml(parse_dates=None)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-api-read-xml-parse-dates-true"></a>`pandas.io.api.read_xml(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="io-api-read-xml-parser-etree"></a>`pandas.io.api.read_xml(parser='etree')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-api-read-xml-parser-lxml"></a>`pandas.io.api.read_xml(parser='lxml')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-io-api-to-pickle"></a>

## [`pandas.io.api.to_pickle`](../../modules/pandas.io.api.md#io-api-to-pickle)

- [ ] <a id="io-api-to-pickle-compression-bz2"></a>`pandas.io.api.to_pickle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-to-pickle-compression-gzip"></a>`pandas.io.api.to_pickle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-to-pickle-compression-infer"></a>`pandas.io.api.to_pickle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-to-pickle-compression-tar"></a>`pandas.io.api.to_pickle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-to-pickle-compression-xz"></a>`pandas.io.api.to_pickle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-to-pickle-compression-zip"></a>`pandas.io.api.to_pickle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="io-api-to-pickle-compression-zstd"></a>`pandas.io.api.to_pickle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
