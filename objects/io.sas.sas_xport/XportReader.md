# `pandas.io.sas.sas_xport.XportReader`

[All topics](../../README.md) · [Owner](../../modules/pandas.io.sas.sas_xport.md#io-sas-sas-xport-xportreader) · [Object index](../README.md) · [Audit guide](../../guide.md)

Open a small file with iteration enabled. Compare metadata, encodings, missing codes and concatenated chunks with a whole-file read. Check cleanup on early exit.

[Methods](#section-methods) · [Properties and attributes](#section-properties-and-attributes) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-methods"></a>

## Methods

- [ ] <a id="io-sas-sas-xport-xportreader-close"></a>[`pandas.io.sas.sas_xport.XportReader.close`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L281) (observed) Check repeated close, failed operations and the lifetime of a borrowed handle. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/sas/test_xport.py#L158)
- [ ] <a id="io-sas-sas-xport-xportreader-get-chunk"></a>[`pandas.io.sas.sas_xport.XportReader.get_chunk`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L451) (observed) Compare adjacent chunks with a full read and check exhaustion after the last row. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/sas/test_xport.py#L158)
- [ ] <a id="io-sas-sas-xport-xportreader-read"></a>[`pandas.io.sas.sas_xport.XportReader.read`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L479) (observed) Compare a full read with partial batches, including exhaustion, source position and stream ownership. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/sas/test_xport.py#L158)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="io-sas-sas-xport-xportreader-columns"></a>[`pandas.io.sas.sas_xport.XportReader.columns`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L400) (observed) Compare axis order and names against the source. Test replacement with a length mismatch and duplicate labels. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/sas/test_xport.py#L158)
- [ ] <a id="io-sas-sas-xport-xportreader-fields"></a>[`pandas.io.sas.sas_xport.XportReader.fields`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L382) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Results](../../interfaces/results.md#io-sas-sas-xport-xportreader-fields-key-ntype) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/sas/test_xport.py#L158)
- [ ] <a id="io-sas-sas-xport-xportreader-file-info"></a>[`pandas.io.sas.sas_xport.XportReader.file_info`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L307) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Results](../../interfaces/results.md#io-sas-sas-xport-xportreader-file-info-prefix) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/sas/test_xport.py#L158)
- [ ] <a id="io-sas-sas-xport-xportreader-filepath-or-buffer"></a>[`pandas.io.sas.sas_xport.XportReader.filepath_or_buffer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L273) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/sas/test_xport.py#L158)
- [ ] <a id="io-sas-sas-xport-xportreader-handles"></a>[`pandas.io.sas.sas_xport.XportReader.handles`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L266) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/sas/test_xport.py#L158)
- [ ] <a id="io-sas-sas-xport-xportreader-member-info"></a>[`pandas.io.sas.sas_xport.XportReader.member_info`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L337) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Results](../../interfaces/results.md#io-sas-sas-xport-xportreader-member-info-prefix) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/sas/test_xport.py#L158)
- [ ] <a id="io-sas-sas-xport-xportreader-nobs"></a>[`pandas.io.sas.sas_xport.XportReader.nobs`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L399) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/sas/test_xport.py#L158)
- [ ] <a id="io-sas-sas-xport-xportreader-record-length"></a>[`pandas.io.sas.sas_xport.XportReader.record_length`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L396) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/sas/test_xport.py#L158)
- [ ] <a id="io-sas-sas-xport-xportreader-record-start"></a>[`pandas.io.sas.sas_xport.XportReader.record_start`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L397) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/sas/test_xport.py#L158)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="io-sas-sas-xport-xportreader-enter"></a>[`pandas.io.sas.sas_xport.XportReader.__enter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L48) (observed) Check early exit, normal exhaustion, exception propagation and ownership of resources. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/sas/test_xport.py#L158)
- [ ] <a id="io-sas-sas-xport-xportreader-exit"></a>[`pandas.io.sas.sas_xport.XportReader.__exit__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L51) (observed) Check early exit, normal exhaustion, exception propagation and ownership of resources. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/sas/test_xport.py#L158)
- [ ] <a id="io-sas-sas-xport-xportreader-iter"></a>[`pandas.io.sas.sas_xport.XportReader.__iter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L239) (observed) Compare iteration order, labels and values with direct indexing, including duplicates and empty input. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/sas/test_xport.py#L158)
- [ ] <a id="io-sas-sas-xport-xportreader-next"></a>[`pandas.io.sas.sas_xport.XportReader.__next__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L410) (observed) Check early exit, normal exhaustion, exception propagation and ownership of resources. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/sas/test_xport.py#L158)
