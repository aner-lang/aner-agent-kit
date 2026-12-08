# Optional in Aner 0.1.3

See the requirements of the selected operation.

## Optional.is_none

```text
Optional.is_none(self: Optional<T>) -> Bool
```

Inspect or explicitly access the active alternative. Unwrap of an absent/inactive alternative raises a located runtime error; unwrap_or evaluates its default eagerly. Copies retain wrapper identity; referenced payloads remain shared and traced. Time O(1) wrapper work; wrapper space O(1), plus O(g) generic descriptor construction/copy and receiver validation, owned payload copy costs and normal heap collection.

## Optional.is_some

```text
Optional.is_some(self: Optional<T>) -> Bool
```

Inspect or explicitly access the active alternative. Unwrap of an absent/inactive alternative raises a located runtime error; unwrap_or evaluates its default eagerly. Copies retain wrapper identity; referenced payloads remain shared and traced. Time O(1) wrapper work; wrapper space O(1), plus O(g) generic descriptor construction/copy and receiver validation, owned payload copy costs and normal heap collection.

## Optional.none

```text
Optional.none() -> Optional<T>
```

Construct an immutable typed wrapper. Optional.some can infer T; absent Optional and both Result alternatives require explicit type arguments. Copies retain wrapper identity; referenced payloads remain shared and traced. Time O(1) wrapper work; wrapper space O(1), plus O(g) generic descriptor construction/copy and receiver validation, owned payload copy costs and normal heap collection.

## Optional.some

```text
Optional.some(value: T) -> Optional<T>
```

Construct an immutable typed wrapper. Optional.some can infer T; absent Optional and both Result alternatives require explicit type arguments. Copies retain wrapper identity; referenced payloads remain shared and traced. Time O(1) wrapper work; wrapper space O(1), plus O(g) generic descriptor construction/copy and receiver validation, owned payload copy costs and normal heap collection.

## Optional.unwrap

```text
Optional.unwrap(self: Optional<T>) -> T
```

Inspect or explicitly access the active alternative. Unwrap of an absent/inactive alternative raises a located runtime error; unwrap_or evaluates its default eagerly. Copies retain wrapper identity; referenced payloads remain shared and traced. Time O(1) wrapper work; wrapper space O(1), plus O(g) generic descriptor construction/copy and receiver validation, owned payload copy costs and normal heap collection.

## Optional.unwrap_or

```text
Optional.unwrap_or(self: Optional<T>, default: T) -> T
```

Inspect or explicitly access the active alternative. Unwrap of an absent/inactive alternative raises a located runtime error; unwrap_or evaluates its default eagerly. Copies retain wrapper identity; referenced payloads remain shared and traced. Time O(1) wrapper work; wrapper space O(1), plus O(g) generic descriptor construction/copy and receiver validation, owned payload copy costs and normal heap collection.
