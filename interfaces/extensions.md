# Extension contracts

[All topics](../README.md) · [Index](README.md) · [Evidence](hooks.csv) · [Audit guide](../guide.md)

Exercise the optional hook through a concrete type. The base class can omit optional implementations.

<a id="section-pandas-api-extensions-extensiondtype"></a>

## [`pandas.api.extensions.ExtensionDtype`](../reference/extensions.md#api-extensions-extensiondtype)

- [ ] <a id="api-extensions-extensiondtype-from-arrow"></a>`pandas.api.extensions.ExtensionDtype.__from_arrow__` Implement the optional hook on an extension dtype. Verify chunk order, empty chunks, validity and storage ownership during Arrow conversion.
