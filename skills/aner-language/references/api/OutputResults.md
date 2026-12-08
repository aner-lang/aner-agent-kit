# OutputResults in Aner 0.1.3

See the requirements of the selected operation.

## OutputResults.bytes

```text
OutputResults.bytes(self: OutputResults<Int8>) -> Int64
OutputResults.bytes(self: OutputResults<UInt8>) -> Int64
OutputResults.bytes(self: OutputResults<Int16>) -> Int64
OutputResults.bytes(self: OutputResults<UInt16>) -> Int64
OutputResults.bytes(self: OutputResults<Int32>) -> Int64
OutputResults.bytes(self: OutputResults<UInt32>) -> Int64
OutputResults.bytes(self: OutputResults<Int64>) -> Int64
OutputResults.bytes(self: OutputResults<UInt64>) -> Int64
OutputResults.bytes(self: OutputResults<Float32>) -> Int64
OutputResults.bytes(self: OutputResults<Float64>) -> Int64
OutputResults.bytes(self: OutputResults<Decimal>) -> Int64
```

Return exact packed numerical payload bytes (24 per Decimal cell), excluding coverage, control and allocator overhead. Time O(1); auxiliary space O(1).

## OutputResults.collect

```text
OutputResults.collect(self: OutputResults<Int8>) -> OutputResults<Int8>
OutputResults.collect(self: OutputResults<UInt8>) -> OutputResults<UInt8>
OutputResults.collect(self: OutputResults<Int16>) -> OutputResults<Int16>
OutputResults.collect(self: OutputResults<UInt16>) -> OutputResults<UInt16>
OutputResults.collect(self: OutputResults<Int32>) -> OutputResults<Int32>
OutputResults.collect(self: OutputResults<UInt32>) -> OutputResults<UInt32>
OutputResults.collect(self: OutputResults<Int64>) -> OutputResults<Int64>
OutputResults.collect(self: OutputResults<UInt64>) -> OutputResults<UInt64>
OutputResults.collect(self: OutputResults<Float32>) -> OutputResults<Float32>
OutputResults.collect(self: OutputResults<Float64>) -> OutputResults<Float64>
OutputResults.collect(self: OutputResults<Decimal>) -> OutputResults<Decimal>
```

Gather resident worker shards explicitly into one immutable result in global iteration order; the resident source remains reusable. On an ordinary completed result, return an alias with no numerical copy. Collection inside an isolated repetition task is rejected by the checker. Lost owners and stale cohort handles fail. Time O(b + n + w); output space O(b + n), for numerical bytes b, iterations n and worker shards w.

## OutputResults.cols

```text
OutputResults.cols(self: OutputResults<Int8>) -> Int64
OutputResults.cols(self: OutputResults<UInt8>) -> Int64
OutputResults.cols(self: OutputResults<Int16>) -> Int64
OutputResults.cols(self: OutputResults<UInt16>) -> Int64
OutputResults.cols(self: OutputResults<Int32>) -> Int64
OutputResults.cols(self: OutputResults<UInt32>) -> Int64
OutputResults.cols(self: OutputResults<Int64>) -> Int64
OutputResults.cols(self: OutputResults<UInt64>) -> Int64
OutputResults.cols(self: OutputResults<Float32>) -> Int64
OutputResults.cols(self: OutputResults<Float64>) -> Int64
OutputResults.cols(self: OutputResults<Decimal>) -> Int64
```

Return the flat element count per task region, including zero for an empty region. Time O(1); auxiliary space O(1).

## OutputResults.get

```text
OutputResults.get(self: OutputResults<Int8>, index: Int64) -> Int8
OutputResults.get(self: OutputResults<UInt8>, index: Int64) -> UInt8
OutputResults.get(self: OutputResults<Int16>, index: Int64) -> Int16
OutputResults.get(self: OutputResults<UInt16>, index: Int64) -> UInt16
OutputResults.get(self: OutputResults<Int32>, index: Int64) -> Int32
OutputResults.get(self: OutputResults<UInt32>, index: Int64) -> UInt32
OutputResults.get(self: OutputResults<Int64>, index: Int64) -> Int64
OutputResults.get(self: OutputResults<UInt64>, index: Int64) -> UInt64
OutputResults.get(self: OutputResults<Float32>, index: Int64) -> Float32
OutputResults.get(self: OutputResults<Float64>, index: Int64) -> Float64
OutputResults.get(self: OutputResults<Decimal>, index: Int64) -> Decimal
```

