# Set in Aner 0.1.3

See the requirements of the selected operation.

## Set.add

```text
Set.add(self: Set, value: Any) -> Unit
```

Insert a scalar value if absent; a duplicate keeps its original position. Time expected amortized O(1), worst O(n) for collisions or rehashing; auxiliary space O(1), worst O(n) during rehashing. Hash costs O(b) for a b-byte String or Bytes key; equal-key comparisons add their byte cost. Temporal and Range hash/compare are O(1). Copying String storage adds O(b) time and space.

## Set.clear

```text
Set.clear(self: Set) -> Unit
```

Remove all elements and release hash buckets. Time O(n + b), where b is bucket capacity; auxiliary space O(1). Releasing String storage adds its destruction cost.

## Set.contains

```text
Set.contains(self: Set, value: Any) -> Bool
```

Test scalar membership. Time expected O(1), worst O(n) under hash collisions; auxiliary space O(1). Hash costs O(b) for a b-byte String or Bytes key; equal-key comparisons add their byte cost. Temporal and Range hash/compare are O(1).

## Set.copy

```text
Set.copy(self: Set) -> Set
```

Return an independent Set preserving insertion order. Time expected O(n), worst O(n²) under hash collisions; allocated output space O(n). Hash costs O(b) for a b-byte String or Bytes key; equal-key comparisons add their byte cost. Temporal and Range hash/compare are O(1). String copies add their byte cost.

## Set.difference

```text
Set.difference(self: Set, other: Set) -> Set
```

Return this Set’s elements absent from other, in this Set’s insertion order. Inputs are unchanged. Time expected O(n), worst O(nm + k² + n) under hash collisions; allocated output space O(k), where k is the result size. Hash costs O(b) for a b-byte String or Bytes key; equal-key comparisons add their byte cost. Temporal and Range hash/compare are O(1). String copies add their byte cost.

## Set.intersection

```text
Set.intersection(self: Set, other: Set) -> Set
```

Return common elements in this Set’s insertion order. Inputs are unchanged. Time expected O(n), worst O(nm + k² + n) under hash collisions; allocated output space O(k), where k is the result size. Hash costs O(b) for a b-byte String or Bytes key; equal-key comparisons add their byte cost. Temporal and Range hash/compare are O(1). String copies add their byte cost.

## Set.is_empty

```text
Set.is_empty(self: Set) -> Bool
```

Return whether the Set has no elements. Time O(1); auxiliary space O(1).

## Set.len

```text
Set.len(self: Set) -> Int64
```

Return the number of distinct elements. Time O(1); auxiliary space O(1).

## Set.remove

```text
Set.remove(self: Set, value: Any) -> Unit
```

Remove a scalar value if present; removing an absent value does nothing. Time expected O(1), worst O(n) under hash collisions; auxiliary space O(1). Hash costs O(b) for a b-byte String or Bytes key; equal-key comparisons add their byte cost. Temporal and Range hash/compare are O(1).

## Set.symmetric_difference

```text
Set.symmetric_difference(self: Set, other: Set) -> Set
```

Return elements occurring in exactly one input: this Set first, then other. Inputs are unchanged. Time expected O(n + m), worst O((n + m)²) under hash collisions; allocated output space O(k), where k is the result size. Hash costs O(b) for a b-byte String or Bytes key; equal-key comparisons add their byte cost. Temporal and Range hash/compare are O(1). String copies add their byte cost.

## Set.to_list

```text
Set.to_list(self: Set) -> List
```

Return elements in first-insertion order. Time O(n); allocated output space O(n). String copies add their byte cost.

## Set.union

```text
Set.union(self: Set, other: Set) -> Set
```

Return elements from this Set followed by new elements from other. Inputs are unchanged. Time expected O(n + m), worst O((n + m)²) under hash collisions; allocated output space O(n + m). Hash costs O(b) for a b-byte String or Bytes key; equal-key comparisons add their byte cost. Temporal and Range hash/compare are O(1). String copies add their byte cost.
