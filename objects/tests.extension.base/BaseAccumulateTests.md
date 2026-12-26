# `pandas.tests.extension.base.BaseAccumulateTests`

[All topics](../../README.md) · [Owner](../../modules/pandas.tests.extension.base.md#tests-extension-base-baseaccumulatetests) · [Object index](../README.md) · [Audit guide](../../guide.md)

Subclass this suite with a concrete extension dtype. Check fixture lookup, required overrides and skip conditions before interpreting pytest results.

[Methods](#section-methods) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-methods"></a>

## Methods

- [ ] <a id="tests-extension-base-baseaccumulatetests-check-accumulate"></a>[`pandas.tests.extension.base.BaseAccumulateTests.check_accumulate`](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) Compare the inherited behavior with a custom override. Check which tests use the value and which dtype or operation determines the expectation. [Choices](../../interfaces/modes/members.tests.extension.base.md#tests-extension-base-baseaccumulatetests-check-accumulate-skipna-false) · [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/accumulate.py#L18) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/accumulate.py#L36)
- [ ] <a id="tests-extension-base-baseaccumulatetests-test-accumulate-series"></a>[`pandas.tests.extension.base.BaseAccumulateTests.test_accumulate_series`](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) Run the inherited test for a concrete extension dtype. Check its fixture assumptions, expected result or exception and any conditions that skip the case. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/accumulate.py#L31) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/test_arrow.py#L354)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="tests-extension-base-baseaccumulatetests-supports-accumulation"></a>[`pandas.tests.extension.base.BaseAccumulateTests._supports_accumulation`](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) Compare the inherited behavior with a custom override. Check which tests use the value and which dtype or operation determines the expectation. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/accumulate.py#L13)
