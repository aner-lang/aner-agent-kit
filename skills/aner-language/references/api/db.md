# db in Aner 0.1.3

Check db.available for the native driver before connecting.

`import aner.db`

## db.available

```text
db.available(driver: String) -> Bool
```

Check whether this Aner binary includes the selected native driver. No network or secret lookup occurs. SQL Server still needs an installed compatible ODBC driver at execution time.

## db.boolean

```text
db.boolean(result: DBResult, row: Int64, column: Int64) -> Bool
```

Require a Bool column and read a checked non-NULL cell from normalized t/f text; wrong column types or other text raise an error.

## db.close

```text
db.close(connection: DBConnection) -> Unit
```

Close the shared native session and invalidate all connection aliases. Repeated close is safe; materialized results retain their rows.

## db.cols

```text
db.cols(result: DBResult) -> Int64
```

Read the result column count in O(1) time and space. MongoDB find results have one document column.

## db.column_name

```text
db.column_name(result: DBResult, column: Int64) -> String
```

Copy the name of a checked zero-based result column.

## db.column_type

```text
db.column_type(result: DBResult, column: Int64) -> String
```

Read the normalized Aner type of a checked result column: String, Int64, Float64 or Bool. Unsupported SQL types retain text instead of being guessed.

## db.connected

```text
db.connected(connection: DBConnection) -> Bool
```

Inspect native connection status. PostgreSQL reads libpq status and SQL Server queries the ODBC connection-dead attribute; MySQL and MongoDB perform a native ping. This is not a guarantee that the next request succeeds.

## db.execute

```text
db.execute(connection: DBConnection, sql: String) -> Int64
db.execute(connection: DBConnection, sql: String, parameters: List) -> Int64
```

Execute one native SQL operation with bound values and return the affected-row count. A completed write is not rolled back by a later connection failure; design retries deliberately.

## db.integer

```text
db.integer(result: DBResult, row: Int64, column: Int64) -> Int64
```

Require an Int64 column and strictly parse a checked non-NULL cell as a 64-bit integer. Invalid text or overflow raises an error.

## db.is_null

```text
db.is_null(result: DBResult, row: Int64, column: Int64) -> Bool
```

Test a checked SQL cell for NULL before a typed accessor. NULL differs from empty String and zero.

## db.number

```text
db.number(result: DBResult, row: Int64, column: Int64) -> Float64
```

Require a Float64 column and strictly parse a checked non-NULL cell as a finite Float64. Invalid text, overflow or non-finite values raise an error.

## db.query

```text
db.query(connection: DBConnection, sql: String) -> DBResult
db.query(connection: DBConnection, sql: String, parameters: List) -> DBResult
db.query(connection: DBConnection, sql: String, parameters: List, max_rows: Int64) -> DBResult
db.query(connection: DBConnection, sql: String, parameters: List, max_rows: Int64, max_bytes: Int64) -> DBResult
```

Execute one native SQL query with bound values and materialize an immutable result. Defaults: no parameters, 100000 rows and 64 MiB retained bytes. Limits reject excess results without returning partial rows; native driver buffers add memory beyond the retained budget. Use indexed filters and bounded projections.

## db.rows

```text
db.rows(result: DBResult) -> Int64
```

Read the materialized result row count in O(1) time and space.

## db.text

```text
db.text(result: DBResult, row: Int64, column: Int64) -> String
```

Copy text from a checked non-NULL result cell. MongoDB document text is canonical Extended JSON preserving BSON types. NULL access fails.

## db.to_table

```text
db.to_table(result: DBResult, memory_bytes: Int64) -> DataTable
```

Convert the immutable query result to a typed nullable DataTable under an explicit conversion budget. Conversion scans and allocates for result cells; later table.to_tensor allocates separate numerical storage. MongoDB results retain the canonical JSON document column.
