# tensor in Aner 0.1.3

Placement, admitted precision and transfer behavior depend on the operation and build.

`import aner.tensor`

## tensor.add

```text
tensor.add(self: SemanticTensor, other: SemanticTensor) -> SemanticTensor
```

Apply exact scientific axis/domain checks and compatible unit arithmetic; adding absolute temperature points is invalid. Time O(n p + n + b + h); output numeric space O(n p), plus retained descriptors.

## tensor.argmax

```text
tensor.argmax(value: Tensor) -> Tensor
```

Return the index of the largest value in each row as an N × 1 tensor; ties choose the first index.

## tensor.astype

```text
tensor.astype(self: SemanticTensor, dtype: String) -> SemanticTensor
```

Explicitly change detached scientific storage precision while retaining context; actual Tensor precision/backend rules apply. Time O(n p) and output space O(n p) for conversion, or O(1) time/space for identical precision.

## tensor.batched_matmul

```text
tensor.batched_matmul(a: Tensor, b: Tensor, accumulation: String = "default") -> Tensor
```

Multiply matrices on the final two axes, broadcasting leading batch axes from the right. CPU Float32 uses native accumulation when its range permits it. Choose Float64 for wider CPU accumulation or Float32 to require native accumulation on Float32 inputs. Explicit GPU accumulation must match the input dtype. Preserves output dtype and gradients.

## tensor.broadcast_to

```text
tensor.broadcast_to(value: Tensor, shape: List) -> Tensor
```

Broadcast right-aligned size-one axes to a declared shape. Backward sums repeated contributions. CPU only.

## tensor.cols

```text
tensor.cols(value: Tensor) -> Int64
```

Return the tensor column count.

```text
tensor.cols(self: SemanticTensor) -> Int64
```

Inspect the stated native value without granting a new scientific or fitting contract. Bounds and stored type are checked. Time O(1), plus scalar device synchronization when applicable; output and auxiliary space O(1).

## tensor.concatenate

```text
tensor.concatenate(a: Tensor, b: Tensor, axis: Int64) -> Tensor
```

Concatenate two equal-rank tensors along an axis. Other dimensions must match. CPU only; gradients reach both inputs.

## tensor.convert

```text
tensor.convert(self: SemanticTensor, unit: String) -> SemanticTensor
```

Convert a supported compatible physical unit, including explicit affine-temperature rules, while preserving observation identity. Time O(n p + h); output space O(n p + h) when values change.

## tensor.coordinates

```text
tensor.coordinates(self: SemanticTensor) -> List
```

Return original ordered sample coordinate labels in a managed List. Time O(n + b); output space O(n + b), subject to managed List limits.

## tensor.device

```text
tensor.device(self: SemanticTensor) -> String
```

Inspect the stated native value without granting a new scientific or fitting contract. Bounds and stored type are checked. Time O(1), plus scalar device synchronization when applicable; output and auxiliary space O(1).

## tensor.dim

```text
tensor.dim(value: Tensor, axis: Int64) -> Int64
```

Return a logical dimension by zero-based axis; invalid axes fail.

## tensor.dtype

```text
tensor.dtype(self: SemanticTensor) -> String
```

Inspect the stated native value without granting a new scientific or fitting contract. Bounds and stored type are checked. Time O(1), plus scalar device synchronization when applicable; output and auxiliary space O(1).

## tensor.explain

```text
tensor.explain(self: SemanticTensor) -> String
```

Describe retained native contracts, actual supported storage/backend, roles or source accounting without running a model or reconstructing lost context. Time O(n + p + h) worst case for descriptor traversal; output space O(n + p + h) bounded by native limits.

## tensor.export_values

```text
tensor.export_values(self: SemanticTensor, reason: String) -> ContextExport
```

Explicitly acknowledge scientific context loss and return ContextExport with shared raw Tensor and an inspectable loss report. Time O(h + reason bytes); report space O(h + reason bytes), shared numeric storage O(1).

## tensor.gather_rows

```text
tensor.gather_rows(self: SemanticTensor, indices: List) -> SemanticTensor
```

Gather scientific values with coordinate/source observation identity and retained fit dependencies. CPU storage is required; differentiable graphs are refused until a backward permutation rule exists. Time O(N + k p + h); output space O(k p + k + h).

