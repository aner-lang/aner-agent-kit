# Range in Aner 0.1.3

See the requirements of the selected operation.

## Range.contains

```text
Range.contains(self: Range, value: Int64) -> Bool
```

Test bounds and step divisibility with checked fixed-width arithmetic, without scanning. Time O(1); additional space O(1).

## Range.find

```text
Range.find(self: Range, value: Int64) -> Int64
```

Return sequence index or -1 by arithmetic, without scanning or allocating a tree; an index larger than Int64 fails. Time O(1); additional space O(1).

## Range.get

```text
Range.get(self: Range, index: Int64) -> Int64
```

Return an element by checked nonnegative sequence index; no element buffer. Time O(1); additional space O(1).

## Range.is_empty

```text
Range.is_empty(self: Range) -> Bool
```

Test the exact count without traversal. Time O(1); additional space O(1).

## Range.len

```text
Range.len(self: Range) -> Int64
```

Return exact progression count without traversal, or fail when it cannot fit Int64. Time O(1); additional space O(1).

## Range.start

```text
Range.start(self: Range) -> Int64
```

Return the immutable native value component. Time O(1); output and auxiliary space O(1).

## Range.step

```text
Range.step(self: Range) -> Int64
```

Return the immutable native value component. Time O(1); output and auxiliary space O(1).

## Range.stop

```text
Range.stop(self: Range) -> Int64
```

Return the immutable native value component. Time O(1); output and auxiliary space O(1).
