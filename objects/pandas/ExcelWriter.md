# `pandas.ExcelWriter`

[All topics](../../README.md) · [Owner](../../reference/io.md#excelwriter) · [Object index](../README.md) · [Audit guide](../../guide.md)

Compare create, append, overlay and replacement on an existing sheet. Verify close and engine-specific formatting.

[Manual entries](#section-manual-entries) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-manual-entries"></a>

## Manual entries

- [ ] <a id="excelwriter-book"></a>[`pandas.ExcelWriter.book`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.ExcelWriter.html#pandas.ExcelWriter) Check provider type, lifetime and the visibility of workbook edits. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1261)
- [ ] <a id="excelwriter-check-extension"></a>[`pandas.ExcelWriter.check_extension`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.ExcelWriter.html#pandas.ExcelWriter) Compare accepted filename suffixes with the selected engine. Include case variants and a mismatched format. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1437)
- [ ] <a id="excelwriter-close"></a>[`pandas.ExcelWriter.close`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.ExcelWriter.html#pandas.ExcelWriter) Check repeated close, failed operations and the lifetime of a borrowed handle. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1460)
- [ ] <a id="excelwriter-date-format"></a>[`pandas.ExcelWriter.date_format`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.ExcelWriter.html#pandas.ExcelWriter) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1358)
- [ ] <a id="excelwriter-datetime-format"></a>[`pandas.ExcelWriter.datetime_format`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.ExcelWriter.html#pandas.ExcelWriter) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1365) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/tools/test_to_datetime.py#L100)
- [ ] <a id="excelwriter-engine"></a>[`pandas.ExcelWriter.engine`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.ExcelWriter.html#pandas.ExcelWriter) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1251)
- [ ] <a id="excelwriter-if-sheet-exists"></a>[`pandas.ExcelWriter.if_sheet_exists`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.ExcelWriter.html#pandas.ExcelWriter) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1372)
- [ ] <a id="excelwriter-sheets"></a>[`pandas.ExcelWriter.sheets`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.ExcelWriter.html#pandas.ExcelWriter) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1256)
- [ ] <a id="excelwriter-supported-extensions"></a>[`pandas.ExcelWriter.supported_extensions`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.ExcelWriter.html#pandas.ExcelWriter) Compare accepted filename suffixes with the selected engine. Include case variants and a mismatched format. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1246)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="excelwriter-enter"></a>[`pandas.ExcelWriter.__enter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1449) Check early exit, normal exhaustion, exception propagation and ownership of resources.
- [ ] <a id="excelwriter-exit"></a>[`pandas.ExcelWriter.__exit__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1452) Check early exit, normal exhaustion, exception propagation and ownership of resources.
- [ ] <a id="excelwriter-fspath"></a>[`pandas.ExcelWriter.__fspath__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1378) Check the Python protocol on empty, missing and boundary inputs. Verify return type and exception behavior.
