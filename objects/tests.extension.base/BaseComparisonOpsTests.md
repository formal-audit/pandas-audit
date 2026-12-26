# `pandas.tests.extension.base.BaseComparisonOpsTests`

[All topics](../../README.md) · [Owner](../../modules/pandas.tests.extension.base.md#tests-extension-base-basecomparisonopstests) · [Object index](../README.md) · [Audit guide](../../guide.md)

Subclass this suite with a concrete extension dtype. Check fixture lookup, required overrides and skip conditions before interpreting pytest results.

[Methods](#section-methods) · [Properties and attributes](#section-properties-and-attributes) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-methods"></a>

## Methods

- [`pandas.tests.extension.base.BaseComparisonOpsTests.check_opname`](BaseOpsUtil.md#tests-extension-base-baseopsutil-check-opname) · [Shared review](BaseOpsUtil.md#tests-extension-base-baseopsutil-check-opname)
- [`pandas.tests.extension.base.BaseComparisonOpsTests.get_op_from_name`](BaseOpsUtil.md#tests-extension-base-baseopsutil-get-op-from-name) · [Shared review](BaseOpsUtil.md#tests-extension-base-baseopsutil-get-op-from-name)
- [ ] <a id="tests-extension-base-basecomparisonopstests-test-compare-array"></a>[`pandas.tests.extension.base.BaseComparisonOpsTests.test_compare_array`](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) Run the inherited test for a concrete extension dtype. Check its fixture assumptions, expected result or exception and any conditions that skip the case. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/ops.py#L288) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/json/test_json.py#L291)
- [ ] <a id="tests-extension-base-basecomparisonopstests-test-compare-scalar"></a>[`pandas.tests.extension.base.BaseComparisonOpsTests.test_compare_scalar`](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) Run the inherited test for a concrete extension dtype. Check its fixture assumptions, expected result or exception and any conditions that skip the case. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/ops.py#L284) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/json/test_json.py#L285)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [`pandas.tests.extension.base.BaseComparisonOpsTests.divmod_exc`](BaseOpsUtil.md#tests-extension-base-baseopsutil-divmod-exc) · [Shared review](BaseOpsUtil.md#tests-extension-base-baseopsutil-divmod-exc)
- [`pandas.tests.extension.base.BaseComparisonOpsTests.frame_scalar_exc`](BaseOpsUtil.md#tests-extension-base-baseopsutil-frame-scalar-exc) · [Shared review](BaseOpsUtil.md#tests-extension-base-baseopsutil-frame-scalar-exc)
- [`pandas.tests.extension.base.BaseComparisonOpsTests.series_array_exc`](BaseOpsUtil.md#tests-extension-base-baseopsutil-series-array-exc) · [Shared review](BaseOpsUtil.md#tests-extension-base-baseopsutil-series-array-exc)
- [`pandas.tests.extension.base.BaseComparisonOpsTests.series_scalar_exc`](BaseOpsUtil.md#tests-extension-base-baseopsutil-series-scalar-exc) · [Shared review](BaseOpsUtil.md#tests-extension-base-baseopsutil-series-scalar-exc)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [`pandas.tests.extension.base.BaseComparisonOpsTests._cast_pointwise_result`](BaseOpsUtil.md#tests-extension-base-baseopsutil-cast-pointwise-result) · [Shared review](BaseOpsUtil.md#tests-extension-base-baseopsutil-cast-pointwise-result)
- [ ] <a id="tests-extension-base-basecomparisonopstests-compare-other"></a>[`pandas.tests.extension.base.BaseComparisonOpsTests._compare_other`](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) Compare the inherited behavior with a custom override. Check which tests use the value and which dtype or operation determines the expectation. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/ops.py#L252)
- [`pandas.tests.extension.base.BaseComparisonOpsTests._get_expected_exception`](BaseOpsUtil.md#tests-extension-base-baseopsutil-get-expected-exception) · [Shared review](BaseOpsUtil.md#tests-extension-base-baseopsutil-get-expected-exception)
