# `pandas.HDFStore`

[All topics](../../README.md) · [Owner](../../modules/pandas.md#hdfstore) · [Object index](../README.md) · [Audit guide](../../guide.md)

Verify key paths, store modes, locking and cleanup on failure using independent scratch stores.

[Manual entries](#section-manual-entries) · [Methods](#section-methods) · [Properties and attributes](#section-properties-and-attributes) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-manual-entries"></a>

## Manual entries

- [`pandas.HDFStore.append`](../../reference/io.md#hdfstore-append)
- [`pandas.HDFStore.append_to_multiple`](../../reference/io.md#hdfstore-append-to-multiple)
- [`pandas.HDFStore.copy`](../../reference/io.md#hdfstore-copy)
- [`pandas.HDFStore.create_table_index`](../../reference/io.md#hdfstore-create-table-index)
- [`pandas.HDFStore.flush`](../../reference/io.md#hdfstore-flush)
- [`pandas.HDFStore.get`](../../reference/io.md#hdfstore-get)
- [`pandas.HDFStore.get_storer`](../../reference/io.md#hdfstore-get-storer)
- [`pandas.HDFStore.groups`](../../reference/io.md#hdfstore-groups)
- [`pandas.HDFStore.info`](../../reference/io.md#hdfstore-info)
- [`pandas.HDFStore.is_open`](../../reference/io.md#hdfstore-is-open)
- [`pandas.HDFStore.keys`](../../reference/io.md#hdfstore-keys)
- [`pandas.HDFStore.put`](../../reference/io.md#hdfstore-put)
- [`pandas.HDFStore.remove`](../../reference/io.md#hdfstore-remove)
- [`pandas.HDFStore.select`](../../reference/io.md#hdfstore-select)
- [`pandas.HDFStore.select_as_coordinates`](../../reference/io.md#hdfstore-select-as-coordinates)
- [`pandas.HDFStore.select_as_multiple`](../../reference/io.md#hdfstore-select-as-multiple)
- [`pandas.HDFStore.select_column`](../../reference/io.md#hdfstore-select-column)
- [`pandas.HDFStore.walk`](../../reference/io.md#hdfstore-walk)

<a id="section-methods"></a>

## Methods

- [ ] <a id="hdfstore-close"></a>[`pandas.HDFStore.close`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/pytables.py#L850) Check repeated close, failed operations and the lifetime of a borrowed handle. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_file_handling.py#L405)
- [ ] <a id="hdfstore-get-node"></a>[`pandas.HDFStore.get_node`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/pytables.py#L2037) Compare nested paths, metadata and order with a known file tree, including non-pandas nodes. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_categorical.py#L396)
- [ ] <a id="hdfstore-items"></a>[`pandas.HDFStore.items`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/pytables.py#L798) Compare nested paths, metadata and order with a known file tree, including non-pandas nodes. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_categorical.py#L396)
- [ ] <a id="hdfstore-open"></a>[`pandas.HDFStore.open`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/pytables.py#L805) Check flush visibility, reopen, close and repeated calls on a disposable store. [Choices](../../interfaces/modes/members.pandas.md#hdfstore-open-mode-a) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_file_handling.py#L101)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="hdfstore-filename"></a>[`pandas.HDFStore.filename`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/pytables.py#L691) Compare the opened path with the supplied filename and inspect its lifetime after closing the store. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_store.py#L147)
- [ ] <a id="hdfstore-root"></a>[`pandas.HDFStore.root`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/pytables.py#L684) Compare nested paths, metadata and order with a known file tree, including non-pandas nodes. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_categorical.py#L396)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="hdfstore-contains"></a>[`pandas.HDFStore.__contains__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/pytables.py#L713) Check the Python protocol on empty, missing and boundary inputs. Verify return type and exception behavior. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_categorical.py#L396)
- [ ] <a id="hdfstore-delitem"></a>[`pandas.HDFStore.__delitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/pytables.py#L700) Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_categorical.py#L396)
- [ ] <a id="hdfstore-enter"></a>[`pandas.HDFStore.__enter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/pytables.py#L732) Check early exit, normal exhaustion, exception propagation and ownership of resources. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_categorical.py#L396)
- [ ] <a id="hdfstore-exit"></a>[`pandas.HDFStore.__exit__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/pytables.py#L735) Check early exit, normal exhaustion, exception propagation and ownership of resources. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_categorical.py#L396)
- [ ] <a id="hdfstore-fspath"></a>[`pandas.HDFStore.__fspath__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/pytables.py#L680) Check the Python protocol on empty, missing and boundary inputs. Verify return type and exception behavior. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_categorical.py#L396)
- [ ] <a id="hdfstore-getattr"></a>[`pandas.HDFStore.__getattr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/pytables.py#L703) Check forwarding, name collisions and exceptions when an argument or attribute is absent. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_categorical.py#L396)
- [ ] <a id="hdfstore-getitem"></a>[`pandas.HDFStore.__getitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/pytables.py#L694) Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_categorical.py#L396)
- [ ] <a id="hdfstore-iter"></a>[`pandas.HDFStore.__iter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/pytables.py#L795) Compare iteration order, labels and values with direct indexing, including duplicates and empty input. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_categorical.py#L396)
- [ ] <a id="hdfstore-len"></a>[`pandas.HDFStore.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/pytables.py#L725) Check the Python protocol on empty, missing and boundary inputs. Verify return type and exception behavior. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_categorical.py#L396)
- [ ] <a id="hdfstore-repr"></a>[`pandas.HDFStore.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/pytables.py#L728) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_categorical.py#L396)
- [ ] <a id="hdfstore-setitem"></a>[`pandas.HDFStore.__setitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/pytables.py#L697) Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_categorical.py#L396)
