# `pandas.io.excel`

[All topics](../README.md) · [Module map](README.md) · [Objects](../objects/README.md) · [Audit guide](../guide.md)

Follow a linked name for its review. Import visibility alone does not establish a public guarantee.

[Access](#section-access) · [Classes](#section-classes) · [Functions](#section-functions) · [Other visible names](#section-other-visible-names)

<a id="section-access"></a>

## Access

- [ ] <a id="io-excel"></a>[`pandas.io.excel`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/index.html) Check fresh import, exported names, lazy attributes and optional dependency behavior. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/__init__.py#L1)

<a id="section-classes"></a>

## Classes

- [ ] <a id="io-excel-excelfile"></a>[`pandas.io.excel.ExcelFile`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L1568) (exported) Match engine selection to file content, sheet ordering and the lifetime of a borrowed buffer. [Members](../objects/io.excel/ExcelFile.md) · [Alias target](../reference/io.md#excelfile) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/excel/test_writers.py#L1764)
- [ ] <a id="io-excel-excelwriter"></a>[`pandas.io.excel.ExcelWriter`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L990) (exported) Compare create, append, overlay and replacement on an existing sheet. Verify close and engine-specific formatting. [Members](../objects/io.excel/ExcelWriter.md) · [Alias target](../reference/io.md#excelwriter) · [Choices](../interfaces/modes/members.io.excel.md#io-excel-excelwriter-engine-odf) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/excel/test_writers.py#L1693)

<a id="section-functions"></a>

## Functions

- [ ] <a id="io-excel-read-excel"></a>[`pandas.io.excel.read_excel`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_base.py#L163) (exported) Compare name and position selection, multi-sheet output, blank cells, formulas, date systems and merged headers. [Alias target](../reference/io.md#read-excel) · [Choices](../interfaces/modes/members.io.excel.md#io-excel-read-excel-dtype-backend-numpy-nullable) · [Callbacks](../interfaces/callbacks.md#io-excel-read-excel-skiprows) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/excel/test_openpyxl.py#L457)

<a id="section-other-visible-names"></a>

## Other visible names

- [ ] <a id="io-excel-register-writer"></a>[`pandas.io.excel.register_writer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/excel/_util.py#L35) (exposed) Check the signature and preconditions, then compare values, metadata and failure behavior on empty and boundary inputs. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/excel/test_writers.py#L1735)
