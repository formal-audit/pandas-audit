# Process, build and plugin settings

[All topics](../README.md) · [Index](README.md) · [Evidence](environment.csv) · [Audit guide](../guide.md)

Use a fresh process for import-time settings. Record the effective configuration.

[Meson](#section-meson) · [Process settings](#section-process-settings) · [Wheel entry points](#section-wheel-entry-points)

<a id="section-meson"></a>

## Meson

- [ ] <a id="strict-c-sanitize"></a>[`strict_c_sanitize`](https://pandas.pydata.org/pandas-docs/version/3.1/index.html#module-pandas) Inspect the compiler flags for handwritten native code and for Cython output under undefined behavior sanitization. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/meson.options#L1) · [Owner](../modules/pandas.md#pandas)

<a id="section-process-settings"></a>

## Process settings

- [ ] <a id="pandas-copy-on-write"></a>[`PANDAS_COPY_ON_WRITE`](https://pandas.pydata.org/pandas-docs/version/3.1/index.html#module-pandas) Compare fresh processes with the variable absent, present and malformed. Record when pandas reads it. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/config_init.py#L433) · [Owner](../modules/pandas.md#pandas)
- [ ] <a id="pandas-future"></a>[`PANDAS_FUTURE`](https://pandas.pydata.org/pandas-docs/version/3.1/index.html#module-pandas) Compare fresh processes with the variable absent, present and malformed. Record when pandas reads it. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/config_init.py#L928) · [Owner](../modules/pandas.md#pandas)
- [ ] <a id="pandas-future-distinguish-nan-and-na"></a>[`PANDAS_FUTURE_DISTINGUISH_NAN_AND_NA`](https://pandas.pydata.org/pandas-docs/version/3.1/index.html#module-pandas) Compare fresh processes with the variable absent, present and malformed. Record when pandas reads it. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/config_init.py#L963) · [Owner](../modules/pandas.md#pandas)
- [ ] <a id="pandas-future-infer-freq-returns-offset"></a>[`PANDAS_FUTURE_INFER_FREQ_RETURNS_OFFSET`](https://pandas.pydata.org/pandas-docs/version/3.1/index.html#module-pandas) Compare fresh processes with the variable absent, present and malformed. Record when pandas reads it. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/config_init.py#L963) · [Owner](../modules/pandas.md#pandas)
- [ ] <a id="pandas-future-infer-string"></a>[`PANDAS_FUTURE_INFER_STRING`](https://pandas.pydata.org/pandas-docs/version/3.1/index.html#module-pandas) Compare fresh processes with the variable absent, present and malformed. Record when pandas reads it. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/config_init.py#L963) · [Owner](../modules/pandas.md#pandas)
- [ ] <a id="pandas-future-python-scalars"></a>[`PANDAS_FUTURE_PYTHON_SCALARS`](https://pandas.pydata.org/pandas-docs/version/3.1/index.html#module-pandas) Compare fresh processes with the variable absent, present and malformed. Record when pandas reads it. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/config_init.py#L963) · [Owner](../modules/pandas.md#pandas)
- [ ] <a id="tz"></a>[`TZ`](https://pandas.pydata.org/pandas-docs/version/3.1/index.html#module-pandas) Compare fresh processes with the variable absent, present and malformed. Record when pandas reads it. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_testing/contexts.py#L90) · [Owner](../modules/pandas.md#pandas)
- [ ] <a id="display"></a>[`DISPLAY`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.read_clipboard.html#pandas.read_clipboard) Compare fresh processes with the variable absent, present and malformed. Record when pandas reads it. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/clipboard/__init__.py#L77) · [Owner](../reference/io.md#read-clipboard)
- [ ] <a id="wayland-display"></a>[`WAYLAND_DISPLAY`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.read_clipboard.html#pandas.read_clipboard) Compare fresh processes with the variable absent, present and malformed. Record when pandas reads it. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/clipboard/__init__.py#L578) · [Owner](../reference/io.md#read-clipboard)
- [ ] <a id="lang"></a>[`LANG`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.show_versions.html#pandas.show_versions) Compare fresh processes with the variable absent, present and malformed. Record when pandas reads it. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_print_versions.py#L52) · [Owner](../reference/testing.md#show-versions)
- [ ] <a id="lc-all"></a>[`LC_ALL`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.show_versions.html#pandas.show_versions) Compare fresh processes with the variable absent, present and malformed. Record when pandas reads it. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/util/_print_versions.py#L51) · [Owner](../reference/testing.md#show-versions)

<a id="section-wheel-entry-points"></a>

## Wheel entry points

- [ ] <a id="pandas-plotting-backends-matplotlib"></a>[`pandas_plotting_backends.matplotlib`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/index.html) Resolve the registered plotting backend on a fresh import. Exercise discovery with and without Matplotlib. [Owner](../modules/pandas.plotting.md#plotting)
