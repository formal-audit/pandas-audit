# `pandas.ExcelFile`

[All topics](../../README.md) · [Owner](../../reference/io.md#excelfile) · [Object index](../README.md) · [Audit guide](../../guide.md)

Match engine selection to file content, sheet ordering and the lifetime of a borrowed buffer.

[Properties and attributes](#section-properties-and-attributes) · [Manual entries](#section-manual-entries) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="excelfile-calaminereader"></a>[`pandas.ExcelFile.CalamineReader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_calamine.py#L36) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/excel/test_odswriter.py#L96)
- [ ] <a id="excelfile-odfreader"></a>[`pandas.ExcelFile.ODFReader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_odfreader.py#L29) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/excel/test_odswriter.py#L96)
- [ ] <a id="excelfile-openpyxlreader"></a>[`pandas.ExcelFile.OpenpyxlReader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_openpyxl.py#L650) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/excel/test_openpyxl.py#L172)
- [ ] <a id="excelfile-pyxlsbreader"></a>[`pandas.ExcelFile.PyxlsbReader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_pyxlsb.py#L30) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/excel/test_odswriter.py#L96)
- [ ] <a id="excelfile-xlrdreader"></a>[`pandas.ExcelFile.XlrdReader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_xlrd.py#L31) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/excel/test_odswriter.py#L96)
- [ ] <a id="excelfile-engine"></a>[`pandas.ExcelFile.engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1713) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/excel/test_odswriter.py#L96)
- [ ] <a id="excelfile-storage-options"></a>[`pandas.ExcelFile.storage_options`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1714) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/excel/test_odswriter.py#L96)

<a id="section-manual-entries"></a>

## Manual entries

- [`pandas.ExcelFile.book`](../../reference/io.md#excelfile-book)
- [ ] <a id="excelfile-close"></a>[`pandas.ExcelFile.close`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.ExcelFile.html#pandas.ExcelFile) Check repeated close, failed operations and the lifetime of a borrowed handle. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1976) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/excel/test_odswriter.py#L96)
- [`pandas.ExcelFile.parse`](../../reference/io.md#excelfile-parse)
- [`pandas.ExcelFile.sheet_names`](../../reference/io.md#excelfile-sheet-names)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="excelfile-enter"></a>[`pandas.ExcelFile.__enter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1980) Check early exit, normal exhaustion, exception propagation and ownership of resources. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/excel/test_odswriter.py#L96)
- [ ] <a id="excelfile-exit"></a>[`pandas.ExcelFile.__exit__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1983) Check early exit, normal exhaustion, exception propagation and ownership of resources. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/excel/test_odswriter.py#L96)
- [ ] <a id="excelfile-fspath"></a>[`pandas.ExcelFile.__fspath__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1722) Check the Python protocol on empty, missing and boundary inputs. Verify return type and exception behavior. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/excel/test_odswriter.py#L96)
