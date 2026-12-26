# `pandas.tests.extension.base.BaseUnaryOpsTests`

[All topics](../../README.md) · [Owner](../../modules/pandas.tests.extension.base.md#tests-extension-base-baseunaryopstests) · [Object index](../README.md) · [Audit guide](../../guide.md)

Subclass this suite with a concrete extension dtype. Check fixture lookup, required overrides and skip conditions before interpreting pytest results.

[Methods](#section-methods) · [Properties and attributes](#section-properties-and-attributes) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-methods"></a>

## Methods

- [`pandas.tests.extension.base.BaseUnaryOpsTests.check_opname`](BaseOpsUtil.md#tests-extension-base-baseopsutil-check-opname) · [Shared review](BaseOpsUtil.md#tests-extension-base-baseopsutil-check-opname)
- [`pandas.tests.extension.base.BaseUnaryOpsTests.get_op_from_name`](BaseOpsUtil.md#tests-extension-base-baseopsutil-get-op-from-name) · [Shared review](BaseOpsUtil.md#tests-extension-base-baseopsutil-get-op-from-name)
- [ ] <a id="tests-extension-base-baseunaryopstests-test-invert"></a>[`pandas.tests.extension.base.BaseUnaryOpsTests.test_invert`](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) Run the inherited test for a concrete extension dtype. Check its fixture assumptions, expected result or exception and any conditions that skip the case. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/ops.py#L295) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/test_arrow.py#L633)
- [ ] <a id="tests-extension-base-baseunaryopstests-test-unary-ufunc-dunder-equivalence"></a>[`pandas.tests.extension.base.BaseUnaryOpsTests.test_unary_ufunc_dunder_equivalence`](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) Run the inherited test for a concrete extension dtype. Check its fixture assumptions, expected result or exception and any conditions that skip the case. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/ops.py#L314) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/decimal/test_decimal.py#L189)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [`pandas.tests.extension.base.BaseUnaryOpsTests.divmod_exc`](BaseOpsUtil.md#tests-extension-base-baseopsutil-divmod-exc) · [Shared review](BaseOpsUtil.md#tests-extension-base-baseopsutil-divmod-exc)
- [`pandas.tests.extension.base.BaseUnaryOpsTests.frame_scalar_exc`](BaseOpsUtil.md#tests-extension-base-baseopsutil-frame-scalar-exc) · [Shared review](BaseOpsUtil.md#tests-extension-base-baseopsutil-frame-scalar-exc)
- [`pandas.tests.extension.base.BaseUnaryOpsTests.series_array_exc`](BaseOpsUtil.md#tests-extension-base-baseopsutil-series-array-exc) · [Shared review](BaseOpsUtil.md#tests-extension-base-baseopsutil-series-array-exc)
- [`pandas.tests.extension.base.BaseUnaryOpsTests.series_scalar_exc`](BaseOpsUtil.md#tests-extension-base-baseopsutil-series-scalar-exc) · [Shared review](BaseOpsUtil.md#tests-extension-base-baseopsutil-series-scalar-exc)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [`pandas.tests.extension.base.BaseUnaryOpsTests._cast_pointwise_result`](BaseOpsUtil.md#tests-extension-base-baseopsutil-cast-pointwise-result) · [Shared review](BaseOpsUtil.md#tests-extension-base-baseopsutil-cast-pointwise-result)
- [`pandas.tests.extension.base.BaseUnaryOpsTests._get_expected_exception`](BaseOpsUtil.md#tests-extension-base-baseopsutil-get-expected-exception) · [Shared review](BaseOpsUtil.md#tests-extension-base-baseopsutil-get-expected-exception)
