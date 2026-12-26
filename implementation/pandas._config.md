# `pandas._config`

[All topics](../README.md) · [Source index](README.md) · [Locations](../interfaces/locations.csv) · [Audit guide](../guide.md)

Check inputs, return values, state, errors and callers. Follow a linked spelling to review its public behavior.

[pandas/_config/__init__.py](#section-pandas-config-init-py) · [pandas/_config/config.py](#section-pandas-config-config-py) · [pandas/_config/dates.py](#section-pandas-config-dates-py) · [pandas/_config/display.py](#section-pandas-config-display-py) · [pandas/_config/localization.py](#section-pandas-config-localization-py)

<a id="section-pandas-config-init-py"></a>

## `pandas/_config/__init__.py`

<a id="file-pandas-config-init-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/__init__.py)

- [ ] <a id="init-py-using-string-dtype-l31"></a>[`using_string_dtype`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/__init__.py#L31) (function)
- [ ] <a id="init-py-using-python-scalars-l35"></a>[`using_python_scalars`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/__init__.py#L35) (function)
- [ ] <a id="init-py-is-nan-na-l39"></a>[`is_nan_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/__init__.py#L39) (function)
- [ ] <a id="init-py-using-infer-freq-offset-l43"></a>[`using_infer_freq_offset`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/__init__.py#L43) (function)

<a id="section-pandas-config-config-py"></a>

## `pandas/_config/config.py`

<a id="file-pandas-config-config-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py)

- [ ] <a id="config-py-deprecatedoption-l75"></a>[`DeprecatedOption`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L75) (class)
- [ ] <a id="config-py-registeredoption-l83"></a>[`RegisteredOption`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L83) (class)
- [ ] <a id="config-py-optionerror-l104"></a>[`OptionError`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L104) (class) · [`pandas.errors.OptionError`](../reference/testing.md#errors-optionerror) · [Other names](public.csv)
- [ ] <a id="config-py-get-single-key-l128"></a>[`_get_single_key`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L128) (function)
- [ ] <a id="config-py-get-option-l146"></a>[`get_option`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L146) (function) · [`pandas.get_option`](../reference/options.md#get-option)
- [ ] <a id="config-py-get-option-impl-l193"></a>[`_get_option_impl`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L193) (function)
- [ ] <a id="config-py-set-option-impl-l201"></a>[`_set_option_impl`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L201) (function)
- [ ] <a id="config-py-set-option-l227"></a>[`set_option`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L227) (function) · [`pandas.set_option`](../reference/options.md#set-option)
- [ ] <a id="config-py-describe-option-l304"></a>[`describe_option`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L304) (function) · [`pandas.describe_option`](../reference/options.md#describe-option)
- [ ] <a id="config-py-reset-option-l357"></a>[`reset_option`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L357) (function) · [`pandas.reset_option`](../reference/options.md#reset-option)
- [ ] <a id="config-py-get-default-val-l414"></a>[`get_default_val`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L414) (function)
- [ ] <a id="config-py-dictwrapper-l421"></a>[`DictWrapper`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L421) (class)
- [ ] <a id="config-py-dictwrapper-init-l426"></a>[`DictWrapper.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L426) (method)
- [ ] <a id="config-py-dictwrapper-setattr-l430"></a>[`DictWrapper.__setattr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L430) (method)
- [ ] <a id="config-py-dictwrapper-getattr-l442"></a>[`DictWrapper.__getattr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L442) (method)
- [ ] <a id="config-py-dictwrapper-dir-l456"></a>[`DictWrapper.__dir__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L456) (method)
- [ ] <a id="config-py-option-context-l469"></a>[`option_context`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L469) (function) · [`pandas.option_context`](../reference/options.md#option-context)
- [ ] <a id="config-py-register-option-l540"></a>[`register_option`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L540) (function)
- [ ] <a id="config-py-deprecate-option-l621"></a>[`deprecate_option`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L621) (function)
- [ ] <a id="config-py-select-options-l675"></a>[`_select_options`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L675) (function)
- [ ] <a id="config-py-get-root-l693"></a>[`_get_root`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L693) (function)
- [ ] <a id="config-py-get-deprecated-option-l701"></a>[`_get_deprecated_option`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L701) (function)
- [ ] <a id="config-py-get-registered-option-l717"></a>[`_get_registered_option`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L717) (function)
- [ ] <a id="config-py-translate-key-l728"></a>[`_translate_key`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L728) (function)
- [ ] <a id="config-py-warn-if-deprecated-l740"></a>[`_warn_if_deprecated`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L740) (function)
- [ ] <a id="config-py-build-option-description-l775"></a>[`_build_option_description`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L775) (function)
- [ ] <a id="config-py-config-prefix-l807"></a>[`config_prefix`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L807) (function)
- [ ] <a id="config-py-config-prefix-wrap-l836"></a>[`config_prefix.wrap`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L836) (nested)
- [ ] <a id="config-py-config-prefix-wrap-inner-l837"></a>[`config_prefix.wrap.inner`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L837) (nested)
- [ ] <a id="config-py-is-type-factory-l861"></a>[`is_type_factory`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L861) (function)
- [ ] <a id="config-py-is-type-factory-inner-l875"></a>[`is_type_factory.inner`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L875) (nested)
- [ ] <a id="config-py-is-instance-factory-l882"></a>[`is_instance_factory`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L882) (function)
- [ ] <a id="config-py-is-instance-factory-inner-l900"></a>[`is_instance_factory.inner`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L900) (nested)
- [ ] <a id="config-py-is-one-of-factory-l907"></a>[`is_one_of_factory`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L907) (function)
- [ ] <a id="config-py-is-one-of-factory-inner-l911"></a>[`is_one_of_factory.inner`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L911) (nested)
- [ ] <a id="config-py-is-nonnegative-int-l924"></a>[`is_nonnegative_int`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L924) (function)
- [ ] <a id="config-py-is-callable-l958"></a>[`is_callable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L958) (function)

<a id="section-pandas-config-dates-py"></a>

## `pandas/_config/dates.py`

<a id="file-pandas-config-dates-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/dates.py)


<a id="section-pandas-config-display-py"></a>

## `pandas/_config/display.py`

<a id="file-pandas-config-display-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/display.py)

- [ ] <a id="display-py-detect-console-encoding-l17"></a>[`detect_console_encoding`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/display.py#L17) (function)

<a id="section-pandas-config-localization-py"></a>

## `pandas/_config/localization.py`

<a id="file-pandas-config-localization-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/localization.py)

- [ ] <a id="localization-py-set-locale-l27"></a>[`set_locale`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/localization.py#L27) (function)
- [ ] <a id="localization-py-can-set-locale-l62"></a>[`can_set_locale`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/localization.py#L62) (function)
- [ ] <a id="localization-py-valid-locales-l89"></a>[`_valid_locales`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/localization.py#L89) (function)
- [ ] <a id="localization-py-get-locales-l128"></a>[`_get_locales`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/localization.py#L128) (function)
- [ ] <a id="localization-py-get-locales-l164"></a>[`get_locales`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/localization.py#L164) (function)
