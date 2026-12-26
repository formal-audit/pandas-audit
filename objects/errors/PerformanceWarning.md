# `pandas.errors.PerformanceWarning`

[All topics](../../README.md) · [Owner](../../reference/testing.md#errors-performancewarning) · [Object index](../README.md) · [Audit guide](../../guide.md)

Trigger the warning at a public call site. Check its category, message, stack level and behavior under warnings-as-errors.

[Methods](#section-methods) · [Properties and attributes](#section-properties-and-attributes)

<a id="section-methods"></a>

## Methods

- [ ] <a id="errors-performancewarning-add-note"></a>[`pandas.errors.PerformanceWarning.add_note`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/errors/__init__.py#L64) Exercise the exception raised by the public operation. Verify that attaching diagnostic context preserves the error type and original arguments. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_put.py#L274)
- [ ] <a id="errors-performancewarning-with-traceback"></a>[`pandas.errors.PerformanceWarning.with_traceback`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/errors/__init__.py#L64) Exercise the exception raised by the public operation. Verify that attaching diagnostic context preserves the error type and original arguments. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_put.py#L274)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="errors-performancewarning-args"></a>[`pandas.errors.PerformanceWarning.args`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/errors/__init__.py#L64) Trigger the diagnostic and compare the arguments and version information with the public call and warning category. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_put.py#L274)
