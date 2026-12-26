# `pandas.api.internals`

[All topics](../README.md) · [Module map](README.md) · [Objects](../objects/README.md) · [Audit guide](../guide.md)

Follow a linked name for its review. Import visibility alone does not establish a public guarantee.

[Access](#section-access) · [Other visible names](#section-other-visible-names) · [Functions](#section-functions)

<a id="section-access"></a>

## Access

- [ ] <a id="api-internals"></a>[`pandas.api.internals`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/index.html) Check fresh import, exported names, lazy attributes and optional dependency behavior. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/api/internals.py#L1)

<a id="section-other-visible-names"></a>

## Other visible names

- [ ] <a id="api-internals-arraylike"></a>[`pandas.api.internals.ArrayLike`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_typing.py#L98) (exposed) Compare the value and type with the underlying state. Check availability, mutability and invalidation after a change.
- [ ] <a id="api-internals-dataframe"></a>[`pandas.api.internals.DataFrame`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/frame.py#L282) (exposed) Reconstruct the labeled data from the input. Check index alignment, ragged input, dtype inference and mutation through shared buffers. [Alias target](../reference/frame.md#dataframe) · [Choices](../interfaces/modes/exposed.md#api-internals-dataframe-copy-false) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/apply/test_frame_apply.py#L1859)
- [ ] <a id="api-internals-index"></a>[`pandas.api.internals.Index`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexes/base.py#L316) (exposed) Check inferred subclass, dtype, names, label order, duplicates and sharing with the input. [Alias target](../reference/indexing.md#index) · [Choices](../interfaces/modes/exposed.md#api-internals-index-copy-false) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/indexes/base_class/test_constructors.py#L48)
- [ ] <a id="api-internals-np"></a>[`pandas.api.internals.np`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/api/internals.py#L1) (exposed) Check attribute access and direct import independently. Record the providing module and its exports.

<a id="section-functions"></a>

## Functions

- [ ] <a id="api-internals-create-dataframe-from-blocks"></a>[`pandas.api.internals.create_dataframe_from_blocks`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/api/internals.py#L13) Construct a frame from valid placements and transposed numeric blocks. Check column order, dtype and sharing against a standard constructor. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/internals/test_api.py#L98)
