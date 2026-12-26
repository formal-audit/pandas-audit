# `pandas.io.excel`

[All topics](../README.md) · [Source index](README.md) · [Locations](../interfaces/locations.csv) · [Audit guide](../guide.md)

Check inputs, return values, state, errors and callers. Follow a linked spelling to review its public behavior.

[pandas/io/excel/__init__.py](#section-pandas-io-excel-init-py) · [pandas/io/excel/_base.py](#section-pandas-io-excel-base-py) · [pandas/io/excel/_calamine.py](#section-pandas-io-excel-calamine-py) · [pandas/io/excel/_odfreader.py](#section-pandas-io-excel-odfreader-py) · [pandas/io/excel/_odswriter.py](#section-pandas-io-excel-odswriter-py) · [pandas/io/excel/_openpyxl.py](#section-pandas-io-excel-openpyxl-py) · [pandas/io/excel/_pyxlsb.py](#section-pandas-io-excel-pyxlsb-py) · [pandas/io/excel/_util.py](#section-pandas-io-excel-util-py) · [pandas/io/excel/_xlrd.py](#section-pandas-io-excel-xlrd-py) · [pandas/io/excel/_xlsxwriter.py](#section-pandas-io-excel-xlsxwriter-py)

<a id="section-pandas-io-excel-init-py"></a>

## `pandas/io/excel/__init__.py`

<a id="file-pandas-io-excel-init-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/__init__.py)


<a id="section-pandas-io-excel-base-py"></a>

## `pandas/io/excel/_base.py`

<a id="file-pandas-io-excel-base-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py)

- [ ] <a id="base-py-read-excel-l89"></a>[`read_excel`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L89) (function)
- [ ] <a id="base-py-read-excel-l126"></a>[`read_excel`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L126) (function)
- [ ] <a id="base-py-read-excel-l163"></a>[`read_excel`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L163) (function) · [`pandas.read_excel`](../reference/io.md#read-excel) · [Other names](public.csv)
- [ ] <a id="base-py-baseexcelreader-l560"></a>[`BaseExcelReader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L560) (class)
- [ ] <a id="base-py-baseexcelreader-init-l563"></a>[`BaseExcelReader.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L563) (method)
- [ ] <a id="base-py-baseexcelreader-workbook-class-l596"></a>[`BaseExcelReader._workbook_class`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L596) (method)
- [ ] <a id="base-py-baseexcelreader-load-workbook-l599"></a>[`BaseExcelReader.load_workbook`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L599) (method)
- [ ] <a id="base-py-baseexcelreader-close-l602"></a>[`BaseExcelReader.close`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L602) (method)
- [ ] <a id="base-py-baseexcelreader-sheet-names-l616"></a>[`BaseExcelReader.sheet_names`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L616) (method)
- [ ] <a id="base-py-baseexcelreader-get-sheet-by-name-l619"></a>[`BaseExcelReader.get_sheet_by_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L619) (method)
- [ ] <a id="base-py-baseexcelreader-get-sheet-by-index-l622"></a>[`BaseExcelReader.get_sheet_by_index`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L622) (method)
- [ ] <a id="base-py-baseexcelreader-get-sheet-data-l625"></a>[`BaseExcelReader.get_sheet_data`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L625) (method)
- [ ] <a id="base-py-baseexcelreader-raise-if-bad-sheet-by-index-l628"></a>[`BaseExcelReader.raise_if_bad_sheet_by_index`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L628) (method)
- [ ] <a id="base-py-baseexcelreader-raise-if-bad-sheet-by-name-l635"></a>[`BaseExcelReader.raise_if_bad_sheet_by_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L635) (method)
- [ ] <a id="base-py-baseexcelreader-check-skiprows-func-l639"></a>[`BaseExcelReader._check_skiprows_func`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L639) (method)
- [ ] <a id="base-py-baseexcelreader-calc-rows-l670"></a>[`BaseExcelReader._calc_rows`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L670) (method)
- [ ] <a id="base-py-baseexcelreader-calc-rows-f-l720"></a>[`BaseExcelReader._calc_rows.f`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L720) (nested)
- [ ] <a id="base-py-baseexcelreader-parse-l734"></a>[`BaseExcelReader.parse`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L734) (method)
- [ ] <a id="base-py-baseexcelreader-parse-sheet-l834"></a>[`BaseExcelReader._parse_sheet`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L834) (method)
- [ ] <a id="base-py-excelwriter-l990"></a>[`ExcelWriter`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L990) (class) · [`pandas.ExcelWriter`](../reference/io.md#excelwriter) · [Other names](public.csv)
- [ ] <a id="base-py-excelwriter-new-l1211"></a>[`ExcelWriter.__new__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1211) (method)
- [ ] <a id="base-py-excelwriter-supported-extensions-l1246"></a>[`ExcelWriter.supported_extensions`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1246) (method) · [`pandas.ExcelWriter.supported_extensions`](../objects/pandas/ExcelWriter.md#excelwriter-supported-extensions)
- [ ] <a id="base-py-excelwriter-engine-l1251"></a>[`ExcelWriter.engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1251) (method) · [`pandas.ExcelWriter.engine`](../objects/pandas/ExcelWriter.md#excelwriter-engine)
- [ ] <a id="base-py-excelwriter-sheets-l1256"></a>[`ExcelWriter.sheets`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1256) (method) · [`pandas.ExcelWriter.sheets`](../objects/pandas/ExcelWriter.md#excelwriter-sheets)
- [ ] <a id="base-py-excelwriter-book-l1261"></a>[`ExcelWriter.book`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1261) (method) · [`pandas.ExcelWriter.book`](../objects/pandas/ExcelWriter.md#excelwriter-book)
- [ ] <a id="base-py-excelwriter-write-cells-l1269"></a>[`ExcelWriter._write_cells`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1269) (method)
- [ ] <a id="base-py-excelwriter-save-l1296"></a>[`ExcelWriter._save`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1296) (method)
- [ ] <a id="base-py-excelwriter-init-l1302"></a>[`ExcelWriter.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1302) (method)
- [ ] <a id="base-py-excelwriter-date-format-l1358"></a>[`ExcelWriter.date_format`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1358) (method) · [`pandas.ExcelWriter.date_format`](../objects/pandas/ExcelWriter.md#excelwriter-date-format)
- [ ] <a id="base-py-excelwriter-datetime-format-l1365"></a>[`ExcelWriter.datetime_format`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1365) (method) · [`pandas.ExcelWriter.datetime_format`](../objects/pandas/ExcelWriter.md#excelwriter-datetime-format)
- [ ] <a id="base-py-excelwriter-if-sheet-exists-l1372"></a>[`ExcelWriter.if_sheet_exists`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1372) (method) · [`pandas.ExcelWriter.if_sheet_exists`](../objects/pandas/ExcelWriter.md#excelwriter-if-sheet-exists)
- [ ] <a id="base-py-excelwriter-fspath-l1378"></a>[`ExcelWriter.__fspath__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1378) (method) · [`pandas.ExcelWriter.__fspath__`](../objects/pandas/ExcelWriter.md#excelwriter-fspath)
- [ ] <a id="base-py-excelwriter-get-sheet-name-l1381"></a>[`ExcelWriter._get_sheet_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1381) (method)
- [ ] <a id="base-py-excelwriter-value-with-fmt-l1388"></a>[`ExcelWriter._value_with_fmt`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1388) (method)
- [ ] <a id="base-py-excelwriter-check-extension-l1437"></a>[`ExcelWriter.check_extension`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1437) (method) · [`pandas.ExcelWriter.check_extension`](../objects/pandas/ExcelWriter.md#excelwriter-check-extension)
- [ ] <a id="base-py-excelwriter-enter-l1449"></a>[`ExcelWriter.__enter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1449) (method) · [`pandas.ExcelWriter.__enter__`](../objects/pandas/ExcelWriter.md#excelwriter-enter)
- [ ] <a id="base-py-excelwriter-exit-l1452"></a>[`ExcelWriter.__exit__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1452) (method) · [`pandas.ExcelWriter.__exit__`](../objects/pandas/ExcelWriter.md#excelwriter-exit)
- [ ] <a id="base-py-excelwriter-close-l1460"></a>[`ExcelWriter.close`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1460) (method) · [`pandas.ExcelWriter.close`](../objects/pandas/ExcelWriter.md#excelwriter-close)
- [ ] <a id="base-py-inspect-excel-format-l1476"></a>[`inspect_excel_format`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1476) (function)
- [ ] <a id="base-py-infer-engine-from-workbook-l1554"></a>[`_infer_engine_from_workbook`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1554) (function)
- [ ] <a id="base-py-excelfile-l1568"></a>[`ExcelFile`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1568) (class) · [`pandas.ExcelFile`](../reference/io.md#excelfile) · [Other names](public.csv)
- [ ] <a id="base-py-excelfile-init-l1658"></a>[`ExcelFile.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1658) (method)
- [ ] <a id="base-py-excelfile-fspath-l1722"></a>[`ExcelFile.__fspath__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1722) (method) · [`pandas.ExcelFile.__fspath__`](../objects/pandas/ExcelFile.md#excelfile-fspath)
- [ ] <a id="base-py-excelfile-parse-l1725"></a>[`ExcelFile.parse`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1725) (method) · [`pandas.ExcelFile.parse`](../reference/io.md#excelfile-parse)
- [ ] <a id="base-py-excelfile-book-l1920"></a>[`ExcelFile.book`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1920) (method) · [`pandas.ExcelFile.book`](../reference/io.md#excelfile-book)
- [ ] <a id="base-py-excelfile-sheet-names-l1950"></a>[`ExcelFile.sheet_names`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1950) (method) · [`pandas.ExcelFile.sheet_names`](../reference/io.md#excelfile-sheet-names)
- [ ] <a id="base-py-excelfile-close-l1976"></a>[`ExcelFile.close`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1976) (method) · [`pandas.ExcelFile.close`](../objects/pandas/ExcelFile.md#excelfile-close)
- [ ] <a id="base-py-excelfile-enter-l1980"></a>[`ExcelFile.__enter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1980) (method) · [`pandas.ExcelFile.__enter__`](../objects/pandas/ExcelFile.md#excelfile-enter)
- [ ] <a id="base-py-excelfile-exit-l1983"></a>[`ExcelFile.__exit__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1983) (method) · [`pandas.ExcelFile.__exit__`](../objects/pandas/ExcelFile.md#excelfile-exit)

<a id="section-pandas-io-excel-calamine-py"></a>

## `pandas/io/excel/_calamine.py`

<a id="file-pandas-io-excel-calamine-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_calamine.py)

- [ ] <a id="calamine-py-calaminereader-l36"></a>[`CalamineReader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_calamine.py#L36) (class) · [`pandas.ExcelFile.CalamineReader`](../objects/pandas/ExcelFile.md#excelfile-calaminereader)
- [ ] <a id="calamine-py-calaminereader-init-l37"></a>[`CalamineReader.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_calamine.py#L37) (method)
- [ ] <a id="calamine-py-calaminereader-workbook-class-l70"></a>[`CalamineReader._workbook_class`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_calamine.py#L70) (method)
- [ ] <a id="calamine-py-calaminereader-load-workbook-l75"></a>[`CalamineReader.load_workbook`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_calamine.py#L75) (method)
- [ ] <a id="calamine-py-calaminereader-sheet-names-l86"></a>[`CalamineReader.sheet_names`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_calamine.py#L86) (method)
- [ ] <a id="calamine-py-calaminereader-get-sheet-by-name-l95"></a>[`CalamineReader.get_sheet_by_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_calamine.py#L95) (method)
- [ ] <a id="calamine-py-calaminereader-get-sheet-by-index-l99"></a>[`CalamineReader.get_sheet_by_index`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_calamine.py#L99) (method)
- [ ] <a id="calamine-py-calaminereader-get-sheet-data-l103"></a>[`CalamineReader.get_sheet_data`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_calamine.py#L103) (method)
- [ ] <a id="calamine-py-calaminereader-get-sheet-data-convert-cell-l106"></a>[`CalamineReader.get_sheet_data._convert_cell`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_calamine.py#L106) (nested)

<a id="section-pandas-io-excel-odfreader-py"></a>

## `pandas/io/excel/_odfreader.py`

<a id="file-pandas-io-excel-odfreader-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odfreader.py)

- [ ] <a id="odfreader-py-odfreader-l29"></a>[`ODFReader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odfreader.py#L29) (class) · [`pandas.ExcelFile.ODFReader`](../objects/pandas/ExcelFile.md#excelfile-odfreader)
- [ ] <a id="odfreader-py-odfreader-init-l30"></a>[`ODFReader.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odfreader.py#L30) (method)
- [ ] <a id="odfreader-py-odfreader-workbook-class-l63"></a>[`ODFReader._workbook_class`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odfreader.py#L63) (method)
- [ ] <a id="odfreader-py-odfreader-load-workbook-l68"></a>[`ODFReader.load_workbook`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odfreader.py#L68) (method)
- [ ] <a id="odfreader-py-odfreader-empty-value-l76"></a>[`ODFReader.empty_value`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odfreader.py#L76) (method)
- [ ] <a id="odfreader-py-odfreader-sheet-names-l81"></a>[`ODFReader.sheet_names`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odfreader.py#L81) (method)
- [ ] <a id="odfreader-py-odfreader-get-sheet-by-index-l88"></a>[`ODFReader.get_sheet_by_index`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odfreader.py#L88) (method)
- [ ] <a id="odfreader-py-odfreader-get-sheet-by-name-l95"></a>[`ODFReader.get_sheet_by_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odfreader.py#L95) (method)
- [ ] <a id="odfreader-py-odfreader-get-sheet-data-l108"></a>[`ODFReader.get_sheet_data`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odfreader.py#L108) (method)
- [ ] <a id="odfreader-py-odfreader-get-row-repeat-l177"></a>[`ODFReader._get_row_repeat`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odfreader.py#L177) (method)
- [ ] <a id="odfreader-py-odfreader-get-column-repeat-l187"></a>[`ODFReader._get_column_repeat`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odfreader.py#L187) (method)
- [ ] <a id="odfreader-py-odfreader-get-cell-value-l192"></a>[`ODFReader._get_cell_value`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odfreader.py#L192) (method)
- [ ] <a id="odfreader-py-odfreader-get-cell-string-value-l231"></a>[`ODFReader._get_cell_string_value`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odfreader.py#L231) (method)

<a id="section-pandas-io-excel-odswriter-py"></a>

## `pandas/io/excel/_odswriter.py`

<a id="file-pandas-io-excel-odswriter-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odswriter.py)

- [ ] <a id="odswriter-py-odswriter-l31"></a>[`ODSWriter`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odswriter.py#L31) (class)
- [ ] <a id="odswriter-py-odswriter-init-l35"></a>[`ODSWriter.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odswriter.py#L35) (method)
- [ ] <a id="odswriter-py-odswriter-book-l66"></a>[`ODSWriter.book`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odswriter.py#L66) (method)
- [ ] <a id="odswriter-py-odswriter-sheets-l75"></a>[`ODSWriter.sheets`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odswriter.py#L75) (method)
- [ ] <a id="odswriter-py-odswriter-save-l85"></a>[`ODSWriter._save`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odswriter.py#L85) (method)
- [ ] <a id="odswriter-py-odswriter-write-cells-l93"></a>[`ODSWriter._write_cells`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odswriter.py#L93) (method)
- [ ] <a id="odswriter-py-odswriter-write-cells-key-lambda-l137"></a>[`ODSWriter._write_cells.key=<lambda>`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odswriter.py#L137) (lambda)
- [ ] <a id="odswriter-py-odswriter-make-table-cell-attributes-l169"></a>[`ODSWriter._make_table_cell_attributes`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odswriter.py#L169) (method)
- [ ] <a id="odswriter-py-odswriter-make-table-cell-l191"></a>[`ODSWriter._make_table_cell`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odswriter.py#L191) (method)
- [ ] <a id="odswriter-py-odswriter-process-style-l258"></a>[`ODSWriter._process_style`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odswriter.py#L258) (method)
- [ ] <a id="odswriter-py-odswriter-process-style-l261"></a>[`ODSWriter._process_style`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odswriter.py#L261) (method)
- [ ] <a id="odswriter-py-odswriter-process-style-l263"></a>[`ODSWriter._process_style`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odswriter.py#L263) (method)
- [ ] <a id="odswriter-py-odswriter-create-freeze-panes-l315"></a>[`ODSWriter._create_freeze_panes`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odswriter.py#L315) (method)

<a id="section-pandas-io-excel-openpyxl-py"></a>

## `pandas/io/excel/_openpyxl.py`

<a id="file-pandas-io-excel-openpyxl-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py)

- [ ] <a id="openpyxl-py-openpyxlwriter-l37"></a>[`OpenpyxlWriter`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L37) (class)
- [ ] <a id="openpyxl-py-openpyxlwriter-init-l41"></a>[`OpenpyxlWriter.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L41) (method)
- [ ] <a id="openpyxl-py-openpyxlwriter-book-l91"></a>[`OpenpyxlWriter.book`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L91) (method)
- [ ] <a id="openpyxl-py-openpyxlwriter-sheets-l100"></a>[`OpenpyxlWriter.sheets`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L100) (method)
- [ ] <a id="openpyxl-py-openpyxlwriter-save-l105"></a>[`OpenpyxlWriter._save`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L105) (method)
- [ ] <a id="openpyxl-py-openpyxlwriter-convert-to-style-kwargs-l115"></a>[`OpenpyxlWriter._convert_to_style_kwargs`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L115) (method)
- [ ] <a id="openpyxl-py-openpyxlwriter-convert-to-style-kwargs-lambda-59-l145"></a>[`OpenpyxlWriter._convert_to_style_kwargs.<lambda:59>`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L145) (lambda)
- [ ] <a id="openpyxl-py-openpyxlwriter-convert-to-color-l153"></a>[`OpenpyxlWriter._convert_to_color`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L153) (method)
- [ ] <a id="openpyxl-py-openpyxlwriter-convert-to-font-l182"></a>[`OpenpyxlWriter._convert_to_font`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L182) (method)
- [ ] <a id="openpyxl-py-openpyxlwriter-convert-to-stop-l230"></a>[`OpenpyxlWriter._convert_to_stop`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L230) (method)
- [ ] <a id="openpyxl-py-openpyxlwriter-convert-to-fill-l248"></a>[`OpenpyxlWriter._convert_to_fill`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L248) (method)
- [ ] <a id="openpyxl-py-openpyxlwriter-convert-to-side-l311"></a>[`OpenpyxlWriter._convert_to_side`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L311) (method)
- [ ] <a id="openpyxl-py-openpyxlwriter-convert-to-border-l344"></a>[`OpenpyxlWriter._convert_to_border`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L344) (method)
- [ ] <a id="openpyxl-py-openpyxlwriter-convert-to-alignment-l384"></a>[`OpenpyxlWriter._convert_to_alignment`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L384) (method)
- [ ] <a id="openpyxl-py-openpyxlwriter-convert-to-number-format-l407"></a>[`OpenpyxlWriter._convert_to_number_format`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L407) (method)
- [ ] <a id="openpyxl-py-openpyxlwriter-convert-to-protection-l425"></a>[`OpenpyxlWriter._convert_to_protection`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L425) (method)
- [ ] <a id="openpyxl-py-openpyxlwriter-write-cells-l443"></a>[`OpenpyxlWriter._write_cells`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L443) (method)
- [ ] <a id="openpyxl-py-openpyxlwriter-write-cells-write-only-l503"></a>[`OpenpyxlWriter._write_cells_write_only`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L503) (method)
- [ ] <a id="openpyxl-py-openpyxlwriter-write-cells-normal-l585"></a>[`OpenpyxlWriter._write_cells_normal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L585) (method)
- [ ] <a id="openpyxl-py-openpyxlreader-l650"></a>[`OpenpyxlReader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L650) (class) · [`pandas.ExcelFile.OpenpyxlReader`](../objects/pandas/ExcelFile.md#excelfile-openpyxlreader)
- [ ] <a id="openpyxl-py-openpyxlreader-init-l651"></a>[`OpenpyxlReader.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L651) (method)
- [ ] <a id="openpyxl-py-openpyxlreader-workbook-class-l684"></a>[`OpenpyxlReader._workbook_class`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L684) (method)
- [ ] <a id="openpyxl-py-openpyxlreader-load-workbook-l689"></a>[`OpenpyxlReader.load_workbook`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L689) (method)
- [ ] <a id="openpyxl-py-openpyxlreader-sheet-names-l702"></a>[`OpenpyxlReader.sheet_names`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L702) (method)
- [ ] <a id="openpyxl-py-openpyxlreader-get-sheet-by-name-l705"></a>[`OpenpyxlReader.get_sheet_by_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L705) (method)
- [ ] <a id="openpyxl-py-openpyxlreader-get-sheet-by-index-l709"></a>[`OpenpyxlReader.get_sheet_by_index`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L709) (method)
- [ ] <a id="openpyxl-py-openpyxlreader-convert-cell-l713"></a>[`OpenpyxlReader._convert_cell`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L713) (method)
- [ ] <a id="openpyxl-py-openpyxlreader-get-sheet-data-l731"></a>[`OpenpyxlReader.get_sheet_data`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L731) (method)

<a id="section-pandas-io-excel-pyxlsb-py"></a>

## `pandas/io/excel/_pyxlsb.py`

<a id="file-pandas-io-excel-pyxlsb-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_pyxlsb.py)

- [ ] <a id="pyxlsb-py-pyxlsbreader-l30"></a>[`PyxlsbReader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_pyxlsb.py#L30) (class) · [`pandas.ExcelFile.PyxlsbReader`](../objects/pandas/ExcelFile.md#excelfile-pyxlsbreader)
- [ ] <a id="pyxlsb-py-pyxlsbreader-init-l31"></a>[`PyxlsbReader.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_pyxlsb.py#L31) (method)
- [ ] <a id="pyxlsb-py-pyxlsbreader-workbook-class-l72"></a>[`PyxlsbReader._workbook_class`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_pyxlsb.py#L72) (method)
- [ ] <a id="pyxlsb-py-pyxlsbreader-load-workbook-l77"></a>[`PyxlsbReader.load_workbook`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_pyxlsb.py#L77) (method)
- [ ] <a id="pyxlsb-py-pyxlsbreader-sheet-names-l91"></a>[`PyxlsbReader.sheet_names`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_pyxlsb.py#L91) (method)
- [ ] <a id="pyxlsb-py-pyxlsbreader-get-sheet-by-name-l94"></a>[`PyxlsbReader.get_sheet_by_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_pyxlsb.py#L94) (method)
- [ ] <a id="pyxlsb-py-pyxlsbreader-get-sheet-by-index-l98"></a>[`PyxlsbReader.get_sheet_by_index`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_pyxlsb.py#L98) (method)
- [ ] <a id="pyxlsb-py-pyxlsbreader-convert-cell-l104"></a>[`PyxlsbReader._convert_cell`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_pyxlsb.py#L104) (method)
- [ ] <a id="pyxlsb-py-pyxlsbreader-get-sheet-data-l118"></a>[`PyxlsbReader.get_sheet_data`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_pyxlsb.py#L118) (method)

<a id="section-pandas-io-excel-util-py"></a>

## `pandas/io/excel/_util.py`

<a id="file-pandas-io-excel-util-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_util.py)

- [ ] <a id="util-py-register-writer-l35"></a>[`register_writer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_util.py#L35) (function)
- [ ] <a id="util-py-get-default-engine-l51"></a>[`get_default_engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_util.py#L51) (function)
- [ ] <a id="util-py-get-writer-l98"></a>[`get_writer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_util.py#L98) (function)
- [ ] <a id="util-py-excel2num-l105"></a>[`_excel2num`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_util.py#L105) (function)
- [ ] <a id="util-py-range2cols-l137"></a>[`_range2cols`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_util.py#L137) (function)
- [ ] <a id="util-py-maybe-convert-usecols-l171"></a>[`maybe_convert_usecols`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_util.py#L171) (function)
- [ ] <a id="util-py-maybe-convert-usecols-l175"></a>[`maybe_convert_usecols`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_util.py#L175) (function)
- [ ] <a id="util-py-maybe-convert-usecols-l179"></a>[`maybe_convert_usecols`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_util.py#L179) (function)
- [ ] <a id="util-py-maybe-convert-usecols-l183"></a>[`maybe_convert_usecols`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_util.py#L183) (function)
- [ ] <a id="util-py-maybe-convert-usecols-l186"></a>[`maybe_convert_usecols`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_util.py#L186) (function)
- [ ] <a id="util-py-validate-freeze-panes-l217"></a>[`validate_freeze_panes`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_util.py#L217) (function)
- [ ] <a id="util-py-fill-mi-header-l236"></a>[`fill_mi_header`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_util.py#L236) (function)
- [ ] <a id="util-py-pop-header-name-l271"></a>[`pop_header_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_util.py#L271) (function)
- [ ] <a id="util-py-combine-kwargs-l306"></a>[`combine_kwargs`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_util.py#L306) (function)

<a id="section-pandas-io-excel-xlrd-py"></a>

## `pandas/io/excel/_xlrd.py`

<a id="file-pandas-io-excel-xlrd-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlrd.py)

- [ ] <a id="xlrd-py-xlrdreader-l31"></a>[`XlrdReader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlrd.py#L31) (class) · [`pandas.ExcelFile.XlrdReader`](../objects/pandas/ExcelFile.md#excelfile-xlrdreader)
- [ ] <a id="xlrd-py-xlrdreader-init-l32"></a>[`XlrdReader.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlrd.py#L32) (method)
- [ ] <a id="xlrd-py-xlrdreader-workbook-class-l73"></a>[`XlrdReader._workbook_class`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlrd.py#L73) (method)
- [ ] <a id="xlrd-py-xlrdreader-load-workbook-l78"></a>[`XlrdReader.load_workbook`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlrd.py#L78) (method)
- [ ] <a id="xlrd-py-xlrdreader-sheet-names-l88"></a>[`XlrdReader.sheet_names`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlrd.py#L88) (method)
- [ ] <a id="xlrd-py-xlrdreader-get-sheet-by-name-l91"></a>[`XlrdReader.get_sheet_by_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlrd.py#L91) (method)
- [ ] <a id="xlrd-py-xlrdreader-get-sheet-by-index-l95"></a>[`XlrdReader.get_sheet_by_index`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlrd.py#L95) (method)
- [ ] <a id="xlrd-py-xlrdreader-get-sheet-data-l99"></a>[`XlrdReader.get_sheet_data`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlrd.py#L99) (method)
- [ ] <a id="xlrd-py-xlrdreader-get-sheet-data-parse-cell-l112"></a>[`XlrdReader.get_sheet_data._parse_cell`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlrd.py#L112) (nested)

<a id="section-pandas-io-excel-xlsxwriter-py"></a>

## `pandas/io/excel/_xlsxwriter.py`

<a id="file-pandas-io-excel-xlsxwriter-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlsxwriter.py)

- [ ] <a id="xlsxwriter-py-xlsxstyler-l26"></a>[`_XlsxStyler`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlsxwriter.py#L26) (class)
- [ ] <a id="xlsxwriter-py-xlsxstyler-convert-l98"></a>[`_XlsxStyler.convert`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlsxwriter.py#L98) (method)
- [ ] <a id="xlsxwriter-py-xlsxwriter-l182"></a>[`XlsxWriter`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlsxwriter.py#L182) (class)
- [ ] <a id="xlsxwriter-py-xlsxwriter-init-l186"></a>[`XlsxWriter.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlsxwriter.py#L186) (method)
- [ ] <a id="xlsxwriter-py-xlsxwriter-book-l224"></a>[`XlsxWriter.book`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlsxwriter.py#L224) (method)
- [ ] <a id="xlsxwriter-py-xlsxwriter-sheets-l233"></a>[`XlsxWriter.sheets`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlsxwriter.py#L233) (method)
- [ ] <a id="xlsxwriter-py-xlsxwriter-save-l237"></a>[`XlsxWriter._save`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlsxwriter.py#L237) (method)
- [ ] <a id="xlsxwriter-py-xlsxwriter-write-cells-l243"></a>[`XlsxWriter._write_cells`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlsxwriter.py#L243) (method)
