# `pandas.api.extensions`

[All topics](../README.md) · [Module map](README.md) · [Objects](../objects/README.md) · [Audit guide](../guide.md)

Follow a linked name for its review. Import visibility alone does not establish a public guarantee.

[Access](#section-access) · [Classes](#section-classes) · [Data and attributes](#section-data-and-attributes) · [Functions](#section-functions)

<a id="section-access"></a>

## Access

- [ ] <a id="api-extensions"></a>[`pandas.api.extensions`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/index.html) Check fresh import, exported names, lazy attributes and optional dependency behavior. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/api/extensions/__init__.py#L1) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/test_formats.py#L287)

<a id="section-classes"></a>

## Classes

- [`pandas.api.extensions.ExtensionArray`](../reference/extensions.md#api-extensions-extensionarray)
- [`pandas.api.extensions.ExtensionDtype`](../reference/extensions.md#api-extensions-extensiondtype)
- [ ] <a id="api-extensions-extensionscalaropsmixin"></a>[`pandas.api.extensions.ExtensionScalarOpsMixin`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/base.py#L3336) Implement scalar operations on a small extension array. Check reflected dispatch, missing scalars, comparisons, result reconstruction and delegation to labeled containers. [Members](../objects/api.extensions/ExtensionScalarOpsMixin.md)

<a id="section-data-and-attributes"></a>

## Data and attributes

- [ ] <a id="api-extensions-no-default"></a>[`pandas.api.extensions.no_default`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyx#L3286) Compare omitted arguments with explicit None, an ordinary value and the sentinel. Inspect identity, representation and warning selection. [Members](../objects/api.extensions/no_default.md)

<a id="section-functions"></a>

## Functions

- [`pandas.api.extensions.register_dataframe_accessor`](../reference/extensions.md#api-extensions-register-dataframe-accessor)
- [`pandas.api.extensions.register_extension_dtype`](../reference/extensions.md#api-extensions-register-extension-dtype)
- [`pandas.api.extensions.register_index_accessor`](../reference/extensions.md#api-extensions-register-index-accessor)
- [`pandas.api.extensions.register_series_accessor`](../reference/extensions.md#api-extensions-register-series-accessor)
- [ ] <a id="api-extensions-take"></a>[`pandas.api.extensions.take`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/algorithms.py#L1352) Compare positions with direct indexing and distinguish negative indexing from a missing-value fill sentinel. [Choices](../interfaces/modes/members.api.extensions.md#api-extensions-take-allow-fill-false) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/dim2.py#L80)
