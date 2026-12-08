# OutputRegion in Aner 0.1.3

See the requirements of the selected operation.

## OutputRegion.bytes

```text
OutputRegion.bytes(self: OutputRegion<Int8>) -> Int64
OutputRegion.bytes(self: OutputRegion<UInt8>) -> Int64
OutputRegion.bytes(self: OutputRegion<Int16>) -> Int64
OutputRegion.bytes(self: OutputRegion<UInt16>) -> Int64
OutputRegion.bytes(self: OutputRegion<Int32>) -> Int64
OutputRegion.bytes(self: OutputRegion<UInt32>) -> Int64
OutputRegion.bytes(self: OutputRegion<Int64>) -> Int64
OutputRegion.bytes(self: OutputRegion<UInt64>) -> Int64
OutputRegion.bytes(self: OutputRegion<Float32>) -> Int64
OutputRegion.bytes(self: OutputRegion<Float64>) -> Int64
OutputRegion.bytes(self: OutputRegion<Decimal>) -> Int64
```

Return exact packed numerical payload bytes (24 per Decimal cell), excluding coverage, control and allocator overhead. Time O(1); auxiliary space O(1).

## OutputRegion.fill

```text
OutputRegion.fill(self: OutputRegion<Int8>, value: Int8) -> Unit
OutputRegion.fill(self: OutputRegion<UInt8>, value: UInt8) -> Unit
OutputRegion.fill(self: OutputRegion<Int16>, value: Int16) -> Unit
OutputRegion.fill(self: OutputRegion<UInt16>, value: UInt16) -> Unit
OutputRegion.fill(self: OutputRegion<Int32>, value: Int32) -> Unit
OutputRegion.fill(self: OutputRegion<UInt32>, value: UInt32) -> Unit
OutputRegion.fill(self: OutputRegion<Int64>, value: Int64) -> Unit
OutputRegion.fill(self: OutputRegion<UInt64>, value: UInt64) -> Unit
OutputRegion.fill(self: OutputRegion<Float32>, value: Float32) -> Unit
OutputRegion.fill(self: OutputRegion<Float64>, value: Float64) -> Unit
OutputRegion.fill(self: OutputRegion<Decimal>, value: Decimal) -> Unit
```

Initialize or replace every cell in this task region, validating the value before mutation. Time O(c); auxiliary space O(1), for c region cells.

## OutputRegion.get

```text
OutputRegion.get(self: OutputRegion<Int8>, index: Int64) -> Int8
OutputRegion.get(self: OutputRegion<UInt8>, index: Int64) -> UInt8
OutputRegion.get(self: OutputRegion<Int16>, index: Int64) -> Int16
OutputRegion.get(self: OutputRegion<UInt16>, index: Int64) -> UInt16
OutputRegion.get(self: OutputRegion<Int32>, index: Int64) -> Int32
OutputRegion.get(self: OutputRegion<UInt32>, index: Int64) -> UInt32
OutputRegion.get(self: OutputRegion<Int64>, index: Int64) -> Int64
OutputRegion.get(self: OutputRegion<UInt64>, index: Int64) -> UInt64
OutputRegion.get(self: OutputRegion<Float32>, index: Int64) -> Float32
OutputRegion.get(self: OutputRegion<Float64>, index: Int64) -> Float64
OutputRegion.get(self: OutputRegion<Decimal>, index: Int64) -> Decimal
```

Read one initialized cell in this task region with its exact dtype. Unwritten cells, expired capabilities and invalid indices fail. Time O(1); auxiliary space O(1).

## OutputRegion.is_empty

```text
OutputRegion.is_empty(self: OutputRegion<Int8>) -> Bool
OutputRegion.is_empty(self: OutputRegion<UInt8>) -> Bool
OutputRegion.is_empty(self: OutputRegion<Int16>) -> Bool
OutputRegion.is_empty(self: OutputRegion<UInt16>) -> Bool
OutputRegion.is_empty(self: OutputRegion<Int32>) -> Bool
OutputRegion.is_empty(self: OutputRegion<UInt32>) -> Bool
OutputRegion.is_empty(self: OutputRegion<Int64>) -> Bool
OutputRegion.is_empty(self: OutputRegion<UInt64>) -> Bool
OutputRegion.is_empty(self: OutputRegion<Float32>) -> Bool
OutputRegion.is_empty(self: OutputRegion<Float64>) -> Bool
OutputRegion.is_empty(self: OutputRegion<Decimal>) -> Bool
```

Return whether this output has no elements. Time O(1); auxiliary space O(1).

## OutputRegion.len

