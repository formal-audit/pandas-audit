# `pandas.io.json`

[All topics](../README.md) · [Module map](README.md) · [Objects](../objects/README.md) · [Audit guide](../guide.md)

Follow a linked name for its review. Import visibility alone does not establish a public guarantee.

[Access](#section-access) · [Functions](#section-functions) · [Compatibility](#section-compatibility)

<a id="section-access"></a>

## Access

- [ ] <a id="io-json"></a>[`pandas.io.json`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/index.html) Check fresh import, exported names, lazy attributes and optional dependency behavior. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/json/__init__.py#L1) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/json/test_pandas.py#L2004)

<a id="section-functions"></a>

## Functions

- [`pandas.io.json.build_table_schema`](../reference/io.md#io-json-build-table-schema)
- [ ] <a id="io-json-read-json"></a>[`pandas.io.json.read_json`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/json/_json.py#L636) (exported) Exercise each orientation with row labels, ISO timestamps and nullable columns. Check line-delimited and chunked input separately. [Alias target](../reference/io.md#read-json) · [Choices](../interfaces/modes/members.io.json.md#io-json-read-json-compression-bz2) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/json/test_deprecated_kwargs.py#L22)
- [ ] <a id="io-json-to-json"></a>[`pandas.io.json.to_json`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/json/_json.py#L157) (exported) Check field names, nulls, date units and numeric precision with an independent JSON parser before reading the result back. [Choices](../interfaces/modes/members.io.json.md#io-json-to-json-compression-bz2) · [Callbacks](../interfaces/callbacks.md#io-json-to-json-default-handler) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/json/test_compression.py#L92)
- [ ] <a id="io-json-ujson-dumps"></a>[`pandas.io.json.ujson_dumps`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/json/__init__.py#L4) (exported) Round trip Unicode, nullable and nested data. Inspect integer limits, precision, datetimes, key conversion and rejected input. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/json/test_pandas.py#L929)
- [ ] <a id="io-json-ujson-loads"></a>[`pandas.io.json.ujson_loads`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/json/__init__.py#L5) (exported) Round trip Unicode, nullable and nested data. Inspect integer limits, precision, datetimes, key conversion and rejected input.

<a id="section-compatibility"></a>

## Compatibility

- [ ] <a id="io-json-json-normalize"></a>[`pandas.io.json.json_normalize`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.json_normalize.html#pandas.json_normalize) (compatibility) Follow the manual redirect. Check the replacement path and whether the original spelling resolves on this build.