Read one immutable flat output element with its exact dtype, including when reused as a repetition input. Coordinator reads of resident results require collect first; worker reads outside the owning shard fail. Invalid indices fail. Time O(1); auxiliary space O(1).

## OutputResults.is_empty

```text
OutputResults.is_empty(self: OutputResults<Int8>) -> Bool
OutputResults.is_empty(self: OutputResults<UInt8>) -> Bool
OutputResults.is_empty(self: OutputResults<Int16>) -> Bool
OutputResults.is_empty(self: OutputResults<UInt16>) -> Bool
OutputResults.is_empty(self: OutputResults<Int32>) -> Bool
OutputResults.is_empty(self: OutputResults<UInt32>) -> Bool
OutputResults.is_empty(self: OutputResults<Int64>) -> Bool
OutputResults.is_empty(self: OutputResults<UInt64>) -> Bool
OutputResults.is_empty(self: OutputResults<Float32>) -> Bool
OutputResults.is_empty(self: OutputResults<Float64>) -> Bool
OutputResults.is_empty(self: OutputResults<Decimal>) -> Bool
```

Return whether this output has no elements. Time O(1); auxiliary space O(1).

## OutputResults.is_resident

```text
OutputResults.is_resident(self: OutputResults<Int8>) -> Bool
OutputResults.is_resident(self: OutputResults<UInt8>) -> Bool
OutputResults.is_resident(self: OutputResults<Int16>) -> Bool
OutputResults.is_resident(self: OutputResults<UInt16>) -> Bool
OutputResults.is_resident(self: OutputResults<Int32>) -> Bool
OutputResults.is_resident(self: OutputResults<UInt32>) -> Bool
OutputResults.is_resident(self: OutputResults<Int64>) -> Bool
OutputResults.is_resident(self: OutputResults<UInt64>) -> Bool
OutputResults.is_resident(self: OutputResults<Float32>) -> Bool
OutputResults.is_resident(self: OutputResults<Float64>) -> Bool
OutputResults.is_resident(self: OutputResults<Decimal>) -> Bool
```

Return whether this result keeps authoritative numerical shards on cluster workers. Shape, seeds and summary remain readable; coordinator element reads require collect first. Time O(1); auxiliary space O(1).

## OutputResults.len

```text
OutputResults.len(self: OutputResults<Int8>) -> Int64
OutputResults.len(self: OutputResults<UInt8>) -> Int64
OutputResults.len(self: OutputResults<Int16>) -> Int64
OutputResults.len(self: OutputResults<UInt16>) -> Int64
OutputResults.len(self: OutputResults<Int32>) -> Int64
OutputResults.len(self: OutputResults<UInt32>) -> Int64
OutputResults.len(self: OutputResults<Int64>) -> Int64
OutputResults.len(self: OutputResults<UInt64>) -> Int64
OutputResults.len(self: OutputResults<Float32>) -> Int64
OutputResults.len(self: OutputResults<Float64>) -> Int64
OutputResults.len(self: OutputResults<Decimal>) -> Int64
```

Return the flat element count. Time O(1); auxiliary space O(1).

## OutputResults.rank

```text
OutputResults.rank(self: OutputResults<Int8>) -> Int64
OutputResults.rank(self: OutputResults<UInt8>) -> Int64
OutputResults.rank(self: OutputResults<Int16>) -> Int64
OutputResults.rank(self: OutputResults<UInt16>) -> Int64
OutputResults.rank(self: OutputResults<Int32>) -> Int64
OutputResults.rank(self: OutputResults<UInt32>) -> Int64
OutputResults.rank(self: OutputResults<Int64>) -> Int64
OutputResults.rank(self: OutputResults<UInt64>) -> Int64
OutputResults.rank(self: OutputResults<Float32>) -> Int64
OutputResults.rank(self: OutputResults<Float64>) -> Int64
OutputResults.rank(self: OutputResults<Decimal>) -> Int64
```

Return the number of row-major axes; completed results include the leading iteration axis. Time O(1); auxiliary space O(1).

## OutputResults.rows

```text
OutputResults.rows(self: OutputResults<Int8>) -> Int64
OutputResults.rows(self: OutputResults<UInt8>) -> Int64
OutputResults.rows(self: OutputResults<Int16>) -> Int64
OutputResults.rows(self: OutputResults<UInt16>) -> Int64
OutputResults.rows(self: OutputResults<Int32>) -> Int64
OutputResults.rows(self: OutputResults<UInt32>) -> Int64
OutputResults.rows(self: OutputResults<Int64>) -> Int64
OutputResults.rows(self: OutputResults<UInt64>) -> Int64
OutputResults.rows(self: OutputResults<Float32>) -> Int64
OutputResults.rows(self: OutputResults<Float64>) -> Int64
OutputResults.rows(self: OutputResults<Decimal>) -> Int64
```

