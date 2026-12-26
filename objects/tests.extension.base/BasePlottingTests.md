# `pandas.tests.extension.base.BasePlottingTests`

[All topics](../../README.md) · [Owner](../../modules/pandas.tests.extension.base.md#tests-extension-base-baseplottingtests) · [Object index](../README.md) · [Audit guide](../../guide.md)

Subclass this suite with a concrete extension dtype. Check fixture lookup, required overrides and skip conditions before interpreting pytest results.

<a id="section-methods"></a>

## Methods

- [ ] <a id="tests-extension-base-baseplottingtests-plot-data"></a>[`pandas.tests.extension.base.BasePlottingTests.plot_data`](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) Compare the inherited behavior with a custom override. Check which tests use the value and which dtype or operation determines the expectation. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/plotting.py#L131) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/plotting/frame/test_frame.py#L1533)
- [ ] <a id="tests-extension-base-baseplottingtests-test-plot-on-x-axis"></a>[`pandas.tests.extension.base.BasePlottingTests.test_plot_on_x_axis`](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) Run the inherited test for a concrete extension dtype. Check its fixture assumptions, expected result or exception and any conditions that skip the case. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/plotting.py#L137) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/test_datetime.py#L172)
- [ ] <a id="tests-extension-base-baseplottingtests-test-plot-on-y-axis"></a>[`pandas.tests.extension.base.BasePlottingTests.test_plot_on_y_axis`](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) Run the inherited test for a concrete extension dtype. Check its fixture assumptions, expected result or exception and any conditions that skip the case. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/base/plotting.py#L142) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/extension/json/test_json.py#L444)
