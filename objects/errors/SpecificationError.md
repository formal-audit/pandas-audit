# `pandas.errors.SpecificationError`

[All topics](../../README.md) · [Owner](../../reference/testing.md#errors-specificationerror) · [Object index](../README.md) · [Audit guide](../../guide.md)

Trigger the documented failure with minimal input. Check type, message, exception chaining and state after failure.

[Methods](#section-methods) · [Properties and attributes](#section-properties-and-attributes)

<a id="section-methods"></a>

## Methods

- [ ] <a id="errors-specificationerror-add-note"></a>[`pandas.errors.SpecificationError.add_note`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/errors/__init__.py#L656) Exercise the exception raised by the public operation. Verify that attaching diagnostic context preserves the error type and original arguments. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_resample_api.py#L565)
- [ ] <a id="errors-specificationerror-with-traceback"></a>[`pandas.errors.SpecificationError.with_traceback`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/errors/__init__.py#L656) Exercise the exception raised by the public operation. Verify that attaching diagnostic context preserves the error type and original arguments. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_resample_api.py#L565)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="errors-specificationerror-args"></a>[`pandas.errors.SpecificationError.args`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/errors/__init__.py#L656) Trigger the diagnostic and compare the arguments and version information with the public call and warning category. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/resample/test_resample_api.py#L565)
