# `pandas.errors.AbstractMethodError`

[All topics](../../README.md) · [Owner](../../reference/testing.md#errors-abstractmethoderror) · [Object index](../README.md) · [Audit guide](../../guide.md)

Trigger the documented failure with minimal input. Check type, message, exception chaining and state after failure.

[Methods](#section-methods) · [Properties and attributes](#section-properties-and-attributes) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-methods"></a>

## Methods

- [ ] <a id="errors-abstractmethoderror-add-note"></a>[`pandas.errors.AbstractMethodError.add_note`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/errors/__init__.py#L487) Exercise the exception raised by the public operation. Verify that attaching diagnostic context preserves the error type and original arguments. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/test_errors.py#L87)
- [ ] <a id="errors-abstractmethoderror-with-traceback"></a>[`pandas.errors.AbstractMethodError.with_traceback`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/errors/__init__.py#L487) Exercise the exception raised by the public operation. Verify that attaching diagnostic context preserves the error type and original arguments. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/test_errors.py#L87)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="errors-abstractmethoderror-args"></a>[`pandas.errors.AbstractMethodError.args`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/errors/__init__.py#L487) Trigger the diagnostic and compare the arguments and version information with the public call and warning category. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/test_errors.py#L87)
- [ ] <a id="errors-abstractmethoderror-class-instance"></a>[`pandas.errors.AbstractMethodError.class_instance`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/errors/__init__.py#L542) (observed) Trace the assignment condition through the provider. Compare availability before and after that operation, the stored value and invalidation on reuse. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/test_errors.py#L87)
- [ ] <a id="errors-abstractmethoderror-methodtype"></a>[`pandas.errors.AbstractMethodError.methodtype`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/errors/__init__.py#L541) (observed) Trace the assignment condition through the provider. Compare availability before and after that operation, the stored value and invalidation on reuse. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/test_errors.py#L87)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="errors-abstractmethoderror-str"></a>[`pandas.errors.AbstractMethodError.__str__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/errors/__init__.py#L544) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/test_errors.py#L87)