## tensor.item

```text
tensor.item(value: Tensor) -> Float64
```

Extract a Float64 from a 1 × 1 tensor.

## tensor.permute

```text
tensor.permute(value: Tensor, axes: List) -> Tensor
```

Permute axes; list every zero-based axis exactly once. Materializes a contiguous copy and preserves gradients. CPU only.

## tensor.random

```text
tensor.random(rows: Int64, cols: Int64, seed: Int64, scale: Float64) -> Tensor
```

Create a deterministic rows × cols tensor with uniform values in [-scale, scale).

## tensor.rank

```text
tensor.rank(value: Tensor) -> Int64
```

Return the logical number of dimensions.

## tensor.reindex_like

```text
tensor.reindex_like(self: SemanticTensor, reference: SemanticTensor) -> SemanticTensor
```

Explicitly reconcile the complete unique coordinate set with the reference domain/order; no interpolation, implicit dropping or missing-value fill. CPU storage is required; differentiable graphs are refused until a backward permutation rule exists. Time O(n log n) String comparisons plus O(n p) value packing; output space O(n p + n).

## tensor.reshape

```text
tensor.reshape(value: Tensor, shape: List) -> Tensor
```

Reshape to positive Int64 dimensions without changing element count. Creates an immutable contiguous copy preserving the gradient path. CPU only; rank 1..8.

## tensor.rows

```text
tensor.rows(value: Tensor) -> Int64
```

Return the tensor row count.

```text
tensor.rows(self: SemanticTensor) -> Int64
```

Inspect the stated native value without granting a new scientific or fitting contract. Bounds and stored type are checked. Time O(1), plus scalar device synchronization when applicable; output and auxiliary space O(1).

## tensor.semantic

```text
tensor.semantic(values: Tensor, axis: String, coordinates: List, unit: String) -> SemanticTensor
```

Wrap an n by 1 Tensor with a declared sample axis, unique String coordinates and one supported unit; numerical storage is shared. Time O(n log n) String comparisons plus coordinate bytes; descriptor space O(n + b).

## tensor.slice

```text
tensor.slice(value: Tensor, axis: Int64, start: Int64, length: Int64) -> Tensor
```

Select a nonempty contiguous range along one axis and scatter gradients back. Axis and start are zero-based. CPU only.

## tensor.subtract

```text
tensor.subtract(self: SemanticTensor, other: SemanticTensor) -> SemanticTensor
```

Subtract exactly aligned scientific values; absolute temperature subtraction returns difference units. Time O(n p + n + b + h); output numeric space O(n p), plus retained descriptors.

## tensor.sum

```text
tensor.sum(value: Tensor, axis: Int64) -> Tensor
```

Sum over one zero-based axis, retaining that dimension with extent one. CPU only.

## tensor.summary

```text
tensor.summary(self: SemanticTensor) -> String
```

Describe retained native contracts, actual supported storage/backend, roles or source accounting without running a model or reconstructing lost context. Time O(n + p + h) worst case for descriptor traversal; output space O(n + p + h) bounded by native limits.

## tensor.to

```text
tensor.to(self: SemanticTensor, device: String) -> SemanticTensor
```

Explicitly transfer the shared scientific value to a required supported Tensor device, preserving context; unavailable placement fails. Time O(n p) plus synchronization for transfer, or O(1) for identical device; destination space O(n p) or O(1) respectively.

## tensor.unit

```text
tensor.unit(self: SemanticTensor) -> String
```

Inspect the stated native value without granting a new scientific or fitting contract. Bounds and stored type are checked. Time O(1), plus scalar device synchronization when applicable; output and auxiliary space O(1).

## tensor.value

```text
tensor.value(tensor: Tensor, row: Int64, column: Int64) -> Float64
```

Read a tensor element using zero-based row and column indices.

```text
tensor.value(self: SemanticTensor, row: Int64, column: Int64) -> Float64
```

Inspect the stated native value without granting a new scientific or fitting contract. Bounds and stored type are checked. Time O(1), plus scalar device synchronization when applicable; output and auxiliary space O(1).

## tensor.zeros

```text
tensor.zeros(rows: Int64, cols: Int64) -> Tensor
```

Create a rows × cols tensor filled with zero.
