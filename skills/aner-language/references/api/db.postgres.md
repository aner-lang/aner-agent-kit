# db.postgres in Aner 0.1.3

Requires the matching compiled native database connector and access to the requested database.

`import aner.db.postgres`

[Research workflow contracts and current limits](../research-methods.md)

## db.postgres.connect

```text
db.postgres.connect(host: String, port: Int64, database: String, user: String, password: SecretRef) -> DBConnection
db.postgres.connect(host: String, port: Int64, database: String, user: String, password: SecretRef, sslmode: String) -> DBConnection
db.postgres.connect(host: String, port: Int64, database: String, user: String, password: SecretRef, sslmode: String, timeout_seconds: Int64) -> DBConnection
```

Open a native libpq session with an opaque aner.secrets password reference. Defaults: verify-full TLS and 10-second connection timeout. Query execution and network latency depend on the server; no Python process or HTTP bridge is used. Errors omit raw server messages and credentials.

## postgres.connect

```text
postgres.connect(host: String, port: Int64, database: String, user: String, password: SecretRef) -> DBConnection
postgres.connect(host: String, port: Int64, database: String, user: String, password: SecretRef, sslmode: String) -> DBConnection
postgres.connect(host: String, port: Int64, database: String, user: String, password: SecretRef, sslmode: String, timeout_seconds: Int64) -> DBConnection
```

Open a native libpq session with an opaque aner.secrets password reference. Defaults: verify-full TLS and 10-second connection timeout. Query execution and network latency depend on the server; no Python process or HTTP bridge is used. Errors omit raw server messages and credentials.

## postgres.copy_from_table

```text
postgres.copy_from_table(connection: DBConnection, source: DataTable, schema: String, table: String, columns: List, batch_bytes: Int64) -> Int64
```

See the research methods reference for input, output and backend requirements.

## postgres.query_table

```text
postgres.query_table(connection: DBConnection, sql: String, parameters: List, memory_bytes: Int64) -> DataTable
postgres.query_table(connection: DBConnection, sql: String, parameters: List, memory_bytes: Int64, execution: DataExecution) -> DataTable
```

See the research methods reference for input, output and backend requirements.
