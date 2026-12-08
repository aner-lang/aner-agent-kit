# Result in Aner 0.1.3

See the requirements of the selected operation.

## Result.err

```text
Result.err(error: E) -> Result<T,E>
```

Construct an immutable typed wrapper. Optional.some can infer T; absent Optional and both Result alternatives require explicit type arguments. Copies retain wrapper identity; referenced payloads remain shared and traced. Time O(1) wrapper work; wrapper space O(1), plus O(g) generic descriptor construction/copy and receiver validation, owned payload copy costs and normal heap collection.

## Result.is_err

```text
Result.is_err(self: Result<T,E>) -> Bool
```

Inspect or explicitly access the active alternative. Unwrap of an absent/inactive alternative raises a located runtime error; unwrap_or evaluates its default eagerly. Copies retain wrapper identity; referenced payloads remain shared and traced. Time O(1) wrapper work; wrapper space O(1), plus O(g) generic descriptor construction/copy and receiver validation, owned payload copy costs and normal heap collection.

## Result.is_ok

```text
Result.is_ok(self: Result<T,E>) -> Bool
```

Inspect or explicitly access the active alternative. Unwrap of an absent/inactive alternative raises a located runtime error; unwrap_or evaluates its default eagerly. Copies retain wrapper identity; referenced payloads remain shared and traced. Time O(1) wrapper work; wrapper space O(1), plus O(g) generic descriptor construction/copy and receiver validation, owned payload copy costs and normal heap collection.

## Result.ok

```text
Result.ok(value: T) -> Result<T,E>
```

Construct an immutable typed wrapper. Optional.some can infer T; absent Optional and both Result alternatives require explicit type arguments. Copies retain wrapper identity; referenced payloads remain shared and traced. Time O(1) wrapper work; wrapper space O(1), plus O(g) generic descriptor construction/copy and receiver validation, owned payload copy costs and normal heap collection.

## Result.unwrap

```text
Result.unwrap(self: Result<T,E>) -> T
```

Inspect or explicitly access the active alternative. Unwrap of an absent/inactive alternative raises a located runtime error; unwrap_or evaluates its default eagerly. Copies retain wrapper identity; referenced payloads remain shared and traced. Time O(1) wrapper work; wrapper space O(1), plus O(g) generic descriptor construction/copy and receiver validation, owned payload copy costs and normal heap collection.

## Result.unwrap_err

```text
Result.unwrap_err(self: Result<T,E>) -> E
```

Inspect or explicitly access the active alternative. Unwrap of an absent/inactive alternative raises a located runtime error; unwrap_or evaluates its default eagerly. Copies retain wrapper identity; referenced payloads remain shared and traced. Time O(1) wrapper work; wrapper space O(1), plus O(g) generic descriptor construction/copy and receiver validation, owned payload copy costs and normal heap collection.

## Result.unwrap_or

```text
Result.unwrap_or(self: Result<T,E>, default: T) -> T
```

Inspect or explicitly access the active alternative. Unwrap of an absent/inactive alternative raises a located runtime error; unwrap_or evaluates its default eagerly. Copies retain wrapper identity; referenced payloads remain shared and traced. Time O(1) wrapper work; wrapper space O(1), plus O(g) generic descriptor construction/copy and receiver validation, owned payload copy costs and normal heap collection.
