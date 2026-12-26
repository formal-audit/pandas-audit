# Parameter choices for Other members in io.sql

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

[io.sql.SQLTable](#section-pandas-io-sql-sqltable) · [io.sql.SQLTable.insert](#section-pandas-io-sql-sqltable-insert) · [io.sql.SQLTable.read](#section-pandas-io-sql-sqltable-read)

<a id="section-pandas-io-sql-sqltable"></a>

## [`pandas.io.sql.SQLTable`](../../modules/pandas.io.sql.md#io-sql-sqltable)

- [ ] <a id="io-sql-sqltable-if-exists-append"></a>`pandas.io.sql.SQLTable(if_exists='append')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-sql-sqltable-if-exists-delete-rows"></a>`pandas.io.sql.SQLTable(if_exists='delete_rows')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-sql-sqltable-if-exists-fail"></a>`pandas.io.sql.SQLTable(if_exists='fail')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-sql-sqltable-if-exists-replace"></a>`pandas.io.sql.SQLTable(if_exists='replace')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-sql-sqltable-index-false"></a>`pandas.io.sql.SQLTable(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="io-sql-sqltable-index-true"></a>`pandas.io.sql.SQLTable(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default

<a id="section-pandas-io-sql-sqltable-insert"></a>

## [`pandas.io.sql.SQLTable.insert`](../../objects/io.sql/SQLTable.md#io-sql-sqltable-insert)

- [ ] <a id="io-sql-sqltable-insert-method-multi"></a>`pandas.io.sql.SQLTable.insert(method='multi')` Track column order, overlapping assignments, alignment and duplicate labels. Verify source mutation rules. annotation
- [ ] <a id="io-sql-sqltable-insert-method-none"></a>`pandas.io.sql.SQLTable.insert(method=None)` Track column order, overlapping assignments, alignment and duplicate labels. Verify source mutation rules. annotation

<a id="section-pandas-io-sql-sqltable-read"></a>

## [`pandas.io.sql.SQLTable.read`](../../objects/io.sql/SQLTable.md#io-sql-sqltable-read)

- [ ] <a id="io-sql-sqltable-read-coerce-float-false"></a>`pandas.io.sql.SQLTable.read(coerce_float=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-sql-sqltable-read-coerce-float-true"></a>`pandas.io.sql.SQLTable.read(coerce_float=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-sql-sqltable-read-dtype-backend-numpy"></a>`pandas.io.sql.SQLTable.read(dtype_backend='numpy')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-sql-sqltable-read-dtype-backend-numpy-nullable"></a>`pandas.io.sql.SQLTable.read(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="io-sql-sqltable-read-dtype-backend-pyarrow"></a>`pandas.io.sql.SQLTable.read(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
