# Options and settings

[All topics](../README.md) · [Reference](https://pandas.pydata.org/pandas-docs/version/3.1/reference/options.html) · [Interfaces](../interfaces/README.md) · [Audit guide](../guide.md)

Check the registered default, validation and restoration, including nested contexts and exceptional exits.

[Working with options](#section-working-with-options) · [Numeric formatting](#section-numeric-formatting)

<a id="section-working-with-options"></a>

## Working with options

- [ ] <a id="describe-option"></a>[`pandas.describe_option`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.describe_option.html#pandas.describe_option) Compare exact and partial option keys, validation and restoration after nested contexts and exceptions. [Choices](../interfaces/modes/options.md#describe-option-print-desc-false) · [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L304)
- [ ] <a id="reset-option"></a>[`pandas.reset_option`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.reset_option.html#pandas.reset_option) Compare exact and partial option keys, validation and restoration after nested contexts and exceptions. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L357) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/formats/test_format.py#L161)
- [ ] <a id="get-option"></a>[`pandas.get_option`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.get_option.html#pandas.get_option) Compare exact and partial option keys, validation and restoration after nested contexts and exceptions. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L146) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/copy_view/test_chained_assignment_deprecation.py#L133)
- [ ] <a id="set-option"></a>[`pandas.set_option`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.set_option.html#pandas.set_option) Compare exact and partial option keys, validation and restoration after nested contexts and exceptions. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L227) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/formats/test_eng_formatting.py#L39)
- [ ] <a id="option-context"></a>[`pandas.option_context`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.option_context.html#pandas.option_context) Compare exact and partial option keys, validation and restoration after nested contexts and exceptions. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L469) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/util/test_numba.py#L11)

<a id="section-numeric-formatting"></a>

## Numeric formatting

- [ ] <a id="set-eng-float-format"></a>[`pandas.set_eng_float_format`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.set_eng_float_format.html#pandas.set_eng_float_format) Check signs, SI boundaries, rounding, missing values and restoration of the previous formatter. [Choices](../interfaces/modes/options.md#set-eng-float-format-use-eng-prefix-false) · [Result members](../interfaces/intermediates.md#options-display-float-format-eng-prefixes) · [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/formats/format.py#L1976) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/formats/test_eng_formatting.py#L25)
