# List in Aner 0.1.3

See the requirements of the selected operation.

## List.append

```text
List.append(self: List, value: Any) -> Unit
```

Append one element. Time amortized O(1), worst O(n) when the backing array grows; growth space worst O(n), otherwise O(1). Copying an owned String or native value adds its copy time and space; nested collections and objects share references.

## List.clear

```text
List.clear(self: List) -> Unit
```

Remove all elements. Time O(n); auxiliary space O(1). Releasing owned payloads adds their destruction cost.

## List.contains

```text
List.contains(self: List, value: Any) -> Bool
```

Test membership with a linear scan. Time O(n); auxiliary space O(1). Values use strict runtime types; nested collection/object equality uses identity. String equality costs O(b) per comparison; unsupported native equality raises R2901.

## List.copy

```text
List.copy(self: List) -> List
```

Return a shallow independent List; nested references remain shared. Time O(n); allocated output space O(n). Copying an owned String or native value adds its copy time and space; nested collections and objects share references.

## List.extend

```text
List.extend(self: List, other: List) -> Unit
```

Append the other List in order; extending a List with itself appends its original elements once. Time amortized O(k), worst O(n + k) with growth; auxiliary space O(k) for an atomic source snapshot, worst O(n + k) with growth. Copying an owned String or native value adds its copy time and space; nested collections and objects share references.

## List.get

```text
List.get(self: List, index: Int64) -> Any
```

Return the indexed value. An out-of-bounds index raises R2901. Time O(1); auxiliary space O(1). Copying an owned String or native value adds its copy time and space; nested collections and objects share references.

## List.get_or

```text
List.get_or(self: List, index: Int64, default: Any) -> Any
```

Return the indexed value, or default when out of bounds; an existing null is returned as null. Time O(1); auxiliary space O(1). Copying an owned String or native value adds its copy time and space; nested collections and objects share references.

## List.insert

```text
List.insert(self: List, index: Int64, value: Any) -> Unit
```

Insert before index; index == len() appends. Index must be between 0 and len() inclusive. Time O(n − index + 1), worst O(n) with growth; auxiliary space O(1), growth space worst O(n). Copying an owned String or native value adds its copy time and space; nested collections and objects share references.

## List.is_empty

```text
List.is_empty(self: List) -> Bool
```

Return whether the List has no elements. Time O(1); auxiliary space O(1).

## List.len

```text
List.len(self: List) -> Int64
```

Return the number of elements. Time O(1); auxiliary space O(1).

## List.pop

```text
List.pop(self: List) -> Any
```

Remove and return the last element. An empty List raises R2901. Time O(1); auxiliary space O(1). Copying an owned String or native value adds its copy time and space; nested collections and objects share references.

## List.remove_at

```text
List.remove_at(self: List, index: Int64) -> Any
```

Remove and return the indexed value, shifting later elements left. An out-of-bounds index raises R2901. Time O(n − index); auxiliary space O(1). Copying an owned String or native value adds its copy time and space; nested collections and objects share references.

## List.set

```text
List.set(self: List, index: Int64, value: Any) -> Unit
```

Replace an existing element. An out-of-bounds index raises R2901. Time O(1); auxiliary space O(1). Copying an owned String or native value adds its copy time and space; nested collections and objects share references.

## List.sort

```text
List.sort(self: List) -> Unit
```

Stably sort this List in ascending order, preserving the types and insertion order of equal values. Int64 and Float64 may mix with all fixed-width integer types and use exact numeric ordering without conversion; homogeneous Strings use case-sensitive lexicographic ordering; homogeneous Bools use false before true. Homogeneous Date/Time/DateTime/Duration sort by exact native chronology (DateTime compares instants), and homogeneous Bytes sort by unsigned byte order. Empty Lists succeed. Null, NaN, objects, Range, Optional/Result, other native handles, nested collections, and incompatible mixed types raise R2901 before changing the List. Float64 infinities are allowed. Time O(n) validation plus O(n log n) comparisons; auxiliary space O(n). String and Bytes comparisons add the bytes inspected; sorting moves stored values without deep-copying String payloads or Bytes buffers.
