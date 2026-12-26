# `pandas.util`

[All topics](../README.md) · [Source index](README.md) · [Locations](../interfaces/locations.csv) · [Audit guide](../guide.md)

Check inputs, return values, state, errors and callers. Follow a linked spelling to review its public behavior.

[pandas/util/__init__.py](#section-pandas-util-init-py) · [pandas/util/_decorators.py](#section-pandas-util-decorators-py) · [pandas/util/_doctools.py](#section-pandas-util-doctools-py) · [pandas/util/_exceptions.py](#section-pandas-util-exceptions-py) · [pandas/util/_print_versions.py](#section-pandas-util-print-versions-py) · [pandas/util/_test_decorators.py](#section-pandas-util-test-decorators-py) · [pandas/util/_tester.py](#section-pandas-util-tester-py) · [pandas/util/_validators.py](#section-pandas-util-validators-py)

<a id="section-pandas-util-init-py"></a>

## `pandas/util/__init__.py`

<a id="file-pandas-util-init-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/__init__.py)

- [ ] <a id="init-py-getattr-l1"></a>[`__getattr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/__init__.py#L1) (function) · [`pandas.util`](../modules/pandas.util.md#util)
- [ ] <a id="init-py-dir-l28"></a>[`__dir__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/__init__.py#L28) (function)

<a id="section-pandas-util-decorators-py"></a>

## `pandas/util/_decorators.py`

<a id="file-pandas-util-decorators-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py)

- [ ] <a id="decorators-py-deprecate-l30"></a>[`deprecate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L30) (function)
- [ ] <a id="decorators-py-deprecate-wrapper-l69"></a>[`deprecate.wrapper`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L69) (nested)
- [ ] <a id="decorators-py-deprecate-kwarg-l103"></a>[`deprecate_kwarg`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L103) (function)
- [ ] <a id="decorators-py-deprecate-kwarg-deprecate-kwarg-l176"></a>[`deprecate_kwarg._deprecate_kwarg`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L176) (nested)
- [ ] <a id="decorators-py-deprecate-kwarg-deprecate-kwarg-wrapper-l178"></a>[`deprecate_kwarg._deprecate_kwarg.wrapper`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L178) (nested)
- [ ] <a id="decorators-py-format-argument-list-l226"></a>[`_format_argument_list`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L226) (function)
- [ ] <a id="decorators-py-future-version-msg-l264"></a>[`future_version_msg`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L264) (function)
- [ ] <a id="decorators-py-deprecate-nonkeyword-arguments-l272"></a>[`deprecate_nonkeyword_arguments`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L272) (function)
- [ ] <a id="decorators-py-deprecate-nonkeyword-arguments-decorate-l296"></a>[`deprecate_nonkeyword_arguments.decorate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L296) (nested)
- [ ] <a id="decorators-py-deprecate-nonkeyword-arguments-decorate-key-lambda-l318"></a>[`deprecate_nonkeyword_arguments.decorate.key=<lambda>`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L318) (lambda)
- [ ] <a id="decorators-py-deprecate-nonkeyword-arguments-decorate-wrapper-l328"></a>[`deprecate_nonkeyword_arguments.decorate.wrapper`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L328) (nested)
- [ ] <a id="decorators-py-substitution-l348"></a>[`Substitution`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L348) (class)
- [ ] <a id="decorators-py-substitution-init-l377"></a>[`Substitution.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L377) (method)
- [ ] <a id="decorators-py-substitution-call-l390"></a>[`Substitution.__call__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L390) (method)
- [ ] <a id="decorators-py-substitution-update-l394"></a>[`Substitution.update`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L394) (method)
- [ ] <a id="decorators-py-appender-l402"></a>[`Appender`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L402) (class)
- [ ] <a id="decorators-py-appender-init-l424"></a>[`Appender.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L424) (method)
- [ ] <a id="decorators-py-appender-call-l438"></a>[`Appender.__call__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L438) (method)
- [ ] <a id="decorators-py-indent-l446"></a>[`indent`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L446) (function)
- [ ] <a id="decorators-py-set-module-l464"></a>[`set_module`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L464) (function)
- [ ] <a id="decorators-py-set-module-decorator-l477"></a>[`set_module.decorator`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_decorators.py#L477) (nested)

<a id="section-pandas-util-doctools-py"></a>

## `pandas/util/_doctools.py`

<a id="file-pandas-util-doctools-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_doctools.py)

- [ ] <a id="doctools-py-tableplotter-l16"></a>[`TablePlotter`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_doctools.py#L16) (class)
- [ ] <a id="doctools-py-tableplotter-init-l22"></a>[`TablePlotter.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_doctools.py#L22) (method)
- [ ] <a id="doctools-py-tableplotter-shape-l32"></a>[`TablePlotter._shape`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_doctools.py#L32) (method)
- [ ] <a id="doctools-py-tableplotter-get-cells-l39"></a>[`TablePlotter._get_cells`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_doctools.py#L39) (method)
- [ ] <a id="doctools-py-tableplotter-plot-l54"></a>[`TablePlotter.plot`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_doctools.py#L54) (method)
- [ ] <a id="doctools-py-tableplotter-conv-l121"></a>[`TablePlotter._conv`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_doctools.py#L121) (method)
- [ ] <a id="doctools-py-tableplotter-insert-index-l133"></a>[`TablePlotter._insert_index`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_doctools.py#L133) (method)
- [ ] <a id="doctools-py-tableplotter-make-table-l155"></a>[`TablePlotter._make_table`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_doctools.py#L155) (method)
- [ ] <a id="doctools-py-main-l192"></a>[`main`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_doctools.py#L192) (function)

<a id="section-pandas-util-exceptions-py"></a>

## `pandas/util/_exceptions.py`

<a id="file-pandas-util-exceptions-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_exceptions.py)

- [ ] <a id="exceptions-py-rewrite-exception-l19"></a>[`rewrite_exception`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_exceptions.py#L19) (function)
- [ ] <a id="exceptions-py-find-stack-level-l41"></a>[`find_stack_level`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_exceptions.py#L41) (function)
- [ ] <a id="exceptions-py-rewrite-warning-l77"></a>[`rewrite_warning`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_exceptions.py#L77) (function)

<a id="section-pandas-util-print-versions-py"></a>

## `pandas/util/_print_versions.py`

<a id="file-pandas-util-print-versions-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_print_versions.py)

- [ ] <a id="print-versions-py-get-commit-hash-l23"></a>[`_get_commit_hash`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_print_versions.py#L23) (function)
- [ ] <a id="print-versions-py-get-sys-info-l35"></a>[`_get_sys_info`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_print_versions.py#L35) (function)
- [ ] <a id="print-versions-py-get-dependency-info-l57"></a>[`_get_dependency_info`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_print_versions.py#L57) (function)
- [ ] <a id="print-versions-py-show-versions-l90"></a>[`show_versions`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_print_versions.py#L90) (function) · [`pandas.show_versions`](../reference/testing.md#show-versions)

<a id="section-pandas-util-test-decorators-py"></a>

## `pandas/util/_test_decorators.py`

<a id="file-pandas-util-test-decorators-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_test_decorators.py)

- [ ] <a id="test-decorators-py-skip-if-installed-l46"></a>[`skip_if_installed`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_test_decorators.py#L46) (function)
- [ ] <a id="test-decorators-py-skip-if-no-l67"></a>[`skip_if_no`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_test_decorators.py#L67) (function)
- [ ] <a id="test-decorators-py-parametrize-fixture-doc-l125"></a>[`parametrize_fixture_doc`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_test_decorators.py#L125) (function)
- [ ] <a id="test-decorators-py-parametrize-fixture-doc-documented-fixture-l145"></a>[`parametrize_fixture_doc.documented_fixture`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_test_decorators.py#L145) (nested)

<a id="section-pandas-util-tester-py"></a>

## `pandas/util/_tester.py`

<a id="file-pandas-util-tester-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_tester.py)

- [ ] <a id="tester-py-test-l17"></a>[`test`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_tester.py#L17) (function) · [`pandas.test`](../reference/testing.md#test)

<a id="section-pandas-util-validators-py"></a>

## `pandas/util/_validators.py`

<a id="file-pandas-util-validators-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_validators.py)

- [ ] <a id="validators-py-check-arg-length-l36"></a>[`_check_arg_length`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_validators.py#L36) (function)
- [ ] <a id="validators-py-check-for-default-values-l61"></a>[`_check_for_default_values`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_validators.py#L61) (function)
- [ ] <a id="validators-py-validate-args-l101"></a>[`validate_args`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_validators.py#L101) (function)
- [ ] <a id="validators-py-check-for-invalid-keys-l147"></a>[`_check_for_invalid_keys`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_validators.py#L147) (function)
- [ ] <a id="validators-py-validate-kwargs-l164"></a>[`validate_kwargs`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_validators.py#L164) (function)
- [ ] <a id="validators-py-validate-args-and-kwargs-l195"></a>[`validate_args_and_kwargs`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_validators.py#L195) (function)
- [ ] <a id="validators-py-validate-bool-kwarg-l257"></a>[`validate_bool_kwarg`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_validators.py#L257) (function)
- [ ] <a id="validators-py-validate-na-arg-l302"></a>[`validate_na_arg`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_validators.py#L302) (function)
- [ ] <a id="validators-py-validate-percentile-l329"></a>[`validate_percentile`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_validators.py#L329) (function)
- [ ] <a id="validators-py-validate-ascending-l363"></a>[`validate_ascending`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_validators.py#L363) (function)
- [ ] <a id="validators-py-validate-ascending-l367"></a>[`validate_ascending`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_validators.py#L367) (function)
- [ ] <a id="validators-py-validate-ascending-l370"></a>[`validate_ascending`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_validators.py#L370) (function)
- [ ] <a id="validators-py-validate-endpoints-l381"></a>[`validate_endpoints`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_validators.py#L381) (function)
- [ ] <a id="validators-py-validate-inclusive-l414"></a>[`validate_inclusive`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_validators.py#L414) (function)
- [ ] <a id="validators-py-validate-insert-loc-l448"></a>[`validate_insert_loc`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_validators.py#L448) (function)
- [ ] <a id="validators-py-check-dtype-backend-l466"></a>[`check_dtype_backend`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_validators.py#L466) (function)
