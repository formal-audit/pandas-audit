# `pandas.io.orc`

[All topics](../README.md) · [Module map](README.md) · [Objects](../objects/README.md) · [Audit guide](../guide.md)

Follow a linked name for its review. Import visibility alone does not establish a public guarantee.

[Access](#section-access) · [Other visible names](#section-other-visible-names)

<a id="section-access"></a>

## Access

- [ ] <a id="io-orc"></a>[`pandas.io.orc`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/orc.py#L1) (exposed) Check fresh import, exported names, lazy attributes and optional dependency behavior.

<a id="section-other-visible-names"></a>

## Other visible names

- [ ] <a id="io-orc-any"></a>[`pandas.io.orc.Any`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/orc.py#L8) (exposed) Check constructor defaults, invariants, representation and behavior on empty or incompatible input.
- [ ] <a id="io-orc-literal"></a>[`pandas.io.orc.Literal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/orc.py#L9) (exposed) Compare the value and type with the underlying state. Check availability, mutability and invalidation after a change.
- [ ] <a id="io-orc-arrow-table-to-pandas"></a>[`pandas.io.orc.arrow_table_to_pandas`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/_util.py#L105) (exposed) Check the signature and preconditions, then compare values, metadata and failure behavior on empty and boundary inputs. [Choices](../interfaces/modes/exposed.md#io-orc-arrow-table-to-pandas-dtype-backend-numpy)
- [ ] <a id="io-orc-check-dtype-backend"></a>[`pandas.io.orc.check_dtype_backend`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_validators.py#L466) (exposed) Check the signature and preconditions, then compare values, metadata and failure behavior on empty and boundary inputs. [Choices](../interfaces/modes/exposed.md#io-orc-check-dtype-backend-dtype-backend-numpy-nullable)
- [ ] <a id="io-orc-default-index"></a>[`pandas.io.orc.default_index`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexes/api.py#L367) (exposed) Check the signature and preconditions, then compare values, metadata and failure behavior on empty and boundary inputs.
- [ ] <a id="io-orc-get-handle"></a>[`pandas.io.orc.get_handle`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/common.py#L707) (exposed) Check the signature and preconditions, then compare values, metadata and failure behavior on empty and boundary inputs. [Choices](../interfaces/modes/exposed.md#io-orc-get-handle-compression-bz2)
- [ ] <a id="io-orc-import-optional-dependency"></a>[`pandas.io.orc.import_optional_dependency`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/compat/_optional.py#L106) (exposed) Check the signature and preconditions, then compare values, metadata and failure behavior on empty and boundary inputs. [Choices](../interfaces/modes/exposed.md#io-orc-import-optional-dependency-errors-ignore)
- [ ] <a id="io-orc-io"></a>[`pandas.io.orc.io`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/orc.py#L1) (exposed) Check attribute access and direct import independently. Record the providing module and its exports.
- [ ] <a id="io-orc-is-fsspec-url"></a>[`pandas.io.orc.is_fsspec_url`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/common.py#L293) (exposed) Check the signature and preconditions, then compare values, metadata and failure behavior on empty and boundary inputs.
- [ ] <a id="io-orc-lib"></a>[`pandas.io.orc.lib`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyx#L1) (exposed) Check attribute access and direct import independently. Record the providing module and its exports.
- [ ] <a id="io-orc-read-orc"></a>[`pandas.io.orc.read_orc`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/orc.py#L43) (exposed) Check column order, nulls, timestamp precision, stripe selection and index preservation against the Arrow schema. [Alias target](../reference/io.md#read-orc) · [Choices](../interfaces/modes/exposed.md#io-orc-read-orc-dtype-backend-numpy-nullable) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/test_orc.py#L53)
- [ ] <a id="io-orc-set-module"></a>[`pandas.io.orc.set_module`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L464) (exposed) Check the signature and preconditions, then compare values, metadata and failure behavior on empty and boundary inputs.
- [ ] <a id="io-orc-suppress-pyarrow-values-warning"></a>[`pandas.io.orc.suppress_pyarrow_values_warning`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/_util.py#L54) (exposed) Check the signature and preconditions, then compare values, metadata and failure behavior on empty and boundary inputs.
- [ ] <a id="io-orc-to-orc"></a>[`pandas.io.orc.to_orc`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/orc.py#L148) (exposed) Check column order, nulls, timestamp precision, stripe selection and index preservation against the Arrow schema. [Choices](../interfaces/modes/exposed.md#io-orc-to-orc-engine-pyarrow)
