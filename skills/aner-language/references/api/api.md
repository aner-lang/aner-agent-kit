# api in Aner 0.1.3

See the requirements of the selected operation.

`import aner.api`

## api.app

```text
api.app() -> APIApp
```

Create an empty immutable native model API application titled Aner API. Defaults to loopback 127.0.0.1:8000, maximum 256 neural rows and 10000 ms timeout. No network, training or credential resolution occurs. Time and space O(title bytes).

```text
api.app(title: String) -> APIApp
```

Create an immutable application with an explicit title. Register fixed fitted classifier or language model routes before serve. Loopback is the default; external listeners require native TLS and authentication. Time and space O(title bytes).

## api.auth

```text
api.auth(app: APIApp, key: SecretRef) -> APIApp
```

Return a new app protected by one dedicated inbound bearer reference. Token resolves once at startup and must contain at least 32 visible ASCII characters. All routes, including metadata, require it; restart to rotate. No raw-value export. Time and descriptor space O(s).

## api.bind

```text
api.bind(app: APIApp, host: String, port: Int64) -> APIApp
```

Return a new app with explicit IP bind address and port. Default 127.0.0.1:8000. Nonloopback serving requires native TLS and an explicit auth reference; forwarded headers do not establish encryption. No socket is bound by construction. Time and descriptor space O(s).

## api.hostname

```text
api.hostname(app: APIApp, hostname: String) -> APIApp
```

Return a new app with an explicit permitted Host name or IP alias, at most eight. Wildcard binds require a hostname. Supply the externally verified certificate hostname for direct HTTPS; trusted loopback proxies may instead force the loopback Host. No DNS resolution or TLS bypass. Time and descriptor space O(s).

## api.limits

```text
api.limits(app: APIApp, max_rows: Int64, timeout_ms: Int64) -> APIApp
```

Return a new app with admitted neural rows and timeout. TLS handshake, header/body reads, inference admission and response writes share an absolute worker-start budget; slow delivery does not reset it. Expiry may close the connection without HTTP 504. A late native result is discarded after compute. Active CPU/GPU kernels cannot be forcibly preempted. Body remains bounded to 1 MiB and response to 8 MiB. Time and descriptor space O(s).

## api.llm

```text
api.llm(app: APIApp, path: String, client: LLMClient) -> APIApp
```

Return a new app with a fixed completion route accepting prompt and optional generation settings. The provider, model, endpoint and credential remain server configuration. No provider request is sent by the builder. Configuration update time and descriptor space O(s).

```text
api.llm(app: APIApp, path: String, model: LLMModel) -> APIApp
```

Return a new app serving a preloaded native model directly. Accepts prompt or explicit messages, bounded generation settings, optional session identity/reset and NDJSON streaming. Reuses exact-prefix KV in bounded sessions and returns timing/cache telemetry. Requests cannot select another model or change execution configuration.

## api.model

```text
api.model(app: APIApp, path: String, model: FittedClassifier) -> APIApp
```

Return a new app with a fixed neural POST route. Accepts only an inputs matrix with finite numbers and the fitted feature width; returns class predictions and probabilities. Retains training preprocessing, precision and effective device. Configuration update time and descriptor space O(s); immutable fitted storage is shared.

## api.openapi

```text
api.openapi(app: APIApp) -> String
```

Generate OpenAPI 3.1 JSON for the configured model routes and input/output schemas without binding a listener or resolving credentials. Describes bearer requirements when configured. Time and returned space O(schema description bytes).

## api.output_limit

```text
api.output_limit(app: APIApp, max_tokens: Int64) -> APIApp
```

Return a new app with a server-owned output-token ceiling for all LLM routes. Default 512; range 1 through 16384. Request max_tokens exceeding this ceiling is rejected before provider work. Omitted budget uses min(512, ceiling). Pair with authentication and rate admission when exposing cloud work. Time and descriptor space O(s).

## api.rate_limit

```text
api.rate_limit(app: APIApp, requests_per_minute: Int64) -> APIApp
```

Return a new app with a global fixed-minute admission allowance, default 120 and range 1 through 100000. Limit applies to this process and is not distributed or per-user accounting. Time and descriptor space O(s).

## api.serve

```text
api.serve(app: APIApp) -> Unit
```

Run the configured native model API in the foreground until stopped. Four socket workers, eight queued connections and one serialized inference. Validated fixed routes, bounded JSON and sanitized errors; browser Origin requests rejected. Full connection queue closes new connections. Inference cost depends on the configured model.

```text
api.serve(app: APIApp, port: Int64) -> Unit
```

Run the configured foreground native model API with an explicit port override. Default settings and TLS/auth requirements remain unchanged. Checking source never starts a service. Native serving errors use R3301.

## api.session_limit

```text
api.session_limit(app: APIApp, max_sessions: Int64) -> APIApp
```

Return a new app with a server-wide bounded pool of explicit native conversation KV sessions. Default 2, range 1 through 16; idle entries can be evicted, active entries cannot. Does not preallocate contexts or start a listener. Time and descriptor space O(s).

## api.tls

```text
api.tls(app: APIApp, certificate: String, private_key: String) -> APIApp
```

Return a new app using explicit native TLS certificate chain and owner-protected private key files. Files are prepared outside the program, opened once without leaf symlinks, descriptor checked and bounded to 64 KiB each at startup. Private keys must be owner protected. Required for a nonloopback listener; a trusted same-host proxy can instead forward to authenticated loopback HTTP. Time and descriptor space O(s).

## api.tls_available

```text
api.tls_available() -> Bool
```

Report whether this native engine is compiled with direct TLS capability on the current platform. Does not bind a socket, read certificate files, or weaken external listener requirements. Time and auxiliary space O(1).
