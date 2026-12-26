# Native interfaces

[All topics](../README.md) · [Audit guide](../guide.md) · [Kernels](../kernels/README.md) · [Source definitions](../implementation/README.md)

These private implementation contracts support code tracing. Public entry points and their stability follow the [Python coverage policy](../release/README.md#public-coverage).

| Interface | What the evidence covers |
| --- | --- |
| [Parser and datetime C capsules](capsules.md) | [Slot order, pointer declarations, assignments and implementations](capsules.csv) |
| [Cython capsules](cython.md) | [Names and type signatures](cython.csv) from the installed extensions, including generated utilities |
| [Extension modules](extensions.csv) | Loaded modules under `pandas._libs` and available Cython source paths |
| [Compiled call paths](../kernels/dispatch.md) | Group and window dispatch and the selected direction for as-of joins |

The reader inspects capsule names and Cython metadata. It does not invoke raw function pointers. Check the header together with the creating module and a consumer. Compare return conventions, arguments, buffer sizes, lifetimes and error paths. The source relation distinguishes a direct definition from a module-level fallback or generated code.

```sh
python3 audit.py --abi pd.read_csv --limit 6
python3 audit.py --abi pandas._pandas_datetime_CAPI
python3 audit.py --abi pandas._libs.tslibs.period
python3 audit.py --definitions tokenize_nrows
```
