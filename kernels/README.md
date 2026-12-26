# Kernel index

[All topics](../README.md) · [Audit guide](../guide.md) · [Native interfaces](../native/README.md) · [Source definitions](../implementation/README.md)

Start at the [dispatch checklist](dispatch.md) for GroupBy, windows or as-of joins. The [dispatch table](dispatch.csv) records the public operation, branch, bound arguments, selection site and compiled provider. Check the actual input dtype and mask at the call site. A fallback or a different engine can bypass the named kernel.

The [fused specialization checklist](loops.md) follows the installed Cython signature tables. [loops.csv](loops.csv) distinguishes the module exposing a callable from the provider that defines it. A specialization name can include several type parameters. The [source map](../implementation/README.md) covers ordinary functions and generated variants without a fused signature table.

```sh
python3 audit.py --loops 'df.groupby("k")["v"].sum()'
python3 audit.py --loops 's.rolling(4).var()'
python3 audit.py --loops pd.merge_asof --limit 8
python3 audit.py --loops pandas._libs.groupby.group_sum
python3 audit.py --definitions group_sum
```

For reductions, compare each group or window with a direct calculation. Track the input dtype, accumulator dtype, output dtype, missing-value mask, order of observations and minimum valid count. For nearest joins, enumerate admissible matches within the same group, including ties and tolerance boundaries.
