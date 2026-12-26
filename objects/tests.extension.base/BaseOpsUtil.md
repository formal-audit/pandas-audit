# `pandas.tests.extension.base.BaseOpsUtil`

[All topics](../../README.md) · [Owner](../../modules/pandas.tests.extension.base.md#tests-extension-base-baseopsutil) · [Object index](../README.md) · [Audit guide](../../guide.md)

Subclass this suite with a concrete extension dtype. Check fixture lookup, required overrides and skip conditions before interpreting pytest results.

[Methods](#section-methods) · [Properties and attributes](#section-properties-and-attributes) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-methods"></a>

## Methods

- [ ] <a id="tests-extension-base-baseopsutil-check-opname"></a>[`pandas.tests.extension.base.BaseOpsUtil.check_opname`](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) Compare the inherited behavior with a custom override. Check which tests use the value and which dtype or operation determines the expectation. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/ops.py#L67) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/ops.py#L179)
- [ ] <a id="tests-extension-base-baseopsutil-get-op-from-name"></a>[`pandas.tests.extension.base.BaseOpsUtil.get_op_from_name`](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) Compare the inherited behavior with a custom override. Check which tests use the value and which dtype or operation determines the expectation. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/ops.py#L57) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/decimal/test_decimal.py#L454)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="tests-extension-base-baseopsutil-divmod-exc"></a>[`pandas.tests.extension.base.BaseOpsUtil.divmod_exc`](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) Compare the inherited behavior with a custom override. Check which tests use the value and which dtype or operation determines the expectation. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/ops.py#L27) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/test_numpy.py#L266)
- [ ] <a id="tests-extension-base-baseopsutil-frame-scalar-exc"></a>[`pandas.tests.extension.base.BaseOpsUtil.frame_scalar_exc`](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) Compare the inherited behavior with a custom override. Check which tests use the value and which dtype or operation determines the expectation. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/ops.py#L25) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/test_numpy.py#L330)
- [ ] <a id="tests-extension-base-baseopsutil-series-array-exc"></a>[`pandas.tests.extension.base.BaseOpsUtil.series_array_exc`](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) Compare the inherited behavior with a custom override. Check which tests use the value and which dtype or operation determines the expectation. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/ops.py#L26) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/test_numpy.py#L309)
- [ ] <a id="tests-extension-base-baseopsutil-series-scalar-exc"></a>[`pandas.tests.extension.base.BaseOpsUtil.series_scalar_exc`](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) Compare the inherited behavior with a custom override. Check which tests use the value and which dtype or operation determines the expectation. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/ops.py#L24) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/test_numpy.py#L294)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="tests-extension-base-baseopsutil-cast-pointwise-result"></a>[`pandas.tests.extension.base.BaseOpsUtil._cast_pointwise_result`](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) Compare the inherited behavior with a custom override. Check which tests use the value and which dtype or operation determines the expectation. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/ops.py#L48)
- [ ] <a id="tests-extension-base-baseopsutil-get-expected-exception"></a>[`pandas.tests.extension.base.BaseOpsUtil._get_expected_exception`](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) Compare the inherited behavior with a custom override. Check which tests use the value and which dtype or operation determines the expectation. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/ops.py#L29)
