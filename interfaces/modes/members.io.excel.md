# Parameter choices for Other members in io.excel

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

[io.excel.ExcelWriter](#section-pandas-io-excel-excelwriter) · [io.excel.read_excel](#section-pandas-io-excel-read-excel)

<a id="section-pandas-io-excel-excelwriter"></a>

## [`pandas.io.excel.ExcelWriter`](../../modules/pandas.io.excel.md#io-excel-excelwriter)

- [ ] <a id="io-excel-excelwriter-engine-odf"></a>`pandas.io.excel.ExcelWriter(engine='odf')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. docstring
- [ ] <a id="io-excel-excelwriter-engine-openpyxl"></a>`pandas.io.excel.ExcelWriter(engine='openpyxl')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. docstring
- [ ] <a id="io-excel-excelwriter-engine-xlsxwriter"></a>`pandas.io.excel.ExcelWriter(engine='xlsxwriter')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. docstring
- [ ] <a id="io-excel-excelwriter-engine-none"></a>`pandas.io.excel.ExcelWriter(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-excel-excelwriter-if-sheet-exists-error"></a>`pandas.io.excel.ExcelWriter(if_sheet_exists='error')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-excel-excelwriter-if-sheet-exists-new"></a>`pandas.io.excel.ExcelWriter(if_sheet_exists='new')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-excel-excelwriter-if-sheet-exists-overlay"></a>`pandas.io.excel.ExcelWriter(if_sheet_exists='overlay')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-excel-excelwriter-if-sheet-exists-replace"></a>`pandas.io.excel.ExcelWriter(if_sheet_exists='replace')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-excel-excelwriter-if-sheet-exists-none"></a>`pandas.io.excel.ExcelWriter(if_sheet_exists=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-excel-excelwriter-mode-a"></a>`pandas.io.excel.ExcelWriter(mode='a')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="io-excel-excelwriter-mode-w"></a>`pandas.io.excel.ExcelWriter(mode='w')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring

<a id="section-pandas-io-excel-read-excel"></a>

## [`pandas.io.excel.read_excel`](../../modules/pandas.io.excel.md#io-excel-read-excel)

- [ ] <a id="io-excel-read-excel-dtype-backend-numpy-nullable"></a>`pandas.io.excel.read_excel(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration
- [ ] <a id="io-excel-read-excel-dtype-backend-pyarrow"></a>`pandas.io.excel.read_excel(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration
- [ ] <a id="io-excel-read-excel-engine-calamine"></a>`pandas.io.excel.read_excel(engine='calamine')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration
- [ ] <a id="io-excel-read-excel-engine-odf"></a>`pandas.io.excel.read_excel(engine='odf')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration
- [ ] <a id="io-excel-read-excel-engine-openpyxl"></a>`pandas.io.excel.read_excel(engine='openpyxl')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration
- [ ] <a id="io-excel-read-excel-engine-pyxlsb"></a>`pandas.io.excel.read_excel(engine='pyxlsb')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration
- [ ] <a id="io-excel-read-excel-engine-xlrd"></a>`pandas.io.excel.read_excel(engine='xlrd')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration
- [ ] <a id="io-excel-read-excel-engine-none"></a>`pandas.io.excel.read_excel(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="io-excel-read-excel-keep-default-na-false"></a>`pandas.io.excel.read_excel(keep_default_na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-excel-read-excel-keep-default-na-true"></a>`pandas.io.excel.read_excel(keep_default_na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-excel-read-excel-na-filter-false"></a>`pandas.io.excel.read_excel(na_filter=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-excel-read-excel-na-filter-true"></a>`pandas.io.excel.read_excel(na_filter=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-excel-read-excel-parse-dates-false"></a>`pandas.io.excel.read_excel(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, declaration
- [ ] <a id="io-excel-read-excel-parse-dates-true"></a>`pandas.io.excel.read_excel(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, declaration
- [ ] <a id="io-excel-read-excel-verbose-false"></a>`pandas.io.excel.read_excel(verbose=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="io-excel-read-excel-verbose-true"></a>`pandas.io.excel.read_excel(verbose=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