Return the number of completed repetitions in iteration order. Time O(1); auxiliary space O(1).

## OutputResults.seconds

```text
OutputResults.seconds(self: OutputResults<Int8>) -> Float64
OutputResults.seconds(self: OutputResults<UInt8>) -> Float64
OutputResults.seconds(self: OutputResults<Int16>) -> Float64
OutputResults.seconds(self: OutputResults<UInt16>) -> Float64
OutputResults.seconds(self: OutputResults<Int32>) -> Float64
OutputResults.seconds(self: OutputResults<UInt32>) -> Float64
OutputResults.seconds(self: OutputResults<Int64>) -> Float64
OutputResults.seconds(self: OutputResults<UInt64>) -> Float64
OutputResults.seconds(self: OutputResults<Float32>) -> Float64
OutputResults.seconds(self: OutputResults<Float64>) -> Float64
OutputResults.seconds(self: OutputResults<Decimal>) -> Float64
```

Return native executor task scheduling and evaluation seconds, excluding admission and publication. Time O(1); auxiliary space O(1).

## OutputResults.seed

```text
OutputResults.seed(self: OutputResults<Int8>) -> Int64
OutputResults.seed(self: OutputResults<UInt8>) -> Int64
OutputResults.seed(self: OutputResults<Int16>) -> Int64
OutputResults.seed(self: OutputResults<UInt16>) -> Int64
OutputResults.seed(self: OutputResults<Int32>) -> Int64
OutputResults.seed(self: OutputResults<UInt32>) -> Int64
OutputResults.seed(self: OutputResults<Int64>) -> Int64
OutputResults.seed(self: OutputResults<UInt64>) -> Int64
OutputResults.seed(self: OutputResults<Float32>) -> Int64
OutputResults.seed(self: OutputResults<Float64>) -> Int64
OutputResults.seed(self: OutputResults<Decimal>) -> Int64
```

Return the retained master seed without rerunning tasks. Time O(1); auxiliary space O(1).

```text
OutputResults.seed(self: OutputResults<Int8>, iteration: Int64) -> Int64
OutputResults.seed(self: OutputResults<UInt8>, iteration: Int64) -> Int64
OutputResults.seed(self: OutputResults<Int16>, iteration: Int64) -> Int64
OutputResults.seed(self: OutputResults<UInt16>, iteration: Int64) -> Int64
OutputResults.seed(self: OutputResults<Int32>, iteration: Int64) -> Int64
OutputResults.seed(self: OutputResults<UInt32>, iteration: Int64) -> Int64
OutputResults.seed(self: OutputResults<Int64>, iteration: Int64) -> Int64
OutputResults.seed(self: OutputResults<UInt64>, iteration: Int64) -> Int64
OutputResults.seed(self: OutputResults<Float32>, iteration: Int64) -> Int64
OutputResults.seed(self: OutputResults<Float64>, iteration: Int64) -> Int64
OutputResults.seed(self: OutputResults<Decimal>, iteration: Int64) -> Int64
```

Return the deterministic positive task seed for one checked iteration. Time O(1); auxiliary space O(1).

## OutputResults.shape

```text
OutputResults.shape(self: OutputResults<Int8>) -> List
OutputResults.shape(self: OutputResults<UInt8>) -> List
OutputResults.shape(self: OutputResults<Int16>) -> List
OutputResults.shape(self: OutputResults<UInt16>) -> List
OutputResults.shape(self: OutputResults<Int32>) -> List
OutputResults.shape(self: OutputResults<UInt32>) -> List
OutputResults.shape(self: OutputResults<Int64>) -> List
OutputResults.shape(self: OutputResults<UInt64>) -> List
OutputResults.shape(self: OutputResults<Float32>) -> List
OutputResults.shape(self: OutputResults<Float64>) -> List
OutputResults.shape(self: OutputResults<Decimal>) -> List
```

Return detached Int64 axis lengths. Mutating this List cannot change output bounds. Time O(r); output space O(r), for r axes.

## OutputResults.strides

