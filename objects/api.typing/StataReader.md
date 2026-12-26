# `pandas.api.typing.StataReader`

[All topics](../../README.md) · [Owner](../../modules/pandas.api.typing.md#api-typing-statareader) · [Object index](../README.md) · [Audit guide](../../guide.md)

Open a small file with iteration enabled. Compare metadata, encodings, missing codes and concatenated chunks with a whole-file read. Check cleanup on early exit.

[Properties and attributes](#section-properties-and-attributes) · [Methods](#section-methods) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="api-typing-statareader-dtype-map"></a>[`pandas.api.typing.StataReader.DTYPE_MAP`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L875) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing.
- [ ] <a id="api-typing-statareader-dtype-map-xml"></a>[`pandas.api.typing.StataReader.DTYPE_MAP_XML`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L885) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing.
- [ ] <a id="api-typing-statareader-gso"></a>[`pandas.api.typing.StataReader.GSO`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L1614) (observed) Trace the assignment condition through the provider. Compare availability before and after that operation, the stored value and invalidation on reuse.
- [ ] <a id="api-typing-statareader-missing-values"></a>[`pandas.api.typing.StataReader.MISSING_VALUES`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L947) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing.
- [ ] <a id="api-typing-statareader-numpy-type-map"></a>[`pandas.api.typing.StataReader.NUMPY_TYPE_MAP`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L956) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing.
- [ ] <a id="api-typing-statareader-old-type-mapping"></a>[`pandas.api.typing.StataReader.OLD_TYPE_MAPPING`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L937) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing.
- [ ] <a id="api-typing-statareader-old-valid-range"></a>[`pandas.api.typing.StataReader.OLD_VALID_RANGE`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L923) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing.
- [ ] <a id="api-typing-statareader-reserved-words"></a>[`pandas.api.typing.StataReader.RESERVED_WORDS`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L966) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing.
- [ ] <a id="api-typing-statareader-type-map"></a>[`pandas.api.typing.StataReader.TYPE_MAP`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L893) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing.
- [ ] <a id="api-typing-statareader-type-map-xml"></a>[`pandas.api.typing.StataReader.TYPE_MAP_XML`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L894) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing.
- [ ] <a id="api-typing-statareader-valid-range"></a>[`pandas.api.typing.StataReader.VALID_RANGE`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L910) (observed) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing.
- [ ] <a id="api-typing-statareader-data-label"></a>[`pandas.api.typing.StataReader.data_label`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L2023) Match labels to the original variables and codes, including unnamed and repeated labels.
- [ ] <a id="api-typing-statareader-time-stamp"></a>[`pandas.api.typing.StataReader.time_stamp`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L2057) Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing.

<a id="section-methods"></a>

## Methods

- [ ] <a id="api-typing-statareader-get-chunk"></a>[`pandas.api.typing.StataReader.get_chunk`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L1645) Compare adjacent chunks with a full read and check exhaustion after the last row.
- [ ] <a id="api-typing-statareader-read"></a>[`pandas.api.typing.StataReader.read`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L1662) Compare a full read with partial batches, including exhaustion, source position and stream ownership. [Choices](../../interfaces/modes/members.typing.md#api-typing-statareader-read-convert-categoricals-false)
- [ ] <a id="api-typing-statareader-value-labels"></a>[`pandas.api.typing.StataReader.value_labels`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L2105) Match labels to the original variables and codes, including unnamed and repeated labels.
- [ ] <a id="api-typing-statareader-variable-labels"></a>[`pandas.api.typing.StataReader.variable_labels`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L2064) Match labels to the original variables and codes, including unnamed and repeated labels.

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="api-typing-statareader-enter"></a>[`pandas.api.typing.StataReader.__enter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L1185) Check early exit, normal exhaustion, exception propagation and ownership of resources.
- [ ] <a id="api-typing-statareader-exit"></a>[`pandas.api.typing.StataReader.__exit__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L1190) Check early exit, normal exhaustion, exception propagation and ownership of resources.
- [ ] <a id="api-typing-statareader-iter"></a>[`pandas.api.typing.StataReader.__iter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L1031) Compare iteration order, labels and values with direct indexing, including duplicates and empty input.
- [ ] <a id="api-typing-statareader-next"></a>[`pandas.api.typing.StataReader.__next__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/stata.py#L1641) Check early exit, normal exhaustion, exception propagation and ownership of resources.
