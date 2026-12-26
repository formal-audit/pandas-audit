# `pandas.api.extensions.no_default`

[All topics](../../README.md) · [Owner](../../modules/pandas.api.extensions.md#api-extensions-no-default) · [Object index](../README.md) · [Audit guide](../../guide.md)

Compare omitted arguments with explicit None, an ordinary value and the sentinel. Inspect identity, representation and warning selection.

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="api-extensions-no-default-name"></a>[`pandas.api.extensions.no_default.name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyx#L3286) Compare the sentinel name and stored value with its identity after a round trip. Distinguish an omitted parameter from an explicit value. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/dtype.py#L16)
- [ ] <a id="api-extensions-no-default-value"></a>[`pandas.api.extensions.no_default.value`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyx#L3286) Compare the sentinel name and stored value with its identity after a round trip. Distinguish an omitted parameter from an explicit value. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/getitem.py#L394)