```text
OutputResults.strides(self: OutputResults<Int8>) -> List
OutputResults.strides(self: OutputResults<UInt8>) -> List
OutputResults.strides(self: OutputResults<Int16>) -> List
OutputResults.strides(self: OutputResults<UInt16>) -> List
OutputResults.strides(self: OutputResults<Int32>) -> List
OutputResults.strides(self: OutputResults<UInt32>) -> List
OutputResults.strides(self: OutputResults<Int64>) -> List
OutputResults.strides(self: OutputResults<UInt64>) -> List
OutputResults.strides(self: OutputResults<Float32>) -> List
OutputResults.strides(self: OutputResults<Float64>) -> List
OutputResults.strides(self: OutputResults<Decimal>) -> List
```

Return detached row-major element strides; empty arrays have canonical zero strides. Time O(r); output space O(r), for r axes.

## OutputResults.summary

```text
OutputResults.summary(self: OutputResults<Int8>) -> String
OutputResults.summary(self: OutputResults<UInt8>) -> String
OutputResults.summary(self: OutputResults<Int16>) -> String
OutputResults.summary(self: OutputResults<UInt16>) -> String
OutputResults.summary(self: OutputResults<Int32>) -> String
OutputResults.summary(self: OutputResults<UInt32>) -> String
OutputResults.summary(self: OutputResults<Int64>) -> String
OutputResults.summary(self: OutputResults<UInt64>) -> String
OutputResults.summary(self: OutputResults<Float32>) -> String
OutputResults.summary(self: OutputResults<Float64>) -> String
OutputResults.summary(self: OutputResults<Decimal>) -> String
```

Return the original producer JSON with shape, dtype, execution and logical memory accounting, preserved when reused locally or imported by cluster workers. Result storage, coverage and control are budgeted; consuming runs report shared input retained bytes separately. Reused input backings and borrowed mapped spans refer to existing storage, with new input allocations and staging copies counted separately. Native cluster output reports shared host allocations, process mappings, direct committed bytes, private batch controls and actual payload transport/copies separately. Persistent cluster calls also report worker starts/reuse, cache hits/misses, stores/eviction and bounded native/metadata cache retention. Cached ownership can overlap current-call input views; it is not another physical allocation. Resident results report pinned worker output stores, retained native allocation, input shard bindings, explicit collection bytes and releases separately. Their authoritative storage is bounded independently of the immutable input cache; live handles pin the cohort against idle expiry. Every writer is revoked before reusable workers park. task_output_copy_bytes is zero. Time O(b); output space O(b), for bounded summary bytes b.

## OutputResults.value

```text
OutputResults.value(self: OutputResults<Int8>, iteration: Int64, column: Int64) -> Int8
OutputResults.value(self: OutputResults<UInt8>, iteration: Int64, column: Int64) -> UInt8
OutputResults.value(self: OutputResults<Int16>, iteration: Int64, column: Int64) -> Int16
OutputResults.value(self: OutputResults<UInt16>, iteration: Int64, column: Int64) -> UInt16
OutputResults.value(self: OutputResults<Int32>, iteration: Int64, column: Int64) -> Int32
OutputResults.value(self: OutputResults<UInt32>, iteration: Int64, column: Int64) -> UInt32
OutputResults.value(self: OutputResults<Int64>, iteration: Int64, column: Int64) -> Int64
OutputResults.value(self: OutputResults<UInt64>, iteration: Int64, column: Int64) -> UInt64
OutputResults.value(self: OutputResults<Float32>, iteration: Int64, column: Int64) -> Float32
OutputResults.value(self: OutputResults<Float64>, iteration: Int64, column: Int64) -> Float64
OutputResults.value(self: OutputResults<Decimal>, iteration: Int64, column: Int64) -> Decimal
```

Read one immutable element using its global iteration and flat within-region index. Preserve the exact numerical dtype. Coordinator resident reads require collect first; an affinity-bound worker may read only its own shard. Time O(1); auxiliary space O(1).

## OutputResults.workers

```text
OutputResults.workers(self: OutputResults<Int8>) -> Int64
OutputResults.workers(self: OutputResults<UInt8>) -> Int64
OutputResults.workers(self: OutputResults<Int16>) -> Int64
OutputResults.workers(self: OutputResults<UInt16>) -> Int64
OutputResults.workers(self: OutputResults<Int32>) -> Int64
OutputResults.workers(self: OutputResults<UInt32>) -> Int64
OutputResults.workers(self: OutputResults<Int64>) -> Int64
OutputResults.workers(self: OutputResults<UInt64>) -> Int64
OutputResults.workers(self: OutputResults<Float32>) -> Int64
OutputResults.workers(self: OutputResults<Float64>) -> Int64
OutputResults.workers(self: OutputResults<Decimal>) -> Int64
```

Return the admitted local worker count; this does not assign or reserve logical CPUs. Time O(1); auxiliary space O(1).
