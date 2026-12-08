# db.mongodb in Aner 0.1.3

Requires the matching compiled native database connector and access to the requested database.

`import aner.db.mongodb`

## db.mongodb.command

```text
db.mongodb.command(connection: DBConnection, command_json: String) -> String
db.mongodb.command(connection: DBConnection, command_json: String, max_bytes: Int64) -> String
```

Run a native MongoDB command and return its canonical Extended JSON reply. Default reply budget is 64 MiB, checked after server execution and temporary serialization. A reply-limit error does not reverse an applied write.

## db.mongodb.connect

```text
db.mongodb.connect(host: String, port: Int64, database: String, user: String, password: SecretRef) -> DBConnection
db.mongodb.connect(host: String, port: Int64, database: String, user: String, password: SecretRef, auth_database: String) -> DBConnection
db.mongodb.connect(host: String, port: Int64, database: String, user: String, password: SecretRef, auth_database: String, tls: Bool) -> DBConnection
db.mongodb.connect(host: String, port: Int64, database: String, user: String, password: SecretRef, auth_database: String, tls: Bool, timeout_seconds: Int64) -> DBConnection
```

Open a native libmongoc/libbson session with an opaque aner.secrets password reference. Defaults: auth database admin, verified TLS enabled and 10-second connection timeout. Driver availability does not prove server reachability or credentials. Native diagnostic messages are sanitized.

## db.mongodb.document

```text
db.mongodb.document(result: DBResult, row: Int64) -> String
```

Copy one checked MongoDB result document as canonical Extended JSON, preserving BSON type markers. Equivalent to db.text(result, row, 0).

## db.mongodb.find

```text
db.mongodb.find(connection: DBConnection, collection: String, filter_json: String) -> DBResult
db.mongodb.find(connection: DBConnection, collection: String, filter_json: String, options_json: String) -> DBResult
db.mongodb.find(connection: DBConnection, collection: String, filter_json: String, options_json: String, max_documents: Int64) -> DBResult
db.mongodb.find(connection: DBConnection, collection: String, filter_json: String, options_json: String, max_documents: Int64, max_bytes: Int64) -> DBResult
```

Run a native BSON find and collect canonical Extended JSON documents into one result column. Defaults: options {}, 100000 documents and 64 MiB retained bytes. Over-limit results fail; driver batches and serialization use additional memory. Projection, indexes, batchSize and maxTimeMS control server/cursor work.

## db.mongodb.insert_one

```text
db.mongodb.insert_one(connection: DBConnection, collection: String, document_json: String) -> Int64
```

Insert one native BSON document with acknowledged write semantics and return 1. A lost response can make retrying a non-idempotent insert unsafe.

## mongodb.command

```text
mongodb.command(connection: DBConnection, command_json: String) -> String
mongodb.command(connection: DBConnection, command_json: String, max_bytes: Int64) -> String
```

Run a native MongoDB command and return its canonical Extended JSON reply. Default reply budget is 64 MiB, checked after server execution and temporary serialization. A reply-limit error does not reverse an applied write.

## mongodb.connect

```text
mongodb.connect(host: String, port: Int64, database: String, user: String, password: SecretRef) -> DBConnection
mongodb.connect(host: String, port: Int64, database: String, user: String, password: SecretRef, auth_database: String) -> DBConnection
mongodb.connect(host: String, port: Int64, database: String, user: String, password: SecretRef, auth_database: String, tls: Bool) -> DBConnection
mongodb.connect(host: String, port: Int64, database: String, user: String, password: SecretRef, auth_database: String, tls: Bool, timeout_seconds: Int64) -> DBConnection
```

Open a native libmongoc/libbson session with an opaque aner.secrets password reference. Defaults: auth database admin, verified TLS enabled and 10-second connection timeout. Driver availability does not prove server reachability or credentials. Native diagnostic messages are sanitized.

## mongodb.document

```text
mongodb.document(result: DBResult, row: Int64) -> String
```

Copy one checked MongoDB result document as canonical Extended JSON, preserving BSON type markers. Equivalent to db.text(result, row, 0).

## mongodb.find

```text
mongodb.find(connection: DBConnection, collection: String, filter_json: String) -> DBResult
mongodb.find(connection: DBConnection, collection: String, filter_json: String, options_json: String) -> DBResult
mongodb.find(connection: DBConnection, collection: String, filter_json: String, options_json: String, max_documents: Int64) -> DBResult
mongodb.find(connection: DBConnection, collection: String, filter_json: String, options_json: String, max_documents: Int64, max_bytes: Int64) -> DBResult
```

Run a native BSON find and collect canonical Extended JSON documents into one result column. Defaults: options {}, 100000 documents and 64 MiB retained bytes. Over-limit results fail; driver batches and serialization use additional memory. Projection, indexes, batchSize and maxTimeMS control server/cursor work.

## mongodb.insert_one

```text
mongodb.insert_one(connection: DBConnection, collection: String, document_json: String) -> Int64
```

Insert one native BSON document with acknowledged write semantics and return 1. A lost response can make retrying a non-idempotent insert unsafe.
