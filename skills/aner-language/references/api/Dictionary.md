# Dictionary in Aner 0.1.3

See the requirements of the selected operation.

## Dictionary.clear

```text
Dictionary.clear(self: Dictionary) -> Unit
```

Remove all entries and release hash buckets. Time O(n + b), where b is bucket capacity; auxiliary space O(1). Releasing owned keys and values adds their destruction cost.

## Dictionary.contains

```text
Dictionary.contains(self: Dictionary, key: Any) -> Bool
```

Return whether the key exists, independently of its value. Time expected O(1), worst O(n) under hash collisions; auxiliary space O(1). Hash costs O(b) for a b-byte String or Bytes key; equal-key comparisons add their byte cost. Temporal and Range hash/compare are O(1).

## Dictionary.copy

```text
Dictionary.copy(self: Dictionary) -> Dictionary
```

Return a shallow independent Dictionary preserving insertion order. Time expected O(n), worst O(n²) under hash collisions; allocated output space O(n). Hash costs O(b) for a b-byte String or Bytes key; equal-key comparisons add their byte cost. Temporal and Range hash/compare are O(1). Copying an owned String or native value adds its copy time and space; nested collections and objects share references.

## Dictionary.get

```text
Dictionary.get(self: Dictionary, key: Any) -> Any
```

Return the stored value, including null. A missing key raises R2901. Time expected O(1), worst O(n) under hash collisions; auxiliary space O(1). Hash costs O(b) for a b-byte String or Bytes key; equal-key comparisons add their byte cost. Temporal and Range hash/compare are O(1). Copying an owned String or native value adds its copy time and space; nested collections and objects share references.

## Dictionary.get_or

```text
Dictionary.get_or(self: Dictionary, key: Any, default: Any) -> Any
```

Return the stored value or default only for a missing key; an existing null is preserved. Time expected O(1), worst O(n) under hash collisions; auxiliary space O(1). Hash costs O(b) for a b-byte String or Bytes key; equal-key comparisons add their byte cost. Temporal and Range hash/compare are O(1). Copying an owned String or native value adds its copy time and space; nested collections and objects share references.

## Dictionary.is_empty

```text
Dictionary.is_empty(self: Dictionary) -> Bool
```

Return whether the Dictionary has no entries. Time O(1); auxiliary space O(1).

## Dictionary.items

```text
Dictionary.items(self: Dictionary) -> List
```

Return an insertion-ordered List of two-element Lists: List(key, value). Time O(n); allocated output space O(n). Copying an owned String or native value adds its copy time and space; nested collections and objects share references.

## Dictionary.keys

```text
Dictionary.keys(self: Dictionary) -> List
```

Return a new List of keys in insertion order. Time O(n); allocated output space O(n). Copying an owned String or native value adds its copy time and space; nested collections and objects share references.

## Dictionary.len

```text
Dictionary.len(self: Dictionary) -> Int64
```

Return the number of key/value pairs. Time O(1); auxiliary space O(1).

## Dictionary.remove

```text
Dictionary.remove(self: Dictionary, key: Any) -> Unit
```

Remove a key if present; removing an absent key does nothing. Time expected O(1), worst O(n) under hash collisions; auxiliary space O(1). Hash costs O(b) for a b-byte String or Bytes key; equal-key comparisons add their byte cost. Temporal and Range hash/compare are O(1). Releasing owned values adds their destruction cost.

## Dictionary.set

```text
Dictionary.set(self: Dictionary, key: Any, value: Any) -> Unit
```

Insert or replace a value; replacement preserves the original insertion position. Time expected amortized O(1), worst O(n) for collisions or rehashing; auxiliary space O(1), worst O(n) during rehashing. Hash costs O(b) for a b-byte String or Bytes key; equal-key comparisons add their byte cost. Temporal and Range hash/compare are O(1). Copying an owned String or native value adds its copy time and space; nested collections and objects share references.

## Dictionary.values

```text
Dictionary.values(self: Dictionary) -> List
```

Return a new List of values in key insertion order. Time O(n); allocated output space O(n). Copying an owned String or native value adds its copy time and space; nested collections and objects share references.
