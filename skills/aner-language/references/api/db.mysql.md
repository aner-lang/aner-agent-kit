# db.mysql in Aner 0.1.3

Requires the matching compiled native database connector and access to the requested database.

`import aner.db.mysql`

## db.mysql.connect

```text
db.mysql.connect(host: String, port: Int64, database: String, user: String, password: SecretRef) -> DBConnection
db.mysql.connect(host: String, port: Int64, database: String, user: String, password: SecretRef, sslmode: String) -> DBConnection
db.mysql.connect(host: String, port: Int64, database: String, user: String, password: SecretRef, sslmode: String, timeout_seconds: Int64) -> DBConnection
```

Open a native MariaDB Connector/C session with an opaque aner.secrets password reference. Defaults: verify-full TLS and 10-second connection timeout. Query execution and network latency depend on the server; no Python process or HTTP bridge is used. Errors omit raw server messages and credentials.

## mysql.connect

```text
mysql.connect(host: String, port: Int64, database: String, user: String, password: SecretRef) -> DBConnection
mysql.connect(host: String, port: Int64, database: String, user: String, password: SecretRef, sslmode: String) -> DBConnection
mysql.connect(host: String, port: Int64, database: String, user: String, password: SecretRef, sslmode: String, timeout_seconds: Int64) -> DBConnection
```

Open a native MariaDB Connector/C session with an opaque aner.secrets password reference. Defaults: verify-full TLS and 10-second connection timeout. Query execution and network latency depend on the server; no Python process or HTTP bridge is used. Errors omit raw server messages and credentials.
