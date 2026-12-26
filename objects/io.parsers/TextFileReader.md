# `pandas.io.parsers.TextFileReader`

[All topics](../../README.md) · [Owner](../../reference/io.md#io-parsers-textfilereader) · [Object index](../README.md) · [Audit guide](../../guide.md)

Check the requested batch size, the final partial batch and the lifetime of a caller-owned stream.

[Properties and attributes](#section-properties-and-attributes) · [Manual entries](#section-manual-entries) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="io-parsers-textfilereader-chunksize"></a>[`pandas.io.parsers.TextFileReader.chunksize`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/parsers/readers.py#L2721) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/parser/test_textreader.py#L158)
- [ ] <a id="io-parsers-textfilereader-engine"></a>[`pandas.io.parsers.TextFileReader.engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/parsers/readers.py#L2693) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/parser/test_textreader.py#L158)
- [ ] <a id="io-parsers-textfilereader-handles"></a>[`pandas.io.parsers.TextFileReader.handles`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/parsers/readers.py#L2730) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/parser/test_textreader.py#L158)
- [ ] <a id="io-parsers-textfilereader-nrows"></a>[`pandas.io.parsers.TextFileReader.nrows`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/parsers/readers.py#L2722) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/parser/test_textreader.py#L158)
- [ ] <a id="io-parsers-textfilereader-options"></a>[`pandas.io.parsers.TextFileReader.options`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/parsers/readers.py#L2725) (observed) Resolve every option through its dotted attribute path. Compare with the option functions and check restoration after leaving a context. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/config/test_config.py#L443)
- [ ] <a id="io-parsers-textfilereader-orig-options"></a>[`pandas.io.parsers.TextFileReader.orig_options`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/parsers/readers.py#L2713) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/parser/test_textreader.py#L158)

<a id="section-manual-entries"></a>

## Manual entries

- [`pandas.io.parsers.TextFileReader.close`](../../reference/io.md#io-parsers-textfilereader-close)
- [`pandas.io.parsers.TextFileReader.get_chunk`](../../reference/io.md#io-parsers-textfilereader-get-chunk)
- [`pandas.io.parsers.TextFileReader.read`](../../reference/io.md#io-parsers-textfilereader-read)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="io-parsers-textfilereader-enter"></a>[`pandas.io.parsers.TextFileReader.__enter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/parsers/readers.py#L3172) Check early exit, normal exhaustion, exception propagation and ownership of resources. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/parser/test_textreader.py#L158)
- [ ] <a id="io-parsers-textfilereader-exit"></a>[`pandas.io.parsers.TextFileReader.__exit__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/parsers/readers.py#L3175) Check early exit, normal exhaustion, exception propagation and ownership of resources. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/parser/test_textreader.py#L158)
- [ ] <a id="io-parsers-textfilereader-iter"></a>[`pandas.io.parsers.TextFileReader.__iter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/parsers/readers.py#L2641) Compare iteration order, labels and values with direct indexing, including duplicates and empty input. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/parser/test_textreader.py#L158)
- [ ] <a id="io-parsers-textfilereader-next"></a>[`pandas.io.parsers.TextFileReader.__next__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/parsers/readers.py#L2965) Check early exit, normal exhaustion, exception propagation and ownership of resources. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/parser/test_textreader.py#L158)
