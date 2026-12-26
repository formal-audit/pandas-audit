# `pandas.io.parsers`

[All topics](../README.md) · [Module map](README.md) · [Objects](../objects/README.md) · [Audit guide](../guide.md)

Follow a linked name for its review. Import visibility alone does not establish a public guarantee.

[Access](#section-access) · [Classes](#section-classes) · [Functions](#section-functions) · [Submodules](#section-submodules)

<a id="section-access"></a>

## Access

- [ ] <a id="io-parsers"></a>[`pandas.io.parsers`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/index.html) Check fresh import, exported names, lazy attributes and optional dependency behavior. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/parsers/__init__.py#L1)

<a id="section-classes"></a>

## Classes

- [`pandas.io.parsers.TextFileReader`](../reference/io.md#io-parsers-textfilereader)

<a id="section-functions"></a>

## Functions

- [ ] <a id="io-parsers-textparser"></a>[`pandas.io.parsers.TextParser`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/parsers/readers.py#L3184) (exported) Parse records with mixed widths, headers and missing fields. Compare columns, dtype inference, row limits and iteration with the equivalent delimited input. [Choices](../interfaces/modes/members.io.parsers.md#io-parsers-textparser-has-index-names-false) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/parser/common/test_data_list.py#L28)
- [ ] <a id="io-parsers-read-csv"></a>[`pandas.io.parsers.read_csv`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/parsers/readers.py#L1315) Vary quoting, delimiters, embedded newlines and missing tokens. Compare engines and concatenate chunks before checking values, dtypes and row numbers. [Alias target](../reference/io.md#read-csv) · [Choices](../interfaces/modes/members.io.parsers.md#io-parsers-read-csv-cache-dates-false) · [Callbacks](../interfaces/callbacks.md#io-parsers-read-csv-converters) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/parser/test_network.py#L194)
- [ ] <a id="io-parsers-read-fwf"></a>[`pandas.io.parsers.read_fwf`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/parsers/readers.py#L2516) (exported) Place adjacent fields at their exact character boundaries. Compare explicit widths, inferred columns and short final rows. [Alias target](../reference/io.md#read-fwf) · [Choices](../interfaces/modes/members.io.parsers.md#io-parsers-read-fwf-colspecs-infer) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/parser/test_read_fwf.py#L36)
- [ ] <a id="io-parsers-read-table"></a>[`pandas.io.parsers.read_table`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/parsers/readers.py#L1920) (exported) Vary quoting, delimiters, embedded newlines and missing tokens. Compare engines and concatenate chunks before checking values, dtypes and row numbers. [Alias target](../reference/io.md#read-table) · [Choices](../interfaces/modes/members.io.parsers.md#io-parsers-read-table-cache-dates-false) · [Callbacks](../interfaces/callbacks.md#io-parsers-read-table-converters) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/parser/common/test_common_basic.py#L763)

<a id="section-submodules"></a>

## Submodules

- [`pandas.io.parsers.arrow_parser_wrapper`](pandas.io.parsers.arrow_parser_wrapper.md#io-parsers-arrow-parser-wrapper)
- [`pandas.io.parsers.base_parser`](pandas.io.parsers.base_parser.md#io-parsers-base-parser)
- [`pandas.io.parsers.c_parser_wrapper`](pandas.io.parsers.c_parser_wrapper.md#io-parsers-c-parser-wrapper)
- [`pandas.io.parsers.python_parser`](pandas.io.parsers.python_parser.md#io-parsers-python-parser)
- [`pandas.io.parsers.readers`](pandas.io.parsers.readers.md#io-parsers-readers)
