# Parameter choices for Extensions

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

<a id="section-pandas-arrays-numpyextensionarray"></a>

## [`pandas.arrays.NumpyExtensionArray`](../../reference/extensions.md#arrays-numpyextensionarray)

- [ ] <a id="arrays-numpyextensionarray-copy-false"></a>`pandas.arrays.NumpyExtensionArray(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="arrays-numpyextensionarray-copy-true"></a>`pandas.arrays.NumpyExtensionArray(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
