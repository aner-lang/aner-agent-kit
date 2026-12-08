# FrozenArray in Aner 0.1.3

See the requirements of the selected operation.

## FrozenArray.bytes

```text
FrozenArray.bytes(self: FrozenArray<Int8>) -> Int64
FrozenArray.bytes(self: FrozenArray<UInt8>) -> Int64
FrozenArray.bytes(self: FrozenArray<Int16>) -> Int64
FrozenArray.bytes(self: FrozenArray<UInt16>) -> Int64
FrozenArray.bytes(self: FrozenArray<Int32>) -> Int64
FrozenArray.bytes(self: FrozenArray<UInt32>) -> Int64
FrozenArray.bytes(self: FrozenArray<Int64>) -> Int64
FrozenArray.bytes(self: FrozenArray<UInt64>) -> Int64
FrozenArray.bytes(self: FrozenArray<Float32>) -> Int64
FrozenArray.bytes(self: FrozenArray<Float64>) -> Int64
FrozenArray.bytes(self: FrozenArray<Decimal>) -> Int64
```

Return live logical storage bytes; Decimal includes its immutable handle and bounded coefficient storage. Exclude descriptors, shape metadata, allocator overhead, and source spare capacity. Time O(1); auxiliary space O(1).

## FrozenArray.get

```text
FrozenArray.get(self: FrozenArray<Int8>, index: Int64) -> Int8
FrozenArray.get(self: FrozenArray<UInt8>, index: Int64) -> UInt8
FrozenArray.get(self: FrozenArray<Int16>, index: Int64) -> Int16
FrozenArray.get(self: FrozenArray<UInt16>, index: Int64) -> UInt16
FrozenArray.get(self: FrozenArray<Int32>, index: Int64) -> Int32
FrozenArray.get(self: FrozenArray<UInt32>, index: Int64) -> UInt32
FrozenArray.get(self: FrozenArray<Int64>, index: Int64) -> Int64
FrozenArray.get(self: FrozenArray<UInt64>, index: Int64) -> UInt64
FrozenArray.get(self: FrozenArray<Float32>, index: Int64) -> Float32
FrozenArray.get(self: FrozenArray<Float64>, index: Int64) -> Float64
FrozenArray.get(self: FrozenArray<Decimal>, index: Int64) -> Decimal
```

Read a zero-based flat row-major element with its exact dtype; invalid indices raise R3001. Shaped bracket access instead accepts one coordinate per axis. Time O(1); auxiliary space O(1).

## FrozenArray.is_empty

```text
FrozenArray.is_empty(self: FrozenArray<Int8>) -> Bool
FrozenArray.is_empty(self: FrozenArray<UInt8>) -> Bool
FrozenArray.is_empty(self: FrozenArray<Int16>) -> Bool
FrozenArray.is_empty(self: FrozenArray<UInt16>) -> Bool
FrozenArray.is_empty(self: FrozenArray<Int32>) -> Bool
FrozenArray.is_empty(self: FrozenArray<UInt32>) -> Bool
FrozenArray.is_empty(self: FrozenArray<Int64>) -> Bool
FrozenArray.is_empty(self: FrozenArray<UInt64>) -> Bool
FrozenArray.is_empty(self: FrozenArray<Float32>) -> Bool
FrozenArray.is_empty(self: FrozenArray<Float64>) -> Bool
FrozenArray.is_empty(self: FrozenArray<Decimal>) -> Bool
```

Return whether the snapshot has no elements. Time O(1); auxiliary space O(1).

## FrozenArray.len

```text
FrozenArray.len(self: FrozenArray<Int8>) -> Int64
FrozenArray.len(self: FrozenArray<UInt8>) -> Int64
FrozenArray.len(self: FrozenArray<Int16>) -> Int64
FrozenArray.len(self: FrozenArray<UInt16>) -> Int64
FrozenArray.len(self: FrozenArray<Int32>) -> Int64
FrozenArray.len(self: FrozenArray<UInt32>) -> Int64
FrozenArray.len(self: FrozenArray<Int64>) -> Int64
FrozenArray.len(self: FrozenArray<UInt64>) -> Int64
FrozenArray.len(self: FrozenArray<Float32>) -> Int64
FrozenArray.len(self: FrozenArray<Float64>) -> Int64
FrozenArray.len(self: FrozenArray<Decimal>) -> Int64
```

Return the live numerical element count. Time O(1); auxiliary space O(1).

## FrozenArray.rank

```text
FrozenArray.rank(self: FrozenArray<Int8>) -> Int64
FrozenArray.rank(self: FrozenArray<UInt8>) -> Int64
FrozenArray.rank(self: FrozenArray<Int16>) -> Int64
FrozenArray.rank(self: FrozenArray<UInt16>) -> Int64
FrozenArray.rank(self: FrozenArray<Int32>) -> Int64
FrozenArray.rank(self: FrozenArray<UInt32>) -> Int64
FrozenArray.rank(self: FrozenArray<Int64>) -> Int64
FrozenArray.rank(self: FrozenArray<UInt64>) -> Int64
FrozenArray.rank(self: FrozenArray<Float32>) -> Int64
FrozenArray.rank(self: FrozenArray<Float64>) -> Int64
FrozenArray.rank(self: FrozenArray<Decimal>) -> Int64
```

Return the number of axes retained by the snapshot. Time O(1); auxiliary space O(1).

## FrozenArray.shape

```text
FrozenArray.shape(self: FrozenArray<Int8>) -> List
FrozenArray.shape(self: FrozenArray<UInt8>) -> List
FrozenArray.shape(self: FrozenArray<Int16>) -> List
FrozenArray.shape(self: FrozenArray<UInt16>) -> List
FrozenArray.shape(self: FrozenArray<Int32>) -> List
FrozenArray.shape(self: FrozenArray<UInt32>) -> List
FrozenArray.shape(self: FrozenArray<Int64>) -> List
FrozenArray.shape(self: FrozenArray<UInt64>) -> List
FrozenArray.shape(self: FrozenArray<Float32>) -> List
FrozenArray.shape(self: FrozenArray<Float64>) -> List
FrozenArray.shape(self: FrozenArray<Decimal>) -> List
```

Return a detached List of Int64 axis lengths. Changing the returned List cannot affect the snapshot. Time O(r); allocated output space O(r), for r axes.

## FrozenArray.strides

```text
FrozenArray.strides(self: FrozenArray<Int8>) -> List
FrozenArray.strides(self: FrozenArray<UInt8>) -> List
FrozenArray.strides(self: FrozenArray<Int16>) -> List
FrozenArray.strides(self: FrozenArray<UInt16>) -> List
FrozenArray.strides(self: FrozenArray<Int32>) -> List
FrozenArray.strides(self: FrozenArray<UInt32>) -> List
FrozenArray.strides(self: FrozenArray<Int64>) -> List
FrozenArray.strides(self: FrozenArray<UInt64>) -> List
FrozenArray.strides(self: FrozenArray<Float32>) -> List
FrozenArray.strides(self: FrozenArray<Float64>) -> List
FrozenArray.strides(self: FrozenArray<Decimal>) -> List
```

Return a detached List of row-major element strides; empty snapshots use zero strides on every axis. Time O(r); allocated output space O(r), for r axes.
