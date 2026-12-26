# `pandas.api.typing.SASReader`

[All topics](../../README.md) · [Owner](../../modules/pandas.api.typing.md#api-typing-sasreader) · [Object index](../README.md) · [Audit guide](../../guide.md)

Open a small file with iteration enabled. Compare metadata, encodings, missing codes and concatenated chunks with a whole-file read. Check cleanup on early exit.

[Methods](#section-methods) · [Properties and attributes](#section-properties-and-attributes) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-methods"></a>

## Methods

- [ ] <a id="api-typing-sasreader-close"></a>[`pandas.api.typing.SASReader.close`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L46) Check repeated close, failed operations and the lifetime of a borrowed handle.
- [ ] <a id="api-typing-sasreader-get-chunk"></a>[`pandas.api.typing.SASReader.get_chunk`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L451) (observed) Compare adjacent chunks with a full read and check exhaustion after the last row.
- [ ] <a id="api-typing-sasreader-read"></a>[`pandas.api.typing.SASReader.read`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L43) Compare a full read with partial batches, including exhaustion, source position and stream ownership. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/sas/test_sas7bdat.py#L914)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="api-typing-sasreader-columns"></a>[`pandas.api.typing.SASReader.columns`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L37) (observed) Compare axis order and names against the source. Test replacement with a length mismatch and duplicate labels.
- [ ] <a id="api-typing-sasreader-fields"></a>[`pandas.api.typing.SASReader.fields`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L37) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing.
- [ ] <a id="api-typing-sasreader-file-info"></a>[`pandas.api.typing.SASReader.file_info`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L37) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing.
- [ ] <a id="api-typing-sasreader-filepath-or-buffer"></a>[`pandas.api.typing.SASReader.filepath_or_buffer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L37) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing.
- [ ] <a id="api-typing-sasreader-handles"></a>[`pandas.api.typing.SASReader.handles`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L37) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/sas/test_sas7bdat.py#L916)
- [ ] <a id="api-typing-sasreader-member-info"></a>[`pandas.api.typing.SASReader.member_info`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L37) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing.
- [ ] <a id="api-typing-sasreader-nobs"></a>[`pandas.api.typing.SASReader.nobs`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L37) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing.
- [ ] <a id="api-typing-sasreader-record-length"></a>[`pandas.api.typing.SASReader.record_length`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L37) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing.
- [ ] <a id="api-typing-sasreader-record-start"></a>[`pandas.api.typing.SASReader.record_start`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L37) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing.

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="api-typing-sasreader-enter"></a>[`pandas.api.typing.SASReader.__enter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L48) Check early exit, normal exhaustion, exception propagation and ownership of resources.
- [ ] <a id="api-typing-sasreader-exit"></a>[`pandas.api.typing.SASReader.__exit__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L51) Check early exit, normal exhaustion, exception propagation and ownership of resources.
- [ ] <a id="api-typing-sasreader-iter"></a>[`pandas.api.typing.SASReader.__iter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L37) Compare iteration order, labels and values with direct indexing, including duplicates and empty input.
- [ ] <a id="api-typing-sasreader-next"></a>[`pandas.api.typing.SASReader.__next__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L37) Check early exit, normal exhaustion, exception propagation and ownership of resources.