```text
OutputRegion.len(self: OutputRegion<Int8>) -> Int64
OutputRegion.len(self: OutputRegion<UInt8>) -> Int64
OutputRegion.len(self: OutputRegion<Int16>) -> Int64
OutputRegion.len(self: OutputRegion<UInt16>) -> Int64
OutputRegion.len(self: OutputRegion<Int32>) -> Int64
OutputRegion.len(self: OutputRegion<UInt32>) -> Int64
OutputRegion.len(self: OutputRegion<Int64>) -> Int64
OutputRegion.len(self: OutputRegion<UInt64>) -> Int64
OutputRegion.len(self: OutputRegion<Float32>) -> Int64
OutputRegion.len(self: OutputRegion<Float64>) -> Int64
OutputRegion.len(self: OutputRegion<Decimal>) -> Int64
```

Return the flat element count. Time O(1); auxiliary space O(1).

## OutputRegion.rank

```text
OutputRegion.rank(self: OutputRegion<Int8>) -> Int64
OutputRegion.rank(self: OutputRegion<UInt8>) -> Int64
OutputRegion.rank(self: OutputRegion<Int16>) -> Int64
OutputRegion.rank(self: OutputRegion<UInt16>) -> Int64
OutputRegion.rank(self: OutputRegion<Int32>) -> Int64
OutputRegion.rank(self: OutputRegion<UInt32>) -> Int64
OutputRegion.rank(self: OutputRegion<Int64>) -> Int64
OutputRegion.rank(self: OutputRegion<UInt64>) -> Int64
OutputRegion.rank(self: OutputRegion<Float32>) -> Int64
OutputRegion.rank(self: OutputRegion<Float64>) -> Int64
OutputRegion.rank(self: OutputRegion<Decimal>) -> Int64
```

Return the number of row-major axes; completed results include the leading iteration axis. Time O(1); auxiliary space O(1).

## OutputRegion.set

```text
OutputRegion.set(self: OutputRegion<Int8>, index: Int64, value: Int8) -> Unit
OutputRegion.set(self: OutputRegion<UInt8>, index: Int64, value: UInt8) -> Unit
OutputRegion.set(self: OutputRegion<Int16>, index: Int64, value: Int16) -> Unit
OutputRegion.set(self: OutputRegion<UInt16>, index: Int64, value: UInt16) -> Unit
OutputRegion.set(self: OutputRegion<Int32>, index: Int64, value: Int32) -> Unit
OutputRegion.set(self: OutputRegion<UInt32>, index: Int64, value: UInt32) -> Unit
OutputRegion.set(self: OutputRegion<Int64>, index: Int64, value: Int64) -> Unit
OutputRegion.set(self: OutputRegion<UInt64>, index: Int64, value: UInt64) -> Unit
OutputRegion.set(self: OutputRegion<Float32>, index: Int64, value: Float32) -> Unit
OutputRegion.set(self: OutputRegion<Float64>, index: Int64, value: Float64) -> Unit
OutputRegion.set(self: OutputRegion<Decimal>, index: Int64, value: Decimal) -> Unit
```

Initialize or replace one cell in this task’s exclusive region, including a native shared output range on a cluster. No neighboring region is accessible through this capability; there is no per-cell shared mutex or output-row copy. Invalid indices, expired capabilities and invalid values fail before mutation. Time O(1); auxiliary space O(1).

## OutputRegion.shape

```text
OutputRegion.shape(self: OutputRegion<Int8>) -> List
OutputRegion.shape(self: OutputRegion<UInt8>) -> List
OutputRegion.shape(self: OutputRegion<Int16>) -> List
OutputRegion.shape(self: OutputRegion<UInt16>) -> List
OutputRegion.shape(self: OutputRegion<Int32>) -> List
OutputRegion.shape(self: OutputRegion<UInt32>) -> List
OutputRegion.shape(self: OutputRegion<Int64>) -> List
OutputRegion.shape(self: OutputRegion<UInt64>) -> List
OutputRegion.shape(self: OutputRegion<Float32>) -> List
OutputRegion.shape(self: OutputRegion<Float64>) -> List
OutputRegion.shape(self: OutputRegion<Decimal>) -> List
```

Return detached Int64 axis lengths. Mutating this List cannot change output bounds. Time O(r); output space O(r), for r axes.

## OutputRegion.strides

```text
OutputRegion.strides(self: OutputRegion<Int8>) -> List
OutputRegion.strides(self: OutputRegion<UInt8>) -> List
OutputRegion.strides(self: OutputRegion<Int16>) -> List
OutputRegion.strides(self: OutputRegion<UInt16>) -> List
OutputRegion.strides(self: OutputRegion<Int32>) -> List
OutputRegion.strides(self: OutputRegion<UInt32>) -> List
OutputRegion.strides(self: OutputRegion<Int64>) -> List
OutputRegion.strides(self: OutputRegion<UInt64>) -> List
OutputRegion.strides(self: OutputRegion<Float32>) -> List
OutputRegion.strides(self: OutputRegion<Float64>) -> List
OutputRegion.strides(self: OutputRegion<Decimal>) -> List
```

Return detached row-major element strides; empty arrays have canonical zero strides. Time O(r); output space O(r), for r axes.
