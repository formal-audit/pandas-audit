# `pandas.errors.InvalidIndexError`

[All topics](../../README.md) · [Owner](../../reference/testing.md#errors-invalidindexerror) · [Object index](../README.md) · [Audit guide](../../guide.md)

Trigger the documented failure with minimal input. Check type, message, exception chaining and state after failure.

[Methods](#section-methods) · [Properties and attributes](#section-properties-and-attributes)

<a id="section-methods"></a>

## Methods

- [ ] <a id="errors-invalidindexerror-add-note"></a>[`pandas.errors.InvalidIndexError.add_note`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/errors/__init__.py#L612) Exercise the exception raised by the public operation. Verify that attaching diagnostic context preserves the error type and original arguments.
- [ ] <a id="errors-invalidindexerror-with-traceback"></a>[`pandas.errors.InvalidIndexError.with_traceback`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/errors/__init__.py#L612) Exercise the exception raised by the public operation. Verify that attaching diagnostic context preserves the error type and original arguments.

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="errors-invalidindexerror-args"></a>[`pandas.errors.InvalidIndexError.args`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/errors/__init__.py#L612) Trigger the diagnostic and compare the arguments and version information with the public call and warning category. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/indexes/multi/test_get_set.py#L385)
