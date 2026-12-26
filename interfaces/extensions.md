# Extension contracts

[All topics](../README.md) · [Index](README.md) · [Evidence](extensions.csv) · [Audit guide](../guide.md)

Exercise optional hooks through concrete types. Each source link points to an example implementation when the base class omits the hook.

[api.extensions.ExtensionArray](#section-pandas-api-extensions-extensionarray) · [api.extensions.ExtensionDtype](#section-pandas-api-extensions-extensiondtype)

<a id="section-pandas-api-extensions-extensionarray"></a>

## [`pandas.api.extensions.ExtensionArray`](../reference/extensions.md#api-extensions-extensionarray)

- [ ] <a id="api-extensions-extensionarray-arrow-array"></a>`pandas.api.extensions.ExtensionArray.__arrow_array__` Pass a nullable extension array to Arrow with and without a requested type. Check slices, null positions, unsafe casts and the lifetime of shared buffers. [`pandas.arrays.IntegerArray.__arrow_array__`](../objects/arrays/IntegerArray.md#arrays-integerarray-arrow-array) · [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/masked.py#L914)
- [ ] <a id="api-extensions-extensionarray-array-priority"></a>`pandas.api.extensions.ExtensionArray.__array_priority__` Combine a NumPy array and an extension array in both operand orders. Check which implementation handles the operation and whether the result preserves nulls and the extension dtype. [`pandas.arrays.IntegerArray.__array_priority__`](../objects/arrays/IntegerArray.md#arrays-integerarray-array-priority) · [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/masked.py#L803)
- [ ] <a id="api-extensions-extensionarray-handled-types"></a>`pandas.api.extensions.ExtensionArray._HANDLED_TYPES` Compare the operand types declared by an extension array with its ufunc dispatch. Check mixed operands and deferral to a labeled container. [`pandas.arrays.BooleanArray._HANDLED_TYPES`](../objects/arrays/BooleanArray.md#arrays-booleanarray-handled-types) · [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/boolean.py#L383)

<a id="section-pandas-api-extensions-extensiondtype"></a>

## [`pandas.api.extensions.ExtensionDtype`](../reference/extensions.md#api-extensions-extensiondtype)

- [ ] <a id="api-extensions-extensiondtype-from-arrow"></a>`pandas.api.extensions.ExtensionDtype.__from_arrow__` Implement the optional hook on an extension dtype. Verify chunk order, empty chunks, validity and storage ownership during Arrow conversion. [`pandas.Int64Dtype.__from_arrow__`](../objects/pandas/Int64Dtype.md#int64dtype-from-arrow) · [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/arrays/numeric.py#L67)
