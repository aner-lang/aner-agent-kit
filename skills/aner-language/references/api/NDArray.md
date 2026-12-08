# NDArray in Aner 0.1.3

See the requirements of the selected operation.

[Research workflow contracts and current limits](../research-methods.md)

Sliced arrays are read-only. Inspect shape and strides on the view; use copy() before mutating it or using operations that require writable contiguous storage.

## NDArray.add

```text
NDArray.add(self: NDArray<Int8>, other: NDArray<Int8>) -> NDArray<Int8>
NDArray.add(self: NDArray<UInt8>, other: NDArray<UInt8>) -> NDArray<UInt8>
NDArray.add(self: NDArray<Int16>, other: NDArray<Int16>) -> NDArray<Int16>
NDArray.add(self: NDArray<UInt16>, other: NDArray<UInt16>) -> NDArray<UInt16>
NDArray.add(self: NDArray<Int32>, other: NDArray<Int32>) -> NDArray<Int32>
NDArray.add(self: NDArray<UInt32>, other: NDArray<UInt32>) -> NDArray<UInt32>
NDArray.add(self: NDArray<Int64>, other: NDArray<Int64>) -> NDArray<Int64>
NDArray.add(self: NDArray<UInt64>, other: NDArray<UInt64>) -> NDArray<UInt64>
```

Return a detached array of elementwise arithmetic with the same dtype using trailing-axis broadcasting. Align from the right: axis lengths must match or one must be 1; missing axes act as 1, and 0 with 1 yields 0. No expanded input buffers are allocated; incompatible shapes raise R3001 before any mutation. Time O(N + r); auxiliary space O(r), plus allocated output space O(N + r), for N broadcast output elements and maximum rank r. Intermediate Integer arithmetic overflow raises R3001. Float64 reductions and explicit to_float() conversion may round integer values beyond 2^53; elementwise arithmetic never silently promotes the dtype.

```text
NDArray.add(self: NDArray<Float32>, other: NDArray<Float32>) -> NDArray<Float32>
```

Return a detached array of elementwise arithmetic with the same dtype using trailing-axis broadcasting. Align from the right: axis lengths must match or one must be 1; missing axes act as 1, and 0 with 1 yields 0. No expanded input buffers are allocated; incompatible shapes raise R3001 before any mutation. Time O(N + r); auxiliary space O(r), plus allocated output space O(N + r), for N broadcast output elements and maximum rank r. Floating inputs and arithmetic results must be finite; invalid results raise R3001. Sum and matmul accumulate in Float64 and round final results to Float32.

```text
NDArray.add(self: NDArray<Float64>, other: NDArray<Float64>) -> NDArray<Float64>
```

Return a detached array of elementwise arithmetic with the same dtype using trailing-axis broadcasting. Align from the right: axis lengths must match or one must be 1; missing axes act as 1, and 0 with 1 yields 0. No expanded input buffers are allocated; incompatible shapes raise R3001 before any mutation. Time O(N + r); auxiliary space O(r), plus allocated output space O(N + r), for N broadcast output elements and maximum rank r. Floating inputs and arithmetic results must be finite; invalid results raise R3001.

```text
NDArray.add(self: NDArray<Decimal>, other: NDArray<Decimal>) -> NDArray<Decimal>
```

Return a detached array of elementwise arithmetic with the same dtype using trailing-axis broadcasting. Align from the right: axis lengths must match or one must be 1; missing axes act as 1, and 0 with 1 yields 0. No expanded input buffers are allocated; incompatible shapes raise R3001 before any mutation. Time O(N + r); auxiliary space O(r), plus allocated output space O(N + r), for N broadcast output elements and maximum rank r. Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
NDArray.add(self: NDArray<Quantity<"1">>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Quantity<m>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Quantity<cm>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Quantity<mm>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Quantity<km>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Quantity<s>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Quantity<h>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Quantity<"m/s">>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Quantity<"km/h">>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Quantity<N>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Quantity<"N/m">>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Point<degC>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Point<K>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Point<degF>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Quantity<delta_degC>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Quantity<delta_K>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Quantity<delta_degF>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Quantity<kg>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Quantity<J>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Quantity<kWh>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Quantity<W>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Quantity<kW>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.add(self: NDArray<Quantity<Pa>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
```

Return fresh elementwise physical arithmetic with existing trailing-axis broadcasting; affine point rules and registered derived dimensions determine the result type. No expanded input copies. Time O(N + r); auxiliary space O(r), allocated output space O(N + r). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.argmax

```text
NDArray.argmax(self: NDArray<Int8>) -> Int64
NDArray.argmax(self: NDArray<UInt8>) -> Int64
NDArray.argmax(self: NDArray<Int16>) -> Int64
NDArray.argmax(self: NDArray<UInt16>) -> Int64
NDArray.argmax(self: NDArray<Int32>) -> Int64
NDArray.argmax(self: NDArray<UInt32>) -> Int64
NDArray.argmax(self: NDArray<Int64>) -> Int64
NDArray.argmax(self: NDArray<UInt64>) -> Int64
```

Return the first flat row-major index of the largest element across all axes; empty arrays raise R3001. Time O(n); auxiliary space O(1). Intermediate Integer arithmetic overflow raises R3001. Float64 reductions and explicit to_float() conversion may round integer values beyond 2^53; elementwise arithmetic never silently promotes the dtype.

```text
NDArray.argmax(self: NDArray<Float32>) -> Int64
```

Return the first flat row-major index of the largest element across all axes; empty arrays raise R3001. Time O(n); auxiliary space O(1). Floating inputs and arithmetic results must be finite; invalid results raise R3001. Sum and matmul accumulate in Float64 and round final results to Float32.

```text
NDArray.argmax(self: NDArray<Float64>) -> Int64
```

Return the first flat row-major index of the largest element across all axes; empty arrays raise R3001. Time O(n); auxiliary space O(1). Floating inputs and arithmetic results must be finite; invalid results raise R3001.

```text
NDArray.argmax(self: NDArray<Decimal>) -> Int64
```

Return the first flat row-major index of the largest element across all axes; empty arrays raise R3001. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
NDArray.argmax(self: NDArray<Quantity<"1">>) -> Int64
NDArray.argmax(self: NDArray<Quantity<m>>) -> Int64
NDArray.argmax(self: NDArray<Quantity<cm>>) -> Int64
NDArray.argmax(self: NDArray<Quantity<mm>>) -> Int64
NDArray.argmax(self: NDArray<Quantity<km>>) -> Int64
NDArray.argmax(self: NDArray<Quantity<s>>) -> Int64
NDArray.argmax(self: NDArray<Quantity<h>>) -> Int64
NDArray.argmax(self: NDArray<Quantity<"m/s">>) -> Int64
NDArray.argmax(self: NDArray<Quantity<"km/h">>) -> Int64
NDArray.argmax(self: NDArray<Quantity<N>>) -> Int64
NDArray.argmax(self: NDArray<Quantity<"N/m">>) -> Int64
NDArray.argmax(self: NDArray<Point<degC>>) -> Int64
NDArray.argmax(self: NDArray<Point<K>>) -> Int64
NDArray.argmax(self: NDArray<Point<degF>>) -> Int64
NDArray.argmax(self: NDArray<Quantity<delta_degC>>) -> Int64
NDArray.argmax(self: NDArray<Quantity<delta_K>>) -> Int64
NDArray.argmax(self: NDArray<Quantity<delta_degF>>) -> Int64
NDArray.argmax(self: NDArray<Quantity<kg>>) -> Int64
NDArray.argmax(self: NDArray<Quantity<J>>) -> Int64
NDArray.argmax(self: NDArray<Quantity<kWh>>) -> Int64
NDArray.argmax(self: NDArray<Quantity<W>>) -> Int64
NDArray.argmax(self: NDArray<Quantity<kW>>) -> Int64
NDArray.argmax(self: NDArray<Quantity<Pa>>) -> Int64
```

Return the first flat row-major index of the maximum; empty arrays fail. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.argmin

```text
NDArray.argmin(self: NDArray<Int8>) -> Int64
NDArray.argmin(self: NDArray<UInt8>) -> Int64
NDArray.argmin(self: NDArray<Int16>) -> Int64
NDArray.argmin(self: NDArray<UInt16>) -> Int64
NDArray.argmin(self: NDArray<Int32>) -> Int64
NDArray.argmin(self: NDArray<UInt32>) -> Int64
NDArray.argmin(self: NDArray<Int64>) -> Int64
NDArray.argmin(self: NDArray<UInt64>) -> Int64
```

Return the first flat row-major index of the smallest element across all axes; empty arrays raise R3001. Time O(n); auxiliary space O(1). Intermediate Integer arithmetic overflow raises R3001. Float64 reductions and explicit to_float() conversion may round integer values beyond 2^53; elementwise arithmetic never silently promotes the dtype.

```text
NDArray.argmin(self: NDArray<Float32>) -> Int64
```

Return the first flat row-major index of the smallest element across all axes; empty arrays raise R3001. Time O(n); auxiliary space O(1). Floating inputs and arithmetic results must be finite; invalid results raise R3001. Sum and matmul accumulate in Float64 and round final results to Float32.

```text
NDArray.argmin(self: NDArray<Float64>) -> Int64
```

Return the first flat row-major index of the smallest element across all axes; empty arrays raise R3001. Time O(n); auxiliary space O(1). Floating inputs and arithmetic results must be finite; invalid results raise R3001.

```text
NDArray.argmin(self: NDArray<Decimal>) -> Int64
```

Return the first flat row-major index of the smallest element across all axes; empty arrays raise R3001. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
NDArray.argmin(self: NDArray<Quantity<"1">>) -> Int64
NDArray.argmin(self: NDArray<Quantity<m>>) -> Int64
NDArray.argmin(self: NDArray<Quantity<cm>>) -> Int64
NDArray.argmin(self: NDArray<Quantity<mm>>) -> Int64
NDArray.argmin(self: NDArray<Quantity<km>>) -> Int64
NDArray.argmin(self: NDArray<Quantity<s>>) -> Int64
NDArray.argmin(self: NDArray<Quantity<h>>) -> Int64
NDArray.argmin(self: NDArray<Quantity<"m/s">>) -> Int64
NDArray.argmin(self: NDArray<Quantity<"km/h">>) -> Int64
NDArray.argmin(self: NDArray<Quantity<N>>) -> Int64
NDArray.argmin(self: NDArray<Quantity<"N/m">>) -> Int64
NDArray.argmin(self: NDArray<Point<degC>>) -> Int64
NDArray.argmin(self: NDArray<Point<K>>) -> Int64
NDArray.argmin(self: NDArray<Point<degF>>) -> Int64
NDArray.argmin(self: NDArray<Quantity<delta_degC>>) -> Int64
NDArray.argmin(self: NDArray<Quantity<delta_K>>) -> Int64
NDArray.argmin(self: NDArray<Quantity<delta_degF>>) -> Int64
NDArray.argmin(self: NDArray<Quantity<kg>>) -> Int64
NDArray.argmin(self: NDArray<Quantity<J>>) -> Int64
NDArray.argmin(self: NDArray<Quantity<kWh>>) -> Int64
NDArray.argmin(self: NDArray<Quantity<W>>) -> Int64
NDArray.argmin(self: NDArray<Quantity<kW>>) -> Int64
NDArray.argmin(self: NDArray<Quantity<Pa>>) -> Int64
```

Return the first flat row-major index of the minimum; empty arrays fail. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.astype

```text
NDArray.astype(self: NDArray<Int8>, dtype: String) -> NDArray<dtype>
NDArray.astype(self: NDArray<UInt8>, dtype: String) -> NDArray<dtype>
NDArray.astype(self: NDArray<Int16>, dtype: String) -> NDArray<dtype>
NDArray.astype(self: NDArray<UInt16>, dtype: String) -> NDArray<dtype>
NDArray.astype(self: NDArray<Int32>, dtype: String) -> NDArray<dtype>
NDArray.astype(self: NDArray<UInt32>, dtype: String) -> NDArray<dtype>
NDArray.astype(self: NDArray<Int64>, dtype: String) -> NDArray<dtype>
NDArray.astype(self: NDArray<UInt64>, dtype: String) -> NDArray<dtype>
NDArray.astype(self: NDArray<Float32>, dtype: String) -> NDArray<dtype>
NDArray.astype(self: NDArray<Float64>, dtype: String) -> NDArray<dtype>
```

Explicitly copy to literal Float32/Float64, or from concrete integer elements to Decimal exactly, retaining shape. Binary float to Decimal is unsupported. Rounding is permitted; invalid values fail before publication. Time O(n + r); result space O(n + r).

```text
NDArray.astype(self: NDArray<Decimal>, dtype: String) -> NDArray<dtype>
```

Explicitly copy to literal Decimal or Float64 dtype, retaining shape. Decimal copies preserve exact values; Float32 conversion is unsupported. Rounding is permitted; invalid values fail before publication. Time O(n + r); result space O(n + r).

## NDArray.copy

```text
NDArray.copy(self: NDArray<Int8>) -> NDArray<Int8>
NDArray.copy(self: NDArray<UInt8>) -> NDArray<UInt8>
NDArray.copy(self: NDArray<Int16>) -> NDArray<Int16>
NDArray.copy(self: NDArray<UInt16>) -> NDArray<UInt16>
NDArray.copy(self: NDArray<Int32>) -> NDArray<Int32>
NDArray.copy(self: NDArray<UInt32>) -> NDArray<UInt32>
NDArray.copy(self: NDArray<Int64>) -> NDArray<Int64>
NDArray.copy(self: NDArray<UInt64>) -> NDArray<UInt64>
NDArray.copy(self: NDArray<Float32>) -> NDArray<Float32>
NDArray.copy(self: NDArray<Float64>) -> NDArray<Float64>
NDArray.copy(self: NDArray<Decimal>) -> NDArray<Decimal>
NDArray.copy(self: NDArray<Bool>) -> NDArray<Bool>
```

Return an independent same-shape, same-dtype row-major copy. Time O(n + r); allocated output space O(n + r).

```text
NDArray.copy(self: NDArray<String>) -> NDArray<String>
```

Return an independent same-shape, same-dtype row-major copy. Time O(n + r); allocated output space O(n + r). Copying String payloads adds O(B) time and space for B copied bytes; get/set add the selected String bytes.

```text
NDArray.copy(self: NDArray<Quantity<"1">>) -> NDArray<Quantity<"1">>
NDArray.copy(self: NDArray<Quantity<m>>) -> NDArray<Quantity<m>>
NDArray.copy(self: NDArray<Quantity<cm>>) -> NDArray<Quantity<cm>>
NDArray.copy(self: NDArray<Quantity<mm>>) -> NDArray<Quantity<mm>>
NDArray.copy(self: NDArray<Quantity<km>>) -> NDArray<Quantity<km>>
NDArray.copy(self: NDArray<Quantity<s>>) -> NDArray<Quantity<s>>
NDArray.copy(self: NDArray<Quantity<h>>) -> NDArray<Quantity<h>>
NDArray.copy(self: NDArray<Quantity<"m/s">>) -> NDArray<Quantity<"m/s">>
NDArray.copy(self: NDArray<Quantity<"km/h">>) -> NDArray<Quantity<"km/h">>
NDArray.copy(self: NDArray<Quantity<N>>) -> NDArray<Quantity<N>>
NDArray.copy(self: NDArray<Quantity<"N/m">>) -> NDArray<Quantity<"N/m">>
NDArray.copy(self: NDArray<Point<degC>>) -> NDArray<Point<degC>>
NDArray.copy(self: NDArray<Point<K>>) -> NDArray<Point<K>>
NDArray.copy(self: NDArray<Point<degF>>) -> NDArray<Point<degF>>
NDArray.copy(self: NDArray<Quantity<delta_degC>>) -> NDArray<Quantity<delta_degC>>
NDArray.copy(self: NDArray<Quantity<delta_K>>) -> NDArray<Quantity<delta_K>>
NDArray.copy(self: NDArray<Quantity<delta_degF>>) -> NDArray<Quantity<delta_degF>>
NDArray.copy(self: NDArray<Quantity<kg>>) -> NDArray<Quantity<kg>>
NDArray.copy(self: NDArray<Quantity<J>>) -> NDArray<Quantity<J>>
NDArray.copy(self: NDArray<Quantity<kWh>>) -> NDArray<Quantity<kWh>>
NDArray.copy(self: NDArray<Quantity<W>>) -> NDArray<Quantity<W>>
NDArray.copy(self: NDArray<Quantity<kW>>) -> NDArray<Quantity<kW>>
NDArray.copy(self: NDArray<Quantity<Pa>>) -> NDArray<Quantity<Pa>>
```

Return an independent same-shape, same-dtype row-major copy. Time O(n + r); allocated output space O(n + r). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.div

```text
NDArray.div(self: NDArray<Float32>, other: NDArray<Float32>) -> NDArray<Float32>
```

Return a detached array of elementwise arithmetic with the same dtype using trailing-axis broadcasting. Align from the right: axis lengths must match or one must be 1; missing axes act as 1, and 0 with 1 yields 0. No expanded input buffers are allocated; incompatible shapes raise R3001 before any mutation. Zero divisors raise R3001. Time O(N + r); auxiliary space O(r), plus allocated output space O(N + r), for N broadcast output elements and maximum rank r. Floating inputs and arithmetic results must be finite; invalid results raise R3001. Sum and matmul accumulate in Float64 and round final results to Float32.

```text
NDArray.div(self: NDArray<Float64>, other: NDArray<Float64>) -> NDArray<Float64>
```

Return a detached array of elementwise arithmetic with the same dtype using trailing-axis broadcasting. Align from the right: axis lengths must match or one must be 1; missing axes act as 1, and 0 with 1 yields 0. No expanded input buffers are allocated; incompatible shapes raise R3001 before any mutation. Zero divisors raise R3001. Time O(N + r); auxiliary space O(r), plus allocated output space O(N + r), for N broadcast output elements and maximum rank r. Floating inputs and arithmetic results must be finite; invalid results raise R3001.

```text
NDArray.div(self: NDArray<Decimal>, other: NDArray<Decimal>) -> NDArray<Decimal>
```

Return a detached array of elementwise arithmetic with the same dtype using trailing-axis broadcasting. Align from the right: axis lengths must match or one must be 1; missing axes act as 1, and 0 with 1 yields 0. No expanded input buffers are allocated; incompatible shapes raise R3001 before any mutation. Zero divisors raise R3001. Time O(N + r); auxiliary space O(r), plus allocated output space O(N + r), for N broadcast output elements and maximum rank r. Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
NDArray.div(self: NDArray<Quantity<"1">>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.div(self: NDArray<Quantity<m>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.div(self: NDArray<Quantity<cm>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.div(self: NDArray<Quantity<mm>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.div(self: NDArray<Quantity<km>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.div(self: NDArray<Quantity<s>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.div(self: NDArray<Quantity<h>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.div(self: NDArray<Quantity<"m/s">>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.div(self: NDArray<Quantity<"km/h">>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.div(self: NDArray<Quantity<N>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.div(self: NDArray<Quantity<"N/m">>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.div(self: NDArray<Quantity<delta_degC>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.div(self: NDArray<Quantity<delta_K>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.div(self: NDArray<Quantity<delta_degF>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.div(self: NDArray<Quantity<kg>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.div(self: NDArray<Quantity<J>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.div(self: NDArray<Quantity<kWh>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.div(self: NDArray<Quantity<W>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.div(self: NDArray<Quantity<kW>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.div(self: NDArray<Quantity<Pa>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
```

Return fresh elementwise physical arithmetic with existing trailing-axis broadcasting; affine point rules and registered derived dimensions determine the result type. No expanded input copies. Time O(N + r); auxiliary space O(r), allocated output space O(N + r). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.fill

```text
NDArray.fill(self: NDArray<Int8>, value: Int8) -> Unit
NDArray.fill(self: NDArray<UInt8>, value: UInt8) -> Unit
NDArray.fill(self: NDArray<Int16>, value: Int16) -> Unit
NDArray.fill(self: NDArray<UInt16>, value: UInt16) -> Unit
NDArray.fill(self: NDArray<Int32>, value: Int32) -> Unit
NDArray.fill(self: NDArray<UInt32>, value: UInt32) -> Unit
NDArray.fill(self: NDArray<Int64>, value: Int64) -> Unit
NDArray.fill(self: NDArray<UInt64>, value: UInt64) -> Unit
NDArray.fill(self: NDArray<Float32>, value: Float32) -> Unit
NDArray.fill(self: NDArray<Float64>, value: Float64) -> Unit
NDArray.fill(self: NDArray<Decimal>, value: Decimal) -> Unit
NDArray.fill(self: NDArray<Bool>, value: Bool) -> Unit
```

Replace every element, visible through shared reshape aliases; exact fixed-array sorted metadata is updated. Time O(n); auxiliary space O(1).

```text
NDArray.fill(self: NDArray<String>, value: String) -> Unit
```

Replace every element, visible through shared reshape aliases. Prepare a complete String replacement atomically. Time O(n + B); auxiliary space O(n + B), for B copied String bytes. Copying String payloads adds O(B) time and space for B copied bytes; get/set add the selected String bytes.

```text
NDArray.fill(self: NDArray<Quantity<"1">>, value: Quantity<"1">) -> Unit
NDArray.fill(self: NDArray<Quantity<m>>, value: Quantity<m>) -> Unit
NDArray.fill(self: NDArray<Quantity<cm>>, value: Quantity<cm>) -> Unit
NDArray.fill(self: NDArray<Quantity<mm>>, value: Quantity<mm>) -> Unit
NDArray.fill(self: NDArray<Quantity<km>>, value: Quantity<km>) -> Unit
NDArray.fill(self: NDArray<Quantity<s>>, value: Quantity<s>) -> Unit
NDArray.fill(self: NDArray<Quantity<h>>, value: Quantity<h>) -> Unit
NDArray.fill(self: NDArray<Quantity<"m/s">>, value: Quantity<"m/s">) -> Unit
NDArray.fill(self: NDArray<Quantity<"km/h">>, value: Quantity<"km/h">) -> Unit
NDArray.fill(self: NDArray<Quantity<N>>, value: Quantity<N>) -> Unit
NDArray.fill(self: NDArray<Quantity<"N/m">>, value: Quantity<"N/m">) -> Unit
NDArray.fill(self: NDArray<Point<degC>>, value: Point<degC>) -> Unit
NDArray.fill(self: NDArray<Point<K>>, value: Point<K>) -> Unit
NDArray.fill(self: NDArray<Point<degF>>, value: Point<degF>) -> Unit
NDArray.fill(self: NDArray<Quantity<delta_degC>>, value: Quantity<delta_degC>) -> Unit
NDArray.fill(self: NDArray<Quantity<delta_K>>, value: Quantity<delta_K>) -> Unit
NDArray.fill(self: NDArray<Quantity<delta_degF>>, value: Quantity<delta_degF>) -> Unit
NDArray.fill(self: NDArray<Quantity<kg>>, value: Quantity<kg>) -> Unit
NDArray.fill(self: NDArray<Quantity<J>>, value: Quantity<J>) -> Unit
NDArray.fill(self: NDArray<Quantity<kWh>>, value: Quantity<kWh>) -> Unit
NDArray.fill(self: NDArray<Quantity<W>>, value: Quantity<W>) -> Unit
NDArray.fill(self: NDArray<Quantity<kW>>, value: Quantity<kW>) -> Unit
NDArray.fill(self: NDArray<Quantity<Pa>>, value: Quantity<Pa>) -> Unit
```

Replace every element, visible through shared reshape aliases; exact fixed-array sorted metadata is updated. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.flatten

```text
NDArray.flatten(self: NDArray<Int8>) -> Array<Int8>
NDArray.flatten(self: NDArray<UInt8>) -> Array<UInt8>
NDArray.flatten(self: NDArray<Int16>) -> Array<Int16>
NDArray.flatten(self: NDArray<UInt16>) -> Array<UInt16>
NDArray.flatten(self: NDArray<Int32>) -> Array<Int32>
NDArray.flatten(self: NDArray<UInt32>) -> Array<UInt32>
NDArray.flatten(self: NDArray<Int64>) -> Array<Int64>
NDArray.flatten(self: NDArray<UInt64>) -> Array<UInt64>
NDArray.flatten(self: NDArray<Float32>) -> Array<Float32>
NDArray.flatten(self: NDArray<Float64>) -> Array<Float64>
NDArray.flatten(self: NDArray<Decimal>) -> Array<Decimal>
NDArray.flatten(self: NDArray<Bool>) -> Array<Bool>
```

Copy elements in row-major order into an independent fixed Array with the same dtype. Time O(n); allocated output space O(n).

```text
NDArray.flatten(self: NDArray<String>) -> Array<String>
```

Copy elements in row-major order into an independent fixed Array with the same dtype. Time O(n); allocated output space O(n). Copying String payloads adds O(B) time and space for B copied bytes; get/set add the selected String bytes.

```text
NDArray.flatten(self: NDArray<Quantity<"1">>) -> Array<Quantity<"1">>
NDArray.flatten(self: NDArray<Quantity<m>>) -> Array<Quantity<m>>
NDArray.flatten(self: NDArray<Quantity<cm>>) -> Array<Quantity<cm>>
NDArray.flatten(self: NDArray<Quantity<mm>>) -> Array<Quantity<mm>>
NDArray.flatten(self: NDArray<Quantity<km>>) -> Array<Quantity<km>>
NDArray.flatten(self: NDArray<Quantity<s>>) -> Array<Quantity<s>>
NDArray.flatten(self: NDArray<Quantity<h>>) -> Array<Quantity<h>>
NDArray.flatten(self: NDArray<Quantity<"m/s">>) -> Array<Quantity<"m/s">>
NDArray.flatten(self: NDArray<Quantity<"km/h">>) -> Array<Quantity<"km/h">>
NDArray.flatten(self: NDArray<Quantity<N>>) -> Array<Quantity<N>>
NDArray.flatten(self: NDArray<Quantity<"N/m">>) -> Array<Quantity<"N/m">>
NDArray.flatten(self: NDArray<Point<degC>>) -> Array<Point<degC>>
NDArray.flatten(self: NDArray<Point<K>>) -> Array<Point<K>>
NDArray.flatten(self: NDArray<Point<degF>>) -> Array<Point<degF>>
NDArray.flatten(self: NDArray<Quantity<delta_degC>>) -> Array<Quantity<delta_degC>>
NDArray.flatten(self: NDArray<Quantity<delta_K>>) -> Array<Quantity<delta_K>>
NDArray.flatten(self: NDArray<Quantity<delta_degF>>) -> Array<Quantity<delta_degF>>
NDArray.flatten(self: NDArray<Quantity<kg>>) -> Array<Quantity<kg>>
NDArray.flatten(self: NDArray<Quantity<J>>) -> Array<Quantity<J>>
NDArray.flatten(self: NDArray<Quantity<kWh>>) -> Array<Quantity<kWh>>
NDArray.flatten(self: NDArray<Quantity<W>>) -> Array<Quantity<W>>
NDArray.flatten(self: NDArray<Quantity<kW>>) -> Array<Quantity<kW>>
NDArray.flatten(self: NDArray<Quantity<Pa>>) -> Array<Quantity<Pa>>
```

Copy elements in row-major order into an independent fixed Array with the same dtype. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.from_tensor<Float32>

```text
NDArray.from_tensor<Float32>(tensor: Tensor) -> NDArray<Float32>
```

Copy a Tensor with exactly matching Float32 dtype into independent detached NDArray storage. Convert tensor precision explicitly with astype first. Retains the logical rank 1–8 shape. Time O(n); result space O(n).

## NDArray.from_tensor<Float64>

```text
NDArray.from_tensor<Float64>(tensor: Tensor) -> NDArray<Float64>
```

Copy a Tensor with exactly matching Float64 dtype into independent detached NDArray storage. Convert tensor precision explicitly with astype first. Retains the logical rank 1–8 shape. Time O(n); result space O(n).

## NDArray.get

```text
NDArray.get(self: NDArray<Int8>, indices: List) -> Int8
NDArray.get(self: NDArray<UInt8>, indices: List) -> UInt8
NDArray.get(self: NDArray<Int16>, indices: List) -> Int16
NDArray.get(self: NDArray<UInt16>, indices: List) -> UInt16
NDArray.get(self: NDArray<Int32>, indices: List) -> Int32
NDArray.get(self: NDArray<UInt32>, indices: List) -> UInt32
NDArray.get(self: NDArray<Int64>, indices: List) -> Int64
NDArray.get(self: NDArray<UInt64>, indices: List) -> UInt64
NDArray.get(self: NDArray<Float32>, indices: List) -> Float32
NDArray.get(self: NDArray<Float64>, indices: List) -> Float64
NDArray.get(self: NDArray<Decimal>, indices: List) -> Decimal
NDArray.get(self: NDArray<Bool>, indices: List) -> Bool
```

Return the element at a List of exactly r valid zero-based Int64 coordinates. Invalid coordinates raise R3001. Time O(r); auxiliary space O(r) for validated coordinates.

```text
NDArray.get(self: NDArray<String>, indices: List) -> String
```

Return the element at a List of exactly r valid zero-based Int64 coordinates. Invalid coordinates raise R3001. Time O(r); auxiliary space O(r) for validated coordinates. Copying String payloads adds O(B) time and space for B copied bytes; get/set add the selected String bytes.

```text
NDArray.get(self: NDArray<Quantity<"1">>, indices: List) -> Quantity<"1">
NDArray.get(self: NDArray<Quantity<m>>, indices: List) -> Quantity<m>
NDArray.get(self: NDArray<Quantity<cm>>, indices: List) -> Quantity<cm>
NDArray.get(self: NDArray<Quantity<mm>>, indices: List) -> Quantity<mm>
NDArray.get(self: NDArray<Quantity<km>>, indices: List) -> Quantity<km>
NDArray.get(self: NDArray<Quantity<s>>, indices: List) -> Quantity<s>
NDArray.get(self: NDArray<Quantity<h>>, indices: List) -> Quantity<h>
NDArray.get(self: NDArray<Quantity<"m/s">>, indices: List) -> Quantity<"m/s">
NDArray.get(self: NDArray<Quantity<"km/h">>, indices: List) -> Quantity<"km/h">
NDArray.get(self: NDArray<Quantity<N>>, indices: List) -> Quantity<N>
NDArray.get(self: NDArray<Quantity<"N/m">>, indices: List) -> Quantity<"N/m">
NDArray.get(self: NDArray<Point<degC>>, indices: List) -> Point<degC>
NDArray.get(self: NDArray<Point<K>>, indices: List) -> Point<K>
NDArray.get(self: NDArray<Point<degF>>, indices: List) -> Point<degF>
NDArray.get(self: NDArray<Quantity<delta_degC>>, indices: List) -> Quantity<delta_degC>
NDArray.get(self: NDArray<Quantity<delta_K>>, indices: List) -> Quantity<delta_K>
NDArray.get(self: NDArray<Quantity<delta_degF>>, indices: List) -> Quantity<delta_degF>
NDArray.get(self: NDArray<Quantity<kg>>, indices: List) -> Quantity<kg>
NDArray.get(self: NDArray<Quantity<J>>, indices: List) -> Quantity<J>
NDArray.get(self: NDArray<Quantity<kWh>>, indices: List) -> Quantity<kWh>
NDArray.get(self: NDArray<Quantity<W>>, indices: List) -> Quantity<W>
NDArray.get(self: NDArray<Quantity<kW>>, indices: List) -> Quantity<kW>
NDArray.get(self: NDArray<Quantity<Pa>>, indices: List) -> Quantity<Pa>
```

Return the element at a List of exactly r valid zero-based Int64 coordinates. Invalid coordinates raise R3001. Time O(r); auxiliary space O(r) for validated coordinates. Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.is_contiguous

```text
NDArray.is_contiguous(self: NDArray<Int8>) -> Bool
NDArray.is_contiguous(self: NDArray<UInt8>) -> Bool
NDArray.is_contiguous(self: NDArray<Int16>) -> Bool
NDArray.is_contiguous(self: NDArray<UInt16>) -> Bool
NDArray.is_contiguous(self: NDArray<Int32>) -> Bool
NDArray.is_contiguous(self: NDArray<UInt32>) -> Bool
NDArray.is_contiguous(self: NDArray<Int64>) -> Bool
NDArray.is_contiguous(self: NDArray<UInt64>) -> Bool
NDArray.is_contiguous(self: NDArray<Float32>) -> Bool
NDArray.is_contiguous(self: NDArray<Float64>) -> Bool
NDArray.is_contiguous(self: NDArray<Decimal>) -> Bool
NDArray.is_contiguous(self: NDArray<Bool>) -> Bool
NDArray.is_contiguous(self: NDArray<String>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<"1">>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<m>>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<cm>>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<mm>>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<km>>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<s>>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<h>>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<"m/s">>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<"km/h">>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<N>>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<"N/m">>) -> Bool
NDArray.is_contiguous(self: NDArray<Point<degC>>) -> Bool
NDArray.is_contiguous(self: NDArray<Point<K>>) -> Bool
NDArray.is_contiguous(self: NDArray<Point<degF>>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<delta_degC>>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<delta_K>>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<delta_degF>>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<kg>>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<J>>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<kWh>>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<W>>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<kW>>) -> Bool
NDArray.is_contiguous(self: NDArray<Quantity<Pa>>) -> Bool
```

Return whether the actual strides describe a contiguous layout. A slice can be noncontiguous.

## NDArray.is_empty

```text
NDArray.is_empty(self: NDArray<Int8>) -> Bool
NDArray.is_empty(self: NDArray<UInt8>) -> Bool
NDArray.is_empty(self: NDArray<Int16>) -> Bool
NDArray.is_empty(self: NDArray<UInt16>) -> Bool
NDArray.is_empty(self: NDArray<Int32>) -> Bool
NDArray.is_empty(self: NDArray<UInt32>) -> Bool
NDArray.is_empty(self: NDArray<Int64>) -> Bool
NDArray.is_empty(self: NDArray<UInt64>) -> Bool
NDArray.is_empty(self: NDArray<Float32>) -> Bool
NDArray.is_empty(self: NDArray<Float64>) -> Bool
NDArray.is_empty(self: NDArray<Decimal>) -> Bool
NDArray.is_empty(self: NDArray<Bool>) -> Bool
```

Return whether the total element count is zero. Time O(1); auxiliary space O(1).

```text
NDArray.is_empty(self: NDArray<String>) -> Bool
```

Return whether the total element count is zero. Time O(1); auxiliary space O(1). Copying String payloads adds O(B) time and space for B copied bytes; get/set add the selected String bytes.

```text
NDArray.is_empty(self: NDArray<Quantity<"1">>) -> Bool
NDArray.is_empty(self: NDArray<Quantity<m>>) -> Bool
NDArray.is_empty(self: NDArray<Quantity<cm>>) -> Bool
NDArray.is_empty(self: NDArray<Quantity<mm>>) -> Bool
NDArray.is_empty(self: NDArray<Quantity<km>>) -> Bool
NDArray.is_empty(self: NDArray<Quantity<s>>) -> Bool
NDArray.is_empty(self: NDArray<Quantity<h>>) -> Bool
NDArray.is_empty(self: NDArray<Quantity<"m/s">>) -> Bool
NDArray.is_empty(self: NDArray<Quantity<"km/h">>) -> Bool
NDArray.is_empty(self: NDArray<Quantity<N>>) -> Bool
NDArray.is_empty(self: NDArray<Quantity<"N/m">>) -> Bool
NDArray.is_empty(self: NDArray<Point<degC>>) -> Bool
NDArray.is_empty(self: NDArray<Point<K>>) -> Bool
NDArray.is_empty(self: NDArray<Point<degF>>) -> Bool
NDArray.is_empty(self: NDArray<Quantity<delta_degC>>) -> Bool
NDArray.is_empty(self: NDArray<Quantity<delta_K>>) -> Bool
NDArray.is_empty(self: NDArray<Quantity<delta_degF>>) -> Bool
NDArray.is_empty(self: NDArray<Quantity<kg>>) -> Bool
NDArray.is_empty(self: NDArray<Quantity<J>>) -> Bool
NDArray.is_empty(self: NDArray<Quantity<kWh>>) -> Bool
NDArray.is_empty(self: NDArray<Quantity<W>>) -> Bool
NDArray.is_empty(self: NDArray<Quantity<kW>>) -> Bool
NDArray.is_empty(self: NDArray<Quantity<Pa>>) -> Bool
```

Return whether the total element count is zero. Time O(1); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.len

```text
NDArray.len(self: NDArray<Int8>) -> Int64
NDArray.len(self: NDArray<UInt8>) -> Int64
NDArray.len(self: NDArray<Int16>) -> Int64
NDArray.len(self: NDArray<UInt16>) -> Int64
NDArray.len(self: NDArray<Int32>) -> Int64
NDArray.len(self: NDArray<UInt32>) -> Int64
NDArray.len(self: NDArray<Int64>) -> Int64
NDArray.len(self: NDArray<UInt64>) -> Int64
NDArray.len(self: NDArray<Float32>) -> Int64
NDArray.len(self: NDArray<Float64>) -> Int64
NDArray.len(self: NDArray<Decimal>) -> Int64
NDArray.len(self: NDArray<Bool>) -> Int64
```

Return the total element count, equal to the product of shape dimensions. Time O(1); auxiliary space O(1).

```text
NDArray.len(self: NDArray<String>) -> Int64
```

Return the total element count, equal to the product of shape dimensions. Time O(1); auxiliary space O(1). Copying String payloads adds O(B) time and space for B copied bytes; get/set add the selected String bytes.

```text
NDArray.len(self: NDArray<Quantity<"1">>) -> Int64
NDArray.len(self: NDArray<Quantity<m>>) -> Int64
NDArray.len(self: NDArray<Quantity<cm>>) -> Int64
NDArray.len(self: NDArray<Quantity<mm>>) -> Int64
NDArray.len(self: NDArray<Quantity<km>>) -> Int64
NDArray.len(self: NDArray<Quantity<s>>) -> Int64
NDArray.len(self: NDArray<Quantity<h>>) -> Int64
NDArray.len(self: NDArray<Quantity<"m/s">>) -> Int64
NDArray.len(self: NDArray<Quantity<"km/h">>) -> Int64
NDArray.len(self: NDArray<Quantity<N>>) -> Int64
NDArray.len(self: NDArray<Quantity<"N/m">>) -> Int64
NDArray.len(self: NDArray<Point<degC>>) -> Int64
NDArray.len(self: NDArray<Point<K>>) -> Int64
NDArray.len(self: NDArray<Point<degF>>) -> Int64
NDArray.len(self: NDArray<Quantity<delta_degC>>) -> Int64
NDArray.len(self: NDArray<Quantity<delta_K>>) -> Int64
NDArray.len(self: NDArray<Quantity<delta_degF>>) -> Int64
NDArray.len(self: NDArray<Quantity<kg>>) -> Int64
NDArray.len(self: NDArray<Quantity<J>>) -> Int64
NDArray.len(self: NDArray<Quantity<kWh>>) -> Int64
NDArray.len(self: NDArray<Quantity<W>>) -> Int64
NDArray.len(self: NDArray<Quantity<kW>>) -> Int64
NDArray.len(self: NDArray<Quantity<Pa>>) -> Int64
```

Return the total element count, equal to the product of shape dimensions. Time O(1); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.matmul

```text
NDArray.matmul(self: NDArray<Int8>, other: NDArray<Int8>) -> NDArray<Int8>
NDArray.matmul(self: NDArray<UInt8>, other: NDArray<UInt8>) -> NDArray<UInt8>
NDArray.matmul(self: NDArray<Int16>, other: NDArray<Int16>) -> NDArray<Int16>
NDArray.matmul(self: NDArray<UInt16>, other: NDArray<UInt16>) -> NDArray<UInt16>
NDArray.matmul(self: NDArray<Int32>, other: NDArray<Int32>) -> NDArray<Int32>
NDArray.matmul(self: NDArray<UInt32>, other: NDArray<UInt32>) -> NDArray<UInt32>
NDArray.matmul(self: NDArray<Int64>, other: NDArray<Int64>) -> NDArray<Int64>
NDArray.matmul(self: NDArray<UInt64>, other: NDArray<UInt64>) -> NDArray<UInt64>
```

Multiply rank-two matrices [m,k] and [k,p], returning a detached [m,p] matrix; both inputs require the same numeric dtype. Elementwise mul() is separate. At most 50,000,000 multiply-add iterations are allowed. Empty k is valid and produces m×p zeros. Time O(m k p + m p); arithmetic auxiliary space O(1), plus allocated output space O(m p). Intermediate Integer arithmetic overflow raises R3001. Float64 reductions and explicit to_float() conversion may round integer values beyond 2^53; elementwise arithmetic never silently promotes the dtype.

```text
NDArray.matmul(self: NDArray<Float32>, other: NDArray<Float32>) -> NDArray<Float32>
```

Multiply rank-two matrices [m,k] and [k,p], returning a detached [m,p] matrix; both inputs require the same numeric dtype. Elementwise mul() is separate. At most 50,000,000 multiply-add iterations are allowed. Empty k is valid and produces m×p zeros. Time O(m k p + m p); arithmetic auxiliary space O(1), plus allocated output space O(m p). Floating inputs and arithmetic results must be finite; invalid results raise R3001. Sum and matmul accumulate in Float64 and round final results to Float32.

```text
NDArray.matmul(self: NDArray<Float64>, other: NDArray<Float64>) -> NDArray<Float64>
```

Multiply rank-two matrices [m,k] and [k,p], returning a detached [m,p] matrix; both inputs require the same numeric dtype. Elementwise mul() is separate. At most 50,000,000 multiply-add iterations are allowed. Empty k is valid and produces m×p zeros. Time O(m k p + m p); arithmetic auxiliary space O(1), plus allocated output space O(m p). Floating inputs and arithmetic results must be finite; invalid results raise R3001.

```text
NDArray.matmul(self: NDArray<Decimal>, other: NDArray<Decimal>) -> NDArray<Decimal>
```

Multiply rank-two matrices [m,k] and [k,p], returning a detached [m,p] matrix; both inputs require the same numeric dtype. Elementwise mul() is separate. At most 50,000,000 multiply-add iterations are allowed. Empty k is valid and produces m×p zeros. Time O(m k p + m p); arithmetic auxiliary space O(1), plus allocated output space O(m p). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
NDArray.matmul(self: NDArray<Quantity<"1">>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
NDArray.matmul(self: NDArray<Quantity<m>>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
NDArray.matmul(self: NDArray<Quantity<cm>>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
NDArray.matmul(self: NDArray<Quantity<mm>>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
NDArray.matmul(self: NDArray<Quantity<km>>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
NDArray.matmul(self: NDArray<Quantity<s>>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
NDArray.matmul(self: NDArray<Quantity<h>>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
NDArray.matmul(self: NDArray<Quantity<"m/s">>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
NDArray.matmul(self: NDArray<Quantity<"km/h">>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
NDArray.matmul(self: NDArray<Quantity<N>>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
NDArray.matmul(self: NDArray<Quantity<"N/m">>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
NDArray.matmul(self: NDArray<Quantity<delta_degC>>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
NDArray.matmul(self: NDArray<Quantity<delta_K>>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
NDArray.matmul(self: NDArray<Quantity<delta_degF>>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
NDArray.matmul(self: NDArray<Quantity<kg>>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
NDArray.matmul(self: NDArray<Quantity<J>>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
NDArray.matmul(self: NDArray<Quantity<kWh>>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
NDArray.matmul(self: NDArray<Quantity<W>>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
NDArray.matmul(self: NDArray<Quantity<kW>>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
NDArray.matmul(self: NDArray<Quantity<Pa>>, other: NDArray<Quantity<unit>>) -> NDArray<Quantity<product>>
```

Multiply rank-two quantity matrices [m,k]×[k,p]. Product dimensions must have a registered canonical linear unit; at most 50,000,000 multiply-add iterations. Time O(m k p + m p); allocated output space O(m p). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.max

```text
NDArray.max(self: NDArray<Int8>) -> Int8
NDArray.max(self: NDArray<UInt8>) -> UInt8
NDArray.max(self: NDArray<Int16>) -> Int16
NDArray.max(self: NDArray<UInt16>) -> UInt16
NDArray.max(self: NDArray<Int32>) -> Int32
NDArray.max(self: NDArray<UInt32>) -> UInt32
NDArray.max(self: NDArray<Int64>) -> Int64
NDArray.max(self: NDArray<UInt64>) -> UInt64
```

Return the largest element across all axes; empty arrays raise R3001. Time O(n); auxiliary space O(1). Intermediate Integer arithmetic overflow raises R3001. Float64 reductions and explicit to_float() conversion may round integer values beyond 2^53; elementwise arithmetic never silently promotes the dtype.

```text
NDArray.max(self: NDArray<Float32>) -> Float32
```

Return the largest element across all axes; empty arrays raise R3001. Time O(n); auxiliary space O(1). Floating inputs and arithmetic results must be finite; invalid results raise R3001. Sum and matmul accumulate in Float64 and round final results to Float32.

```text
NDArray.max(self: NDArray<Float64>) -> Float64
```

Return the largest element across all axes; empty arrays raise R3001. Time O(n); auxiliary space O(1). Floating inputs and arithmetic results must be finite; invalid results raise R3001.

```text
NDArray.max(self: NDArray<Decimal>) -> Decimal
```

Return the largest element across all axes; empty arrays raise R3001. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
NDArray.max(self: NDArray<Quantity<"1">>) -> Quantity<"1">
NDArray.max(self: NDArray<Quantity<m>>) -> Quantity<m>
NDArray.max(self: NDArray<Quantity<cm>>) -> Quantity<cm>
NDArray.max(self: NDArray<Quantity<mm>>) -> Quantity<mm>
NDArray.max(self: NDArray<Quantity<km>>) -> Quantity<km>
NDArray.max(self: NDArray<Quantity<s>>) -> Quantity<s>
NDArray.max(self: NDArray<Quantity<h>>) -> Quantity<h>
NDArray.max(self: NDArray<Quantity<"m/s">>) -> Quantity<"m/s">
NDArray.max(self: NDArray<Quantity<"km/h">>) -> Quantity<"km/h">
NDArray.max(self: NDArray<Quantity<N>>) -> Quantity<N>
NDArray.max(self: NDArray<Quantity<"N/m">>) -> Quantity<"N/m">
NDArray.max(self: NDArray<Point<degC>>) -> Point<degC>
NDArray.max(self: NDArray<Point<K>>) -> Point<K>
NDArray.max(self: NDArray<Point<degF>>) -> Point<degF>
NDArray.max(self: NDArray<Quantity<delta_degC>>) -> Quantity<delta_degC>
NDArray.max(self: NDArray<Quantity<delta_K>>) -> Quantity<delta_K>
NDArray.max(self: NDArray<Quantity<delta_degF>>) -> Quantity<delta_degF>
NDArray.max(self: NDArray<Quantity<kg>>) -> Quantity<kg>
NDArray.max(self: NDArray<Quantity<J>>) -> Quantity<J>
NDArray.max(self: NDArray<Quantity<kWh>>) -> Quantity<kWh>
NDArray.max(self: NDArray<Quantity<W>>) -> Quantity<W>
NDArray.max(self: NDArray<Quantity<kW>>) -> Quantity<kW>
NDArray.max(self: NDArray<Quantity<Pa>>) -> Quantity<Pa>
```

Return the max in the original declared unit/kind; empty arrays fail. A Point mean remains a Point. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.mean

```text
NDArray.mean(self: NDArray<Int8>) -> Float64
NDArray.mean(self: NDArray<UInt8>) -> Float64
NDArray.mean(self: NDArray<Int16>) -> Float64
NDArray.mean(self: NDArray<UInt16>) -> Float64
NDArray.mean(self: NDArray<Int32>) -> Float64
NDArray.mean(self: NDArray<UInt32>) -> Float64
NDArray.mean(self: NDArray<Int64>) -> Float64
NDArray.mean(self: NDArray<UInt64>) -> Float64
```

Return the arithmetic mean across all axes as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Intermediate Integer arithmetic overflow raises R3001. Float64 reductions and explicit to_float() conversion may round integer values beyond 2^53; elementwise arithmetic never silently promotes the dtype.

```text
NDArray.mean(self: NDArray<Float32>) -> Float64
```

Return the arithmetic mean across all axes as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Floating inputs and arithmetic results must be finite; invalid results raise R3001. Sum and matmul accumulate in Float64 and round final results to Float32.

```text
NDArray.mean(self: NDArray<Float64>) -> Float64
```

Return the arithmetic mean across all axes as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Floating inputs and arithmetic results must be finite; invalid results raise R3001.

```text
NDArray.mean(self: NDArray<Decimal>) -> Decimal
```

Return the arithmetic mean across all axes as Decimal; empty arrays raise R3001. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
NDArray.mean(self: NDArray<Quantity<"1">>) -> Quantity<"1">
NDArray.mean(self: NDArray<Quantity<m>>) -> Quantity<m>
NDArray.mean(self: NDArray<Quantity<cm>>) -> Quantity<cm>
NDArray.mean(self: NDArray<Quantity<mm>>) -> Quantity<mm>
NDArray.mean(self: NDArray<Quantity<km>>) -> Quantity<km>
NDArray.mean(self: NDArray<Quantity<s>>) -> Quantity<s>
NDArray.mean(self: NDArray<Quantity<h>>) -> Quantity<h>
NDArray.mean(self: NDArray<Quantity<"m/s">>) -> Quantity<"m/s">
NDArray.mean(self: NDArray<Quantity<"km/h">>) -> Quantity<"km/h">
NDArray.mean(self: NDArray<Quantity<N>>) -> Quantity<N>
NDArray.mean(self: NDArray<Quantity<"N/m">>) -> Quantity<"N/m">
NDArray.mean(self: NDArray<Point<degC>>) -> Point<degC>
NDArray.mean(self: NDArray<Point<K>>) -> Point<K>
NDArray.mean(self: NDArray<Point<degF>>) -> Point<degF>
NDArray.mean(self: NDArray<Quantity<delta_degC>>) -> Quantity<delta_degC>
NDArray.mean(self: NDArray<Quantity<delta_K>>) -> Quantity<delta_K>
NDArray.mean(self: NDArray<Quantity<delta_degF>>) -> Quantity<delta_degF>
NDArray.mean(self: NDArray<Quantity<kg>>) -> Quantity<kg>
NDArray.mean(self: NDArray<Quantity<J>>) -> Quantity<J>
NDArray.mean(self: NDArray<Quantity<kWh>>) -> Quantity<kWh>
NDArray.mean(self: NDArray<Quantity<W>>) -> Quantity<W>
NDArray.mean(self: NDArray<Quantity<kW>>) -> Quantity<kW>
NDArray.mean(self: NDArray<Quantity<Pa>>) -> Quantity<Pa>
```

Return the mean in the original declared unit/kind; empty arrays fail. A Point mean remains a Point. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

```text
NDArray.mean(self: NDArray<Float32>, axis: Int64) -> NDArray<Float64>
NDArray.mean(self: NDArray<Float64>, axis: Int64) -> NDArray<Float64>
```

See the research methods reference for input, output and backend requirements.

## NDArray.min

```text
NDArray.min(self: NDArray<Int8>) -> Int8
NDArray.min(self: NDArray<UInt8>) -> UInt8
NDArray.min(self: NDArray<Int16>) -> Int16
NDArray.min(self: NDArray<UInt16>) -> UInt16
NDArray.min(self: NDArray<Int32>) -> Int32
NDArray.min(self: NDArray<UInt32>) -> UInt32
NDArray.min(self: NDArray<Int64>) -> Int64
NDArray.min(self: NDArray<UInt64>) -> UInt64
```

Return the smallest element across all axes; empty arrays raise R3001. Time O(n); auxiliary space O(1). Intermediate Integer arithmetic overflow raises R3001. Float64 reductions and explicit to_float() conversion may round integer values beyond 2^53; elementwise arithmetic never silently promotes the dtype.

```text
NDArray.min(self: NDArray<Float32>) -> Float32
```

Return the smallest element across all axes; empty arrays raise R3001. Time O(n); auxiliary space O(1). Floating inputs and arithmetic results must be finite; invalid results raise R3001. Sum and matmul accumulate in Float64 and round final results to Float32.

```text
NDArray.min(self: NDArray<Float64>) -> Float64
```

Return the smallest element across all axes; empty arrays raise R3001. Time O(n); auxiliary space O(1). Floating inputs and arithmetic results must be finite; invalid results raise R3001.

```text
NDArray.min(self: NDArray<Decimal>) -> Decimal
```

Return the smallest element across all axes; empty arrays raise R3001. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
NDArray.min(self: NDArray<Quantity<"1">>) -> Quantity<"1">
NDArray.min(self: NDArray<Quantity<m>>) -> Quantity<m>
NDArray.min(self: NDArray<Quantity<cm>>) -> Quantity<cm>
NDArray.min(self: NDArray<Quantity<mm>>) -> Quantity<mm>
NDArray.min(self: NDArray<Quantity<km>>) -> Quantity<km>
NDArray.min(self: NDArray<Quantity<s>>) -> Quantity<s>
NDArray.min(self: NDArray<Quantity<h>>) -> Quantity<h>
NDArray.min(self: NDArray<Quantity<"m/s">>) -> Quantity<"m/s">
NDArray.min(self: NDArray<Quantity<"km/h">>) -> Quantity<"km/h">
NDArray.min(self: NDArray<Quantity<N>>) -> Quantity<N>
NDArray.min(self: NDArray<Quantity<"N/m">>) -> Quantity<"N/m">
NDArray.min(self: NDArray<Point<degC>>) -> Point<degC>
NDArray.min(self: NDArray<Point<K>>) -> Point<K>
NDArray.min(self: NDArray<Point<degF>>) -> Point<degF>
NDArray.min(self: NDArray<Quantity<delta_degC>>) -> Quantity<delta_degC>
NDArray.min(self: NDArray<Quantity<delta_K>>) -> Quantity<delta_K>
NDArray.min(self: NDArray<Quantity<delta_degF>>) -> Quantity<delta_degF>
NDArray.min(self: NDArray<Quantity<kg>>) -> Quantity<kg>
NDArray.min(self: NDArray<Quantity<J>>) -> Quantity<J>
NDArray.min(self: NDArray<Quantity<kWh>>) -> Quantity<kWh>
NDArray.min(self: NDArray<Quantity<W>>) -> Quantity<W>
NDArray.min(self: NDArray<Quantity<kW>>) -> Quantity<kW>
NDArray.min(self: NDArray<Quantity<Pa>>) -> Quantity<Pa>
```

Return the min in the original declared unit/kind; empty arrays fail. A Point mean remains a Point. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.mul

```text
NDArray.mul(self: NDArray<Int8>, other: NDArray<Int8>) -> NDArray<Int8>
NDArray.mul(self: NDArray<UInt8>, other: NDArray<UInt8>) -> NDArray<UInt8>
NDArray.mul(self: NDArray<Int16>, other: NDArray<Int16>) -> NDArray<Int16>
NDArray.mul(self: NDArray<UInt16>, other: NDArray<UInt16>) -> NDArray<UInt16>
NDArray.mul(self: NDArray<Int32>, other: NDArray<Int32>) -> NDArray<Int32>
NDArray.mul(self: NDArray<UInt32>, other: NDArray<UInt32>) -> NDArray<UInt32>
NDArray.mul(self: NDArray<Int64>, other: NDArray<Int64>) -> NDArray<Int64>
NDArray.mul(self: NDArray<UInt64>, other: NDArray<UInt64>) -> NDArray<UInt64>
```

Return a detached array of elementwise arithmetic with the same dtype using trailing-axis broadcasting. Align from the right: axis lengths must match or one must be 1; missing axes act as 1, and 0 with 1 yields 0. No expanded input buffers are allocated; incompatible shapes raise R3001 before any mutation. Time O(N + r); auxiliary space O(r), plus allocated output space O(N + r), for N broadcast output elements and maximum rank r. Intermediate Integer arithmetic overflow raises R3001. Float64 reductions and explicit to_float() conversion may round integer values beyond 2^53; elementwise arithmetic never silently promotes the dtype.

```text
NDArray.mul(self: NDArray<Float32>, other: NDArray<Float32>) -> NDArray<Float32>
```

Return a detached array of elementwise arithmetic with the same dtype using trailing-axis broadcasting. Align from the right: axis lengths must match or one must be 1; missing axes act as 1, and 0 with 1 yields 0. No expanded input buffers are allocated; incompatible shapes raise R3001 before any mutation. Time O(N + r); auxiliary space O(r), plus allocated output space O(N + r), for N broadcast output elements and maximum rank r. Floating inputs and arithmetic results must be finite; invalid results raise R3001. Sum and matmul accumulate in Float64 and round final results to Float32.

```text
NDArray.mul(self: NDArray<Float64>, other: NDArray<Float64>) -> NDArray<Float64>
```

Return a detached array of elementwise arithmetic with the same dtype using trailing-axis broadcasting. Align from the right: axis lengths must match or one must be 1; missing axes act as 1, and 0 with 1 yields 0. No expanded input buffers are allocated; incompatible shapes raise R3001 before any mutation. Time O(N + r); auxiliary space O(r), plus allocated output space O(N + r), for N broadcast output elements and maximum rank r. Floating inputs and arithmetic results must be finite; invalid results raise R3001.

```text
NDArray.mul(self: NDArray<Decimal>, other: NDArray<Decimal>) -> NDArray<Decimal>
```

Return a detached array of elementwise arithmetic with the same dtype using trailing-axis broadcasting. Align from the right: axis lengths must match or one must be 1; missing axes act as 1, and 0 with 1 yields 0. No expanded input buffers are allocated; incompatible shapes raise R3001 before any mutation. Time O(N + r); auxiliary space O(r), plus allocated output space O(N + r), for N broadcast output elements and maximum rank r. Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
NDArray.mul(self: NDArray<Quantity<"1">>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.mul(self: NDArray<Quantity<m>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.mul(self: NDArray<Quantity<cm>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.mul(self: NDArray<Quantity<mm>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.mul(self: NDArray<Quantity<km>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.mul(self: NDArray<Quantity<s>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.mul(self: NDArray<Quantity<h>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.mul(self: NDArray<Quantity<"m/s">>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.mul(self: NDArray<Quantity<"km/h">>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.mul(self: NDArray<Quantity<N>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.mul(self: NDArray<Quantity<"N/m">>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.mul(self: NDArray<Quantity<delta_degC>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.mul(self: NDArray<Quantity<delta_K>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.mul(self: NDArray<Quantity<delta_degF>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.mul(self: NDArray<Quantity<kg>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.mul(self: NDArray<Quantity<J>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.mul(self: NDArray<Quantity<kWh>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.mul(self: NDArray<Quantity<W>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.mul(self: NDArray<Quantity<kW>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.mul(self: NDArray<Quantity<Pa>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
```

Return fresh elementwise physical arithmetic with existing trailing-axis broadcasting; affine point rules and registered derived dimensions determine the result type. No expanded input copies. Time O(N + r); auxiliary space O(r), allocated output space O(N + r). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.ndim

```text
NDArray.ndim(self: NDArray<Int8>) -> Int64
NDArray.ndim(self: NDArray<UInt8>) -> Int64
NDArray.ndim(self: NDArray<Int16>) -> Int64
NDArray.ndim(self: NDArray<UInt16>) -> Int64
NDArray.ndim(self: NDArray<Int32>) -> Int64
NDArray.ndim(self: NDArray<UInt32>) -> Int64
NDArray.ndim(self: NDArray<Int64>) -> Int64
NDArray.ndim(self: NDArray<UInt64>) -> Int64
NDArray.ndim(self: NDArray<Float32>) -> Int64
NDArray.ndim(self: NDArray<Float64>) -> Int64
NDArray.ndim(self: NDArray<Decimal>) -> Int64
NDArray.ndim(self: NDArray<Bool>) -> Int64
```

Return the number of axes. Time O(1); auxiliary space O(1).

```text
NDArray.ndim(self: NDArray<String>) -> Int64
```

Return the number of axes. Time O(1); auxiliary space O(1). Copying String payloads adds O(B) time and space for B copied bytes; get/set add the selected String bytes.

```text
NDArray.ndim(self: NDArray<Quantity<"1">>) -> Int64
NDArray.ndim(self: NDArray<Quantity<m>>) -> Int64
NDArray.ndim(self: NDArray<Quantity<cm>>) -> Int64
NDArray.ndim(self: NDArray<Quantity<mm>>) -> Int64
NDArray.ndim(self: NDArray<Quantity<km>>) -> Int64
NDArray.ndim(self: NDArray<Quantity<s>>) -> Int64
NDArray.ndim(self: NDArray<Quantity<h>>) -> Int64
NDArray.ndim(self: NDArray<Quantity<"m/s">>) -> Int64
NDArray.ndim(self: NDArray<Quantity<"km/h">>) -> Int64
NDArray.ndim(self: NDArray<Quantity<N>>) -> Int64
NDArray.ndim(self: NDArray<Quantity<"N/m">>) -> Int64
NDArray.ndim(self: NDArray<Point<degC>>) -> Int64
NDArray.ndim(self: NDArray<Point<K>>) -> Int64
NDArray.ndim(self: NDArray<Point<degF>>) -> Int64
NDArray.ndim(self: NDArray<Quantity<delta_degC>>) -> Int64
NDArray.ndim(self: NDArray<Quantity<delta_K>>) -> Int64
NDArray.ndim(self: NDArray<Quantity<delta_degF>>) -> Int64
NDArray.ndim(self: NDArray<Quantity<kg>>) -> Int64
NDArray.ndim(self: NDArray<Quantity<J>>) -> Int64
NDArray.ndim(self: NDArray<Quantity<kWh>>) -> Int64
NDArray.ndim(self: NDArray<Quantity<W>>) -> Int64
NDArray.ndim(self: NDArray<Quantity<kW>>) -> Int64
NDArray.ndim(self: NDArray<Quantity<Pa>>) -> Int64
```

Return the number of axes. Time O(1); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.permute

```text
NDArray.permute(self: NDArray<Int8>, axes: List) -> NDArray<Int8>
NDArray.permute(self: NDArray<UInt8>, axes: List) -> NDArray<UInt8>
NDArray.permute(self: NDArray<Int16>, axes: List) -> NDArray<Int16>
NDArray.permute(self: NDArray<UInt16>, axes: List) -> NDArray<UInt16>
NDArray.permute(self: NDArray<Int32>, axes: List) -> NDArray<Int32>
NDArray.permute(self: NDArray<UInt32>, axes: List) -> NDArray<UInt32>
NDArray.permute(self: NDArray<Int64>, axes: List) -> NDArray<Int64>
NDArray.permute(self: NDArray<UInt64>, axes: List) -> NDArray<UInt64>
NDArray.permute(self: NDArray<Float32>, axes: List) -> NDArray<Float32>
NDArray.permute(self: NDArray<Float64>, axes: List) -> NDArray<Float64>
NDArray.permute(self: NDArray<Decimal>, axes: List) -> NDArray<Decimal>
NDArray.permute(self: NDArray<Bool>, axes: List) -> NDArray<Bool>
```

Reorder axes using an explicit permutation containing each zero-based axis once, and return a detached contiguous row-major copy. The receiver is unchanged. Time O(n + r); auxiliary space O(r), plus allocated output space O(n + r).

```text
NDArray.permute(self: NDArray<String>, axes: List) -> NDArray<String>
```

Reorder axes using an explicit permutation containing each zero-based axis once, and return a detached contiguous row-major copy. The receiver is unchanged. Time O(n + r); auxiliary space O(r), plus allocated output space O(n + r). Copying String payloads adds O(B) time and space for B copied bytes; get/set add the selected String bytes.

```text
NDArray.permute(self: NDArray<Quantity<"1">>, axes: List) -> NDArray<Quantity<"1">>
NDArray.permute(self: NDArray<Quantity<m>>, axes: List) -> NDArray<Quantity<m>>
NDArray.permute(self: NDArray<Quantity<cm>>, axes: List) -> NDArray<Quantity<cm>>
NDArray.permute(self: NDArray<Quantity<mm>>, axes: List) -> NDArray<Quantity<mm>>
NDArray.permute(self: NDArray<Quantity<km>>, axes: List) -> NDArray<Quantity<km>>
NDArray.permute(self: NDArray<Quantity<s>>, axes: List) -> NDArray<Quantity<s>>
NDArray.permute(self: NDArray<Quantity<h>>, axes: List) -> NDArray<Quantity<h>>
NDArray.permute(self: NDArray<Quantity<"m/s">>, axes: List) -> NDArray<Quantity<"m/s">>
NDArray.permute(self: NDArray<Quantity<"km/h">>, axes: List) -> NDArray<Quantity<"km/h">>
NDArray.permute(self: NDArray<Quantity<N>>, axes: List) -> NDArray<Quantity<N>>
NDArray.permute(self: NDArray<Quantity<"N/m">>, axes: List) -> NDArray<Quantity<"N/m">>
NDArray.permute(self: NDArray<Point<degC>>, axes: List) -> NDArray<Point<degC>>
NDArray.permute(self: NDArray<Point<K>>, axes: List) -> NDArray<Point<K>>
NDArray.permute(self: NDArray<Point<degF>>, axes: List) -> NDArray<Point<degF>>
NDArray.permute(self: NDArray<Quantity<delta_degC>>, axes: List) -> NDArray<Quantity<delta_degC>>
NDArray.permute(self: NDArray<Quantity<delta_K>>, axes: List) -> NDArray<Quantity<delta_K>>
NDArray.permute(self: NDArray<Quantity<delta_degF>>, axes: List) -> NDArray<Quantity<delta_degF>>
NDArray.permute(self: NDArray<Quantity<kg>>, axes: List) -> NDArray<Quantity<kg>>
NDArray.permute(self: NDArray<Quantity<J>>, axes: List) -> NDArray<Quantity<J>>
NDArray.permute(self: NDArray<Quantity<kWh>>, axes: List) -> NDArray<Quantity<kWh>>
NDArray.permute(self: NDArray<Quantity<W>>, axes: List) -> NDArray<Quantity<W>>
NDArray.permute(self: NDArray<Quantity<kW>>, axes: List) -> NDArray<Quantity<kW>>
NDArray.permute(self: NDArray<Quantity<Pa>>, axes: List) -> NDArray<Quantity<Pa>>
```

Reorder axes using an explicit permutation containing each zero-based axis once, and return a detached contiguous row-major copy. The receiver is unchanged. Time O(n + r); auxiliary space O(r), plus allocated output space O(n + r). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.reshape

```text
NDArray.reshape(self: NDArray<Int8>, shape: List) -> NDArray<Int8>
NDArray.reshape(self: NDArray<UInt8>, shape: List) -> NDArray<UInt8>
NDArray.reshape(self: NDArray<Int16>, shape: List) -> NDArray<Int16>
NDArray.reshape(self: NDArray<UInt16>, shape: List) -> NDArray<UInt16>
NDArray.reshape(self: NDArray<Int32>, shape: List) -> NDArray<Int32>
NDArray.reshape(self: NDArray<UInt32>, shape: List) -> NDArray<UInt32>
NDArray.reshape(self: NDArray<Int64>, shape: List) -> NDArray<Int64>
NDArray.reshape(self: NDArray<UInt64>, shape: List) -> NDArray<UInt64>
NDArray.reshape(self: NDArray<Float32>, shape: List) -> NDArray<Float32>
NDArray.reshape(self: NDArray<Float64>, shape: List) -> NDArray<Float64>
NDArray.reshape(self: NDArray<Decimal>, shape: List) -> NDArray<Decimal>
NDArray.reshape(self: NDArray<Bool>, shape: List) -> NDArray<Bool>
```

Return a new descriptor sharing the same contiguous fixed buffer. Total element count must stay equal; shapes have 1–8 axes and no -1 inference. Writes remain visible through aliases; use copy() to detach. Time O(r); allocated metadata space O(r), with no element copy.

```text
NDArray.reshape(self: NDArray<String>, shape: List) -> NDArray<String>
```

Return a new descriptor sharing the same contiguous fixed buffer. Total element count must stay equal; shapes have 1–8 axes and no -1 inference. Writes remain visible through aliases; use copy() to detach. Time O(r); allocated metadata space O(r), with no element copy. Copying String payloads adds O(B) time and space for B copied bytes; get/set add the selected String bytes.

```text
NDArray.reshape(self: NDArray<Quantity<"1">>, shape: List) -> NDArray<Quantity<"1">>
NDArray.reshape(self: NDArray<Quantity<m>>, shape: List) -> NDArray<Quantity<m>>
NDArray.reshape(self: NDArray<Quantity<cm>>, shape: List) -> NDArray<Quantity<cm>>
NDArray.reshape(self: NDArray<Quantity<mm>>, shape: List) -> NDArray<Quantity<mm>>
NDArray.reshape(self: NDArray<Quantity<km>>, shape: List) -> NDArray<Quantity<km>>
NDArray.reshape(self: NDArray<Quantity<s>>, shape: List) -> NDArray<Quantity<s>>
NDArray.reshape(self: NDArray<Quantity<h>>, shape: List) -> NDArray<Quantity<h>>
NDArray.reshape(self: NDArray<Quantity<"m/s">>, shape: List) -> NDArray<Quantity<"m/s">>
NDArray.reshape(self: NDArray<Quantity<"km/h">>, shape: List) -> NDArray<Quantity<"km/h">>
NDArray.reshape(self: NDArray<Quantity<N>>, shape: List) -> NDArray<Quantity<N>>
NDArray.reshape(self: NDArray<Quantity<"N/m">>, shape: List) -> NDArray<Quantity<"N/m">>
NDArray.reshape(self: NDArray<Point<degC>>, shape: List) -> NDArray<Point<degC>>
NDArray.reshape(self: NDArray<Point<K>>, shape: List) -> NDArray<Point<K>>
NDArray.reshape(self: NDArray<Point<degF>>, shape: List) -> NDArray<Point<degF>>
NDArray.reshape(self: NDArray<Quantity<delta_degC>>, shape: List) -> NDArray<Quantity<delta_degC>>
NDArray.reshape(self: NDArray<Quantity<delta_K>>, shape: List) -> NDArray<Quantity<delta_K>>
NDArray.reshape(self: NDArray<Quantity<delta_degF>>, shape: List) -> NDArray<Quantity<delta_degF>>
NDArray.reshape(self: NDArray<Quantity<kg>>, shape: List) -> NDArray<Quantity<kg>>
NDArray.reshape(self: NDArray<Quantity<J>>, shape: List) -> NDArray<Quantity<J>>
NDArray.reshape(self: NDArray<Quantity<kWh>>, shape: List) -> NDArray<Quantity<kWh>>
NDArray.reshape(self: NDArray<Quantity<W>>, shape: List) -> NDArray<Quantity<W>>
NDArray.reshape(self: NDArray<Quantity<kW>>, shape: List) -> NDArray<Quantity<kW>>
NDArray.reshape(self: NDArray<Quantity<Pa>>, shape: List) -> NDArray<Quantity<Pa>>
```

Return a new descriptor sharing the same contiguous fixed buffer. Total element count must stay equal; shapes have 1–8 axes and no -1 inference. Writes remain visible through aliases; use copy() to detach. Time O(r); allocated metadata space O(r), with no element copy. Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.scale

```text
NDArray.scale(self: NDArray<Int8>, factor: Int8) -> NDArray<Int8>
NDArray.scale(self: NDArray<UInt8>, factor: UInt8) -> NDArray<UInt8>
NDArray.scale(self: NDArray<Int16>, factor: Int16) -> NDArray<Int16>
NDArray.scale(self: NDArray<UInt16>, factor: UInt16) -> NDArray<UInt16>
NDArray.scale(self: NDArray<Int32>, factor: Int32) -> NDArray<Int32>
NDArray.scale(self: NDArray<UInt32>, factor: UInt32) -> NDArray<UInt32>
NDArray.scale(self: NDArray<Int64>, factor: Int64) -> NDArray<Int64>
NDArray.scale(self: NDArray<UInt64>, factor: UInt64) -> NDArray<UInt64>
```

Return a detached same-shape array multiplied by an exact-dtype scalar. Time O(n + r); allocated output space O(n + r). Intermediate Integer arithmetic overflow raises R3001. Float64 reductions and explicit to_float() conversion may round integer values beyond 2^53; elementwise arithmetic never silently promotes the dtype.

```text
NDArray.scale(self: NDArray<Float32>, factor: Float32) -> NDArray<Float32>
```

Return a detached same-shape array multiplied by an exact-dtype scalar. Time O(n + r); allocated output space O(n + r). Floating inputs and arithmetic results must be finite; invalid results raise R3001. Sum and matmul accumulate in Float64 and round final results to Float32.

```text
NDArray.scale(self: NDArray<Float64>, factor: Float64) -> NDArray<Float64>
```

Return a detached same-shape array multiplied by an exact-dtype scalar. Time O(n + r); allocated output space O(n + r). Floating inputs and arithmetic results must be finite; invalid results raise R3001.

```text
NDArray.scale(self: NDArray<Decimal>, factor: Decimal) -> NDArray<Decimal>
```

Return a detached same-shape array multiplied by an exact-dtype scalar. Time O(n + r); allocated output space O(n + r). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
NDArray.scale(self: NDArray<Quantity<"1">>, factor: Float64) -> NDArray<Quantity<"1">>
NDArray.scale(self: NDArray<Quantity<m>>, factor: Float64) -> NDArray<Quantity<m>>
NDArray.scale(self: NDArray<Quantity<cm>>, factor: Float64) -> NDArray<Quantity<cm>>
NDArray.scale(self: NDArray<Quantity<mm>>, factor: Float64) -> NDArray<Quantity<mm>>
NDArray.scale(self: NDArray<Quantity<km>>, factor: Float64) -> NDArray<Quantity<km>>
NDArray.scale(self: NDArray<Quantity<s>>, factor: Float64) -> NDArray<Quantity<s>>
NDArray.scale(self: NDArray<Quantity<h>>, factor: Float64) -> NDArray<Quantity<h>>
NDArray.scale(self: NDArray<Quantity<"m/s">>, factor: Float64) -> NDArray<Quantity<"m/s">>
NDArray.scale(self: NDArray<Quantity<"km/h">>, factor: Float64) -> NDArray<Quantity<"km/h">>
NDArray.scale(self: NDArray<Quantity<N>>, factor: Float64) -> NDArray<Quantity<N>>
NDArray.scale(self: NDArray<Quantity<"N/m">>, factor: Float64) -> NDArray<Quantity<"N/m">>
NDArray.scale(self: NDArray<Quantity<delta_degC>>, factor: Float64) -> NDArray<Quantity<delta_degC>>
NDArray.scale(self: NDArray<Quantity<delta_K>>, factor: Float64) -> NDArray<Quantity<delta_K>>
NDArray.scale(self: NDArray<Quantity<delta_degF>>, factor: Float64) -> NDArray<Quantity<delta_degF>>
NDArray.scale(self: NDArray<Quantity<kg>>, factor: Float64) -> NDArray<Quantity<kg>>
NDArray.scale(self: NDArray<Quantity<J>>, factor: Float64) -> NDArray<Quantity<J>>
NDArray.scale(self: NDArray<Quantity<kWh>>, factor: Float64) -> NDArray<Quantity<kWh>>
NDArray.scale(self: NDArray<Quantity<W>>, factor: Float64) -> NDArray<Quantity<W>>
NDArray.scale(self: NDArray<Quantity<kW>>, factor: Float64) -> NDArray<Quantity<kW>>
NDArray.scale(self: NDArray<Quantity<Pa>>, factor: Float64) -> NDArray<Quantity<Pa>>
```

Return a fresh same-unit buffer scaled by a finite Float64; point scaling is unavailable. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.set

```text
NDArray.set(self: NDArray<Int8>, indices: List, value: Int8) -> Unit
NDArray.set(self: NDArray<UInt8>, indices: List, value: UInt8) -> Unit
NDArray.set(self: NDArray<Int16>, indices: List, value: Int16) -> Unit
NDArray.set(self: NDArray<UInt16>, indices: List, value: UInt16) -> Unit
NDArray.set(self: NDArray<Int32>, indices: List, value: Int32) -> Unit
NDArray.set(self: NDArray<UInt32>, indices: List, value: UInt32) -> Unit
NDArray.set(self: NDArray<Int64>, indices: List, value: Int64) -> Unit
NDArray.set(self: NDArray<UInt64>, indices: List, value: UInt64) -> Unit
NDArray.set(self: NDArray<Float32>, indices: List, value: Float32) -> Unit
NDArray.set(self: NDArray<Float64>, indices: List, value: Float64) -> Unit
NDArray.set(self: NDArray<Decimal>, indices: List, value: Decimal) -> Unit
NDArray.set(self: NDArray<Bool>, indices: List, value: Bool) -> Unit
```

Replace one indexed element after validating exactly r coordinates and the exact dtype. Shared reshape aliases observe the write; fixed-array sorted metadata stays correct. Invalid coordinates or values raise R3001 before mutation. Time O(r); auxiliary space O(r) for validated coordinates.

```text
NDArray.set(self: NDArray<String>, indices: List, value: String) -> Unit
```

Replace one indexed element after validating exactly r coordinates and the exact dtype. Shared reshape aliases observe the write; fixed-array sorted metadata stays correct. Invalid coordinates or values raise R3001 before mutation. Time O(r); auxiliary space O(r) for validated coordinates. Copying String payloads adds O(B) time and space for B copied bytes; get/set add the selected String bytes.

```text
NDArray.set(self: NDArray<Quantity<"1">>, indices: List, value: Quantity<"1">) -> Unit
NDArray.set(self: NDArray<Quantity<m>>, indices: List, value: Quantity<m>) -> Unit
NDArray.set(self: NDArray<Quantity<cm>>, indices: List, value: Quantity<cm>) -> Unit
NDArray.set(self: NDArray<Quantity<mm>>, indices: List, value: Quantity<mm>) -> Unit
NDArray.set(self: NDArray<Quantity<km>>, indices: List, value: Quantity<km>) -> Unit
NDArray.set(self: NDArray<Quantity<s>>, indices: List, value: Quantity<s>) -> Unit
NDArray.set(self: NDArray<Quantity<h>>, indices: List, value: Quantity<h>) -> Unit
NDArray.set(self: NDArray<Quantity<"m/s">>, indices: List, value: Quantity<"m/s">) -> Unit
NDArray.set(self: NDArray<Quantity<"km/h">>, indices: List, value: Quantity<"km/h">) -> Unit
NDArray.set(self: NDArray<Quantity<N>>, indices: List, value: Quantity<N>) -> Unit
NDArray.set(self: NDArray<Quantity<"N/m">>, indices: List, value: Quantity<"N/m">) -> Unit
NDArray.set(self: NDArray<Point<degC>>, indices: List, value: Point<degC>) -> Unit
NDArray.set(self: NDArray<Point<K>>, indices: List, value: Point<K>) -> Unit
NDArray.set(self: NDArray<Point<degF>>, indices: List, value: Point<degF>) -> Unit
NDArray.set(self: NDArray<Quantity<delta_degC>>, indices: List, value: Quantity<delta_degC>) -> Unit
NDArray.set(self: NDArray<Quantity<delta_K>>, indices: List, value: Quantity<delta_K>) -> Unit
NDArray.set(self: NDArray<Quantity<delta_degF>>, indices: List, value: Quantity<delta_degF>) -> Unit
NDArray.set(self: NDArray<Quantity<kg>>, indices: List, value: Quantity<kg>) -> Unit
NDArray.set(self: NDArray<Quantity<J>>, indices: List, value: Quantity<J>) -> Unit
NDArray.set(self: NDArray<Quantity<kWh>>, indices: List, value: Quantity<kWh>) -> Unit
NDArray.set(self: NDArray<Quantity<W>>, indices: List, value: Quantity<W>) -> Unit
NDArray.set(self: NDArray<Quantity<kW>>, indices: List, value: Quantity<kW>) -> Unit
NDArray.set(self: NDArray<Quantity<Pa>>, indices: List, value: Quantity<Pa>) -> Unit
```

Replace one indexed element after validating exactly r coordinates and the exact dtype. Shared reshape aliases observe the write; fixed-array sorted metadata stays correct. Invalid coordinates or values raise R3001 before mutation. Time O(r); auxiliary space O(r) for validated coordinates. Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.shape

```text
NDArray.shape(self: NDArray<Int8>) -> List
NDArray.shape(self: NDArray<UInt8>) -> List
NDArray.shape(self: NDArray<Int16>) -> List
NDArray.shape(self: NDArray<UInt16>) -> List
NDArray.shape(self: NDArray<Int32>) -> List
NDArray.shape(self: NDArray<UInt32>) -> List
NDArray.shape(self: NDArray<Int64>) -> List
NDArray.shape(self: NDArray<UInt64>) -> List
NDArray.shape(self: NDArray<Float32>) -> List
NDArray.shape(self: NDArray<Float64>) -> List
NDArray.shape(self: NDArray<Decimal>) -> List
NDArray.shape(self: NDArray<Bool>) -> List
```

Return a detached List of Int64 axis lengths, in row-major axis order. Time O(r); allocated output space O(r).

```text
NDArray.shape(self: NDArray<String>) -> List
```

Return a detached List of Int64 axis lengths, in row-major axis order. Time O(r); allocated output space O(r). Copying String payloads adds O(B) time and space for B copied bytes; get/set add the selected String bytes.

```text
NDArray.shape(self: NDArray<Quantity<"1">>) -> List
NDArray.shape(self: NDArray<Quantity<m>>) -> List
NDArray.shape(self: NDArray<Quantity<cm>>) -> List
NDArray.shape(self: NDArray<Quantity<mm>>) -> List
NDArray.shape(self: NDArray<Quantity<km>>) -> List
NDArray.shape(self: NDArray<Quantity<s>>) -> List
NDArray.shape(self: NDArray<Quantity<h>>) -> List
NDArray.shape(self: NDArray<Quantity<"m/s">>) -> List
NDArray.shape(self: NDArray<Quantity<"km/h">>) -> List
NDArray.shape(self: NDArray<Quantity<N>>) -> List
NDArray.shape(self: NDArray<Quantity<"N/m">>) -> List
NDArray.shape(self: NDArray<Point<degC>>) -> List
NDArray.shape(self: NDArray<Point<K>>) -> List
NDArray.shape(self: NDArray<Point<degF>>) -> List
NDArray.shape(self: NDArray<Quantity<delta_degC>>) -> List
NDArray.shape(self: NDArray<Quantity<delta_K>>) -> List
NDArray.shape(self: NDArray<Quantity<delta_degF>>) -> List
NDArray.shape(self: NDArray<Quantity<kg>>) -> List
NDArray.shape(self: NDArray<Quantity<J>>) -> List
NDArray.shape(self: NDArray<Quantity<kWh>>) -> List
NDArray.shape(self: NDArray<Quantity<W>>) -> List
NDArray.shape(self: NDArray<Quantity<kW>>) -> List
NDArray.shape(self: NDArray<Quantity<Pa>>) -> List
```

Return a detached List of Int64 axis lengths, in row-major axis order. Time O(r); allocated output space O(r). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.slice

```text
NDArray.slice(self: NDArray<Float32>, axis: Int64, start: Int64, stop: Int64) -> NDArray<Float32>
NDArray.slice(self: NDArray<Float64>, axis: Int64, start: Int64, stop: Int64) -> NDArray<Float64>
```

See the research methods reference for input, output and backend requirements.

## NDArray.snapshot

```text
NDArray.snapshot(self: NDArray<Int8>) -> FrozenArray<Int8>
```

Copy live elements once into an immutable FrozenArray<Int8>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
NDArray.snapshot(self: NDArray<UInt8>) -> FrozenArray<UInt8>
```

Copy live elements once into an immutable FrozenArray<UInt8>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
NDArray.snapshot(self: NDArray<Int16>) -> FrozenArray<Int16>
```

Copy live elements once into an immutable FrozenArray<Int16>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
NDArray.snapshot(self: NDArray<UInt16>) -> FrozenArray<UInt16>
```

Copy live elements once into an immutable FrozenArray<UInt16>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
NDArray.snapshot(self: NDArray<Int32>) -> FrozenArray<Int32>
```

Copy live elements once into an immutable FrozenArray<Int32>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
NDArray.snapshot(self: NDArray<UInt32>) -> FrozenArray<UInt32>
```

Copy live elements once into an immutable FrozenArray<UInt32>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
NDArray.snapshot(self: NDArray<Int64>) -> FrozenArray<Int64>
```

Copy live elements once into an immutable FrozenArray<Int64>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
NDArray.snapshot(self: NDArray<UInt64>) -> FrozenArray<UInt64>
```

Copy live elements once into an immutable FrozenArray<UInt64>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
NDArray.snapshot(self: NDArray<Float32>) -> FrozenArray<Float32>
```

Copy live elements once into an immutable FrozenArray<Float32>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
NDArray.snapshot(self: NDArray<Float64>) -> FrozenArray<Float64>
```

Copy live elements once into an immutable FrozenArray<Float64>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
NDArray.snapshot(self: NDArray<Decimal>) -> FrozenArray<Decimal>
```

Copy live elements once into an immutable FrozenArray<Decimal>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Decimal transport preserves scale and signed zero in canonical 24-byte slots. Receiving frozen Decimal storage uses owned immutable handles, with no shared-page import claim. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

## NDArray.std

```text
NDArray.std(self: NDArray<Int8>) -> Float64
NDArray.std(self: NDArray<UInt8>) -> Float64
NDArray.std(self: NDArray<Int16>) -> Float64
NDArray.std(self: NDArray<UInt16>) -> Float64
NDArray.std(self: NDArray<Int32>) -> Float64
NDArray.std(self: NDArray<UInt32>) -> Float64
NDArray.std(self: NDArray<Int64>) -> Float64
NDArray.std(self: NDArray<UInt64>) -> Float64
```

Return population standard deviation across all axes (ddof=0) as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Intermediate Integer arithmetic overflow raises R3001. Float64 reductions and explicit to_float() conversion may round integer values beyond 2^53; elementwise arithmetic never silently promotes the dtype.

```text
NDArray.std(self: NDArray<Float32>) -> Float64
```

Return population standard deviation across all axes (ddof=0) as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Floating inputs and arithmetic results must be finite; invalid results raise R3001. Sum and matmul accumulate in Float64 and round final results to Float32.

```text
NDArray.std(self: NDArray<Float64>) -> Float64
```

Return population standard deviation across all axes (ddof=0) as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Floating inputs and arithmetic results must be finite; invalid results raise R3001.

```text
NDArray.std(self: NDArray<Quantity<"1">>) -> Quantity<"1">
NDArray.std(self: NDArray<Quantity<m>>) -> Quantity<m>
NDArray.std(self: NDArray<Quantity<cm>>) -> Quantity<cm>
NDArray.std(self: NDArray<Quantity<mm>>) -> Quantity<mm>
NDArray.std(self: NDArray<Quantity<km>>) -> Quantity<km>
NDArray.std(self: NDArray<Quantity<s>>) -> Quantity<s>
NDArray.std(self: NDArray<Quantity<h>>) -> Quantity<h>
NDArray.std(self: NDArray<Quantity<"m/s">>) -> Quantity<"m/s">
NDArray.std(self: NDArray<Quantity<"km/h">>) -> Quantity<"km/h">
NDArray.std(self: NDArray<Quantity<N>>) -> Quantity<N>
NDArray.std(self: NDArray<Quantity<"N/m">>) -> Quantity<"N/m">
NDArray.std(self: NDArray<Point<degC>>) -> Quantity<delta_degC>
NDArray.std(self: NDArray<Point<K>>) -> Quantity<delta_K>
NDArray.std(self: NDArray<Point<degF>>) -> Quantity<delta_degF>
NDArray.std(self: NDArray<Quantity<delta_degC>>) -> Quantity<delta_degC>
NDArray.std(self: NDArray<Quantity<delta_K>>) -> Quantity<delta_K>
NDArray.std(self: NDArray<Quantity<delta_degF>>) -> Quantity<delta_degF>
NDArray.std(self: NDArray<Quantity<kg>>) -> Quantity<kg>
NDArray.std(self: NDArray<Quantity<J>>) -> Quantity<J>
NDArray.std(self: NDArray<Quantity<kWh>>) -> Quantity<kWh>
NDArray.std(self: NDArray<Quantity<W>>) -> Quantity<W>
NDArray.std(self: NDArray<Quantity<kW>>) -> Quantity<kW>
NDArray.std(self: NDArray<Quantity<Pa>>) -> Quantity<Pa>
```

Return population standard deviation in the original quantity unit or the Point difference unit; empty arrays fail. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

```text
NDArray.std(self: NDArray<Float32>, axis: Int64, ddof: Int64) -> NDArray<Float64>
NDArray.std(self: NDArray<Float64>, axis: Int64, ddof: Int64) -> NDArray<Float64>
```

See the research methods reference for input, output and backend requirements.

## NDArray.strides

```text
NDArray.strides(self: NDArray<Int8>) -> List
NDArray.strides(self: NDArray<UInt8>) -> List
NDArray.strides(self: NDArray<Int16>) -> List
NDArray.strides(self: NDArray<UInt16>) -> List
NDArray.strides(self: NDArray<Int32>) -> List
NDArray.strides(self: NDArray<UInt32>) -> List
NDArray.strides(self: NDArray<Int64>) -> List
NDArray.strides(self: NDArray<UInt64>) -> List
NDArray.strides(self: NDArray<Float32>) -> List
NDArray.strides(self: NDArray<Float64>) -> List
NDArray.strides(self: NDArray<Decimal>) -> List
NDArray.strides(self: NDArray<Bool>) -> List
NDArray.strides(self: NDArray<String>) -> List
NDArray.strides(self: NDArray<Quantity<"1">>) -> List
NDArray.strides(self: NDArray<Quantity<m>>) -> List
NDArray.strides(self: NDArray<Quantity<cm>>) -> List
NDArray.strides(self: NDArray<Quantity<mm>>) -> List
NDArray.strides(self: NDArray<Quantity<km>>) -> List
NDArray.strides(self: NDArray<Quantity<s>>) -> List
NDArray.strides(self: NDArray<Quantity<h>>) -> List
NDArray.strides(self: NDArray<Quantity<"m/s">>) -> List
NDArray.strides(self: NDArray<Quantity<"km/h">>) -> List
NDArray.strides(self: NDArray<Quantity<N>>) -> List
NDArray.strides(self: NDArray<Quantity<"N/m">>) -> List
NDArray.strides(self: NDArray<Point<degC>>) -> List
NDArray.strides(self: NDArray<Point<K>>) -> List
NDArray.strides(self: NDArray<Point<degF>>) -> List
NDArray.strides(self: NDArray<Quantity<delta_degC>>) -> List
NDArray.strides(self: NDArray<Quantity<delta_K>>) -> List
NDArray.strides(self: NDArray<Quantity<delta_degF>>) -> List
NDArray.strides(self: NDArray<Quantity<kg>>) -> List
NDArray.strides(self: NDArray<Quantity<J>>) -> List
NDArray.strides(self: NDArray<Quantity<kWh>>) -> List
NDArray.strides(self: NDArray<Quantity<W>>) -> List
NDArray.strides(self: NDArray<Quantity<kW>>) -> List
NDArray.strides(self: NDArray<Quantity<Pa>>) -> List
```

Return strides in elements for the current layout. A slice retains its source strides.

## NDArray.sub

```text
NDArray.sub(self: NDArray<Int8>, other: NDArray<Int8>) -> NDArray<Int8>
NDArray.sub(self: NDArray<UInt8>, other: NDArray<UInt8>) -> NDArray<UInt8>
NDArray.sub(self: NDArray<Int16>, other: NDArray<Int16>) -> NDArray<Int16>
NDArray.sub(self: NDArray<UInt16>, other: NDArray<UInt16>) -> NDArray<UInt16>
NDArray.sub(self: NDArray<Int32>, other: NDArray<Int32>) -> NDArray<Int32>
NDArray.sub(self: NDArray<UInt32>, other: NDArray<UInt32>) -> NDArray<UInt32>
NDArray.sub(self: NDArray<Int64>, other: NDArray<Int64>) -> NDArray<Int64>
NDArray.sub(self: NDArray<UInt64>, other: NDArray<UInt64>) -> NDArray<UInt64>
```

Return a detached array of elementwise arithmetic with the same dtype using trailing-axis broadcasting. Align from the right: axis lengths must match or one must be 1; missing axes act as 1, and 0 with 1 yields 0. No expanded input buffers are allocated; incompatible shapes raise R3001 before any mutation. Time O(N + r); auxiliary space O(r), plus allocated output space O(N + r), for N broadcast output elements and maximum rank r. Intermediate Integer arithmetic overflow raises R3001. Float64 reductions and explicit to_float() conversion may round integer values beyond 2^53; elementwise arithmetic never silently promotes the dtype.

```text
NDArray.sub(self: NDArray<Float32>, other: NDArray<Float32>) -> NDArray<Float32>
```

Return a detached array of elementwise arithmetic with the same dtype using trailing-axis broadcasting. Align from the right: axis lengths must match or one must be 1; missing axes act as 1, and 0 with 1 yields 0. No expanded input buffers are allocated; incompatible shapes raise R3001 before any mutation. Time O(N + r); auxiliary space O(r), plus allocated output space O(N + r), for N broadcast output elements and maximum rank r. Floating inputs and arithmetic results must be finite; invalid results raise R3001. Sum and matmul accumulate in Float64 and round final results to Float32.

```text
NDArray.sub(self: NDArray<Float64>, other: NDArray<Float64>) -> NDArray<Float64>
```

Return a detached array of elementwise arithmetic with the same dtype using trailing-axis broadcasting. Align from the right: axis lengths must match or one must be 1; missing axes act as 1, and 0 with 1 yields 0. No expanded input buffers are allocated; incompatible shapes raise R3001 before any mutation. Time O(N + r); auxiliary space O(r), plus allocated output space O(N + r), for N broadcast output elements and maximum rank r. Floating inputs and arithmetic results must be finite; invalid results raise R3001.

```text
NDArray.sub(self: NDArray<Decimal>, other: NDArray<Decimal>) -> NDArray<Decimal>
```

Return a detached array of elementwise arithmetic with the same dtype using trailing-axis broadcasting. Align from the right: axis lengths must match or one must be 1; missing axes act as 1, and 0 with 1 yields 0. No expanded input buffers are allocated; incompatible shapes raise R3001 before any mutation. Time O(N + r); auxiliary space O(r), plus allocated output space O(N + r), for N broadcast output elements and maximum rank r. Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
NDArray.sub(self: NDArray<Quantity<"1">>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Quantity<m>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Quantity<cm>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Quantity<mm>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Quantity<km>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Quantity<s>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Quantity<h>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Quantity<"m/s">>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Quantity<"km/h">>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Quantity<N>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Quantity<"N/m">>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Point<degC>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Point<K>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Point<degF>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Quantity<delta_degC>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Quantity<delta_K>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Quantity<delta_degF>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Quantity<kg>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Quantity<J>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Quantity<kWh>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Quantity<W>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Quantity<kW>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
NDArray.sub(self: NDArray<Quantity<Pa>>, other: NDArray<QuantityOrPoint<unit>>) -> NDArray<physical_result>
```

Return fresh elementwise physical arithmetic with existing trailing-axis broadcasting; affine point rules and registered derived dimensions determine the result type. No expanded input copies. Time O(N + r); auxiliary space O(r), allocated output space O(N + r). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.sum

```text
NDArray.sum(self: NDArray<Int8>) -> Int8
NDArray.sum(self: NDArray<UInt8>) -> UInt8
NDArray.sum(self: NDArray<Int16>) -> Int16
NDArray.sum(self: NDArray<UInt16>) -> UInt16
NDArray.sum(self: NDArray<Int32>) -> Int32
NDArray.sum(self: NDArray<UInt32>) -> UInt32
NDArray.sum(self: NDArray<Int64>) -> Int64
NDArray.sum(self: NDArray<UInt64>) -> UInt64
```

Reduce all axes to the declared dtype; an empty sum is zero. Time O(n); auxiliary space O(1). Intermediate Integer arithmetic overflow raises R3001. Float64 reductions and explicit to_float() conversion may round integer values beyond 2^53; elementwise arithmetic never silently promotes the dtype.

```text
NDArray.sum(self: NDArray<Float32>) -> Float32
```

Reduce all axes to the declared dtype; an empty sum is zero. Time O(n); auxiliary space O(1). Floating inputs and arithmetic results must be finite; invalid results raise R3001. Sum and matmul accumulate in Float64 and round final results to Float32.

```text
NDArray.sum(self: NDArray<Float64>) -> Float64
```

Reduce all axes to the declared dtype; an empty sum is zero. Time O(n); auxiliary space O(1). Floating inputs and arithmetic results must be finite; invalid results raise R3001.

```text
NDArray.sum(self: NDArray<Decimal>) -> Decimal
```

Reduce all axes to the declared dtype; an empty sum is zero. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
NDArray.sum(self: NDArray<Quantity<"1">>) -> Quantity<"1">
NDArray.sum(self: NDArray<Quantity<m>>) -> Quantity<m>
NDArray.sum(self: NDArray<Quantity<cm>>) -> Quantity<cm>
NDArray.sum(self: NDArray<Quantity<mm>>) -> Quantity<mm>
NDArray.sum(self: NDArray<Quantity<km>>) -> Quantity<km>
NDArray.sum(self: NDArray<Quantity<s>>) -> Quantity<s>
NDArray.sum(self: NDArray<Quantity<h>>) -> Quantity<h>
NDArray.sum(self: NDArray<Quantity<"m/s">>) -> Quantity<"m/s">
NDArray.sum(self: NDArray<Quantity<"km/h">>) -> Quantity<"km/h">
NDArray.sum(self: NDArray<Quantity<N>>) -> Quantity<N>
NDArray.sum(self: NDArray<Quantity<"N/m">>) -> Quantity<"N/m">
NDArray.sum(self: NDArray<Quantity<delta_degC>>) -> Quantity<delta_degC>
NDArray.sum(self: NDArray<Quantity<delta_K>>) -> Quantity<delta_K>
NDArray.sum(self: NDArray<Quantity<delta_degF>>) -> Quantity<delta_degF>
NDArray.sum(self: NDArray<Quantity<kg>>) -> Quantity<kg>
NDArray.sum(self: NDArray<Quantity<J>>) -> Quantity<J>
NDArray.sum(self: NDArray<Quantity<kWh>>) -> Quantity<kWh>
NDArray.sum(self: NDArray<Quantity<W>>) -> Quantity<W>
NDArray.sum(self: NDArray<Quantity<kW>>) -> Quantity<kW>
NDArray.sum(self: NDArray<Quantity<Pa>>) -> Quantity<Pa>
```

Return the sum in the declared quantity unit; an empty sum is zero in that unit. Point sums are unavailable. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

```text
NDArray.sum(self: NDArray<Float32>, axis: Int64) -> NDArray<Float64>
NDArray.sum(self: NDArray<Float64>, axis: Int64) -> NDArray<Float64>
```

See the research methods reference for input, output and backend requirements.

## NDArray.to

```text
NDArray.to(self: NDArray<Quantity<"1">>, target_unit: String) -> NDArray<Quantity<target_unit>>
NDArray.to(self: NDArray<Quantity<m>>, target_unit: String) -> NDArray<Quantity<target_unit>>
NDArray.to(self: NDArray<Quantity<cm>>, target_unit: String) -> NDArray<Quantity<target_unit>>
NDArray.to(self: NDArray<Quantity<mm>>, target_unit: String) -> NDArray<Quantity<target_unit>>
NDArray.to(self: NDArray<Quantity<km>>, target_unit: String) -> NDArray<Quantity<target_unit>>
NDArray.to(self: NDArray<Quantity<s>>, target_unit: String) -> NDArray<Quantity<target_unit>>
NDArray.to(self: NDArray<Quantity<h>>, target_unit: String) -> NDArray<Quantity<target_unit>>
NDArray.to(self: NDArray<Quantity<"m/s">>, target_unit: String) -> NDArray<Quantity<target_unit>>
NDArray.to(self: NDArray<Quantity<"km/h">>, target_unit: String) -> NDArray<Quantity<target_unit>>
NDArray.to(self: NDArray<Quantity<N>>, target_unit: String) -> NDArray<Quantity<target_unit>>
NDArray.to(self: NDArray<Quantity<"N/m">>, target_unit: String) -> NDArray<Quantity<target_unit>>
NDArray.to(self: NDArray<Point<degC>>, target_unit: String) -> NDArray<Point<target_unit>>
NDArray.to(self: NDArray<Point<K>>, target_unit: String) -> NDArray<Point<target_unit>>
NDArray.to(self: NDArray<Point<degF>>, target_unit: String) -> NDArray<Point<target_unit>>
NDArray.to(self: NDArray<Quantity<delta_degC>>, target_unit: String) -> NDArray<Quantity<target_unit>>
NDArray.to(self: NDArray<Quantity<delta_K>>, target_unit: String) -> NDArray<Quantity<target_unit>>
NDArray.to(self: NDArray<Quantity<delta_degF>>, target_unit: String) -> NDArray<Quantity<target_unit>>
NDArray.to(self: NDArray<Quantity<kg>>, target_unit: String) -> NDArray<Quantity<target_unit>>
NDArray.to(self: NDArray<Quantity<J>>, target_unit: String) -> NDArray<Quantity<target_unit>>
NDArray.to(self: NDArray<Quantity<kWh>>, target_unit: String) -> NDArray<Quantity<target_unit>>
NDArray.to(self: NDArray<Quantity<W>>, target_unit: String) -> NDArray<Quantity<target_unit>>
NDArray.to(self: NDArray<Quantity<kW>>, target_unit: String) -> NDArray<Quantity<target_unit>>
NDArray.to(self: NDArray<Quantity<Pa>>, target_unit: String) -> NDArray<Quantity<target_unit>>
```

Convert to a literal compatible target unit in a fresh buffer, including a same-unit request. The receiver and its aliases remain unchanged. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.to_float

```text
NDArray.to_float(self: NDArray<Int8>) -> NDArray<Float64>
NDArray.to_float(self: NDArray<UInt8>) -> NDArray<Float64>
NDArray.to_float(self: NDArray<Int16>) -> NDArray<Float64>
NDArray.to_float(self: NDArray<UInt16>) -> NDArray<Float64>
NDArray.to_float(self: NDArray<Int32>) -> NDArray<Float64>
NDArray.to_float(self: NDArray<UInt32>) -> NDArray<Float64>
NDArray.to_float(self: NDArray<Int64>) -> NDArray<Float64>
NDArray.to_float(self: NDArray<UInt64>) -> NDArray<Float64>
NDArray.to_float(self: NDArray<Float32>) -> NDArray<Float64>
NDArray.to_float(self: NDArray<Float64>) -> NDArray<Float64>
NDArray.to_float(self: NDArray<Decimal>) -> NDArray<Float64>
```

Return an independent same-shape Float64 array; explicit conversion permits binary rounding, including Decimal underflow to zero; finite overflow fails. Time O(n + r); allocated output space O(n + r).

## NDArray.to_list

```text
NDArray.to_list(self: NDArray<Int8>) -> List
NDArray.to_list(self: NDArray<UInt8>) -> List
NDArray.to_list(self: NDArray<Int16>) -> List
NDArray.to_list(self: NDArray<UInt16>) -> List
NDArray.to_list(self: NDArray<Int32>) -> List
NDArray.to_list(self: NDArray<UInt32>) -> List
NDArray.to_list(self: NDArray<Int64>) -> List
NDArray.to_list(self: NDArray<UInt64>) -> List
NDArray.to_list(self: NDArray<Float32>) -> List
NDArray.to_list(self: NDArray<Float64>) -> List
NDArray.to_list(self: NDArray<Decimal>) -> List
NDArray.to_list(self: NDArray<Bool>) -> List
```

Copy elements into a flat mixed-value List in row-major order. Shape is not preserved in the result. Time O(n); allocated output space O(n).

```text
NDArray.to_list(self: NDArray<String>) -> List
```

Copy elements into a flat mixed-value List in row-major order. Shape is not preserved in the result. Time O(n); allocated output space O(n). Copying String payloads adds O(B) time and space for B copied bytes; get/set add the selected String bytes.

```text
NDArray.to_list(self: NDArray<Quantity<"1">>) -> List
NDArray.to_list(self: NDArray<Quantity<m>>) -> List
NDArray.to_list(self: NDArray<Quantity<cm>>) -> List
NDArray.to_list(self: NDArray<Quantity<mm>>) -> List
NDArray.to_list(self: NDArray<Quantity<km>>) -> List
NDArray.to_list(self: NDArray<Quantity<s>>) -> List
NDArray.to_list(self: NDArray<Quantity<h>>) -> List
NDArray.to_list(self: NDArray<Quantity<"m/s">>) -> List
NDArray.to_list(self: NDArray<Quantity<"km/h">>) -> List
NDArray.to_list(self: NDArray<Quantity<N>>) -> List
NDArray.to_list(self: NDArray<Quantity<"N/m">>) -> List
NDArray.to_list(self: NDArray<Point<degC>>) -> List
NDArray.to_list(self: NDArray<Point<K>>) -> List
NDArray.to_list(self: NDArray<Point<degF>>) -> List
NDArray.to_list(self: NDArray<Quantity<delta_degC>>) -> List
NDArray.to_list(self: NDArray<Quantity<delta_K>>) -> List
NDArray.to_list(self: NDArray<Quantity<delta_degF>>) -> List
NDArray.to_list(self: NDArray<Quantity<kg>>) -> List
NDArray.to_list(self: NDArray<Quantity<J>>) -> List
NDArray.to_list(self: NDArray<Quantity<kWh>>) -> List
NDArray.to_list(self: NDArray<Quantity<W>>) -> List
NDArray.to_list(self: NDArray<Quantity<kW>>) -> List
NDArray.to_list(self: NDArray<Quantity<Pa>>) -> List
```

Copy elements into a flat mixed-value List in row-major order. Shape is not preserved in the result. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.to_tensor

```text
NDArray.to_tensor(self: NDArray<Float32>) -> Tensor
NDArray.to_tensor(self: NDArray<Float64>) -> Tensor
```

Copy a rank-two array into a detached Tensor preserving its Float32 or Float64 dtype; both matrix dimensions must be positive. The bridge needs no import; Tensor operations require aner.tensor or another numerical module. Integer arrays must call to_float() first. Time O(n); allocated output space O(n).

## NDArray.transpose

```text
NDArray.transpose(self: NDArray<Int8>) -> NDArray<Int8>
NDArray.transpose(self: NDArray<UInt8>) -> NDArray<UInt8>
NDArray.transpose(self: NDArray<Int16>) -> NDArray<Int16>
NDArray.transpose(self: NDArray<UInt16>) -> NDArray<UInt16>
NDArray.transpose(self: NDArray<Int32>) -> NDArray<Int32>
NDArray.transpose(self: NDArray<UInt32>) -> NDArray<UInt32>
NDArray.transpose(self: NDArray<Int64>) -> NDArray<Int64>
NDArray.transpose(self: NDArray<UInt64>) -> NDArray<UInt64>
NDArray.transpose(self: NDArray<Float32>) -> NDArray<Float32>
NDArray.transpose(self: NDArray<Float64>) -> NDArray<Float64>
NDArray.transpose(self: NDArray<Decimal>) -> NDArray<Decimal>
NDArray.transpose(self: NDArray<Bool>) -> NDArray<Bool>
```

Reverse the order of all axes and return a detached contiguous row-major copy; for a rank-two matrix, swap rows and columns. The receiver is unchanged. An active-axis odometer visits every output once. Time O(n + r); auxiliary space O(r), plus allocated output space O(n + r).

```text
NDArray.transpose(self: NDArray<String>) -> NDArray<String>
```

Reverse the order of all axes and return a detached contiguous row-major copy; for a rank-two matrix, swap rows and columns. The receiver is unchanged. An active-axis odometer visits every output once. Time O(n + r); auxiliary space O(r), plus allocated output space O(n + r). Copying String payloads adds O(B) time and space for B copied bytes; get/set add the selected String bytes.

```text
NDArray.transpose(self: NDArray<Quantity<"1">>) -> NDArray<Quantity<"1">>
NDArray.transpose(self: NDArray<Quantity<m>>) -> NDArray<Quantity<m>>
NDArray.transpose(self: NDArray<Quantity<cm>>) -> NDArray<Quantity<cm>>
NDArray.transpose(self: NDArray<Quantity<mm>>) -> NDArray<Quantity<mm>>
NDArray.transpose(self: NDArray<Quantity<km>>) -> NDArray<Quantity<km>>
NDArray.transpose(self: NDArray<Quantity<s>>) -> NDArray<Quantity<s>>
NDArray.transpose(self: NDArray<Quantity<h>>) -> NDArray<Quantity<h>>
NDArray.transpose(self: NDArray<Quantity<"m/s">>) -> NDArray<Quantity<"m/s">>
NDArray.transpose(self: NDArray<Quantity<"km/h">>) -> NDArray<Quantity<"km/h">>
NDArray.transpose(self: NDArray<Quantity<N>>) -> NDArray<Quantity<N>>
NDArray.transpose(self: NDArray<Quantity<"N/m">>) -> NDArray<Quantity<"N/m">>
NDArray.transpose(self: NDArray<Point<degC>>) -> NDArray<Point<degC>>
NDArray.transpose(self: NDArray<Point<K>>) -> NDArray<Point<K>>
NDArray.transpose(self: NDArray<Point<degF>>) -> NDArray<Point<degF>>
NDArray.transpose(self: NDArray<Quantity<delta_degC>>) -> NDArray<Quantity<delta_degC>>
NDArray.transpose(self: NDArray<Quantity<delta_K>>) -> NDArray<Quantity<delta_K>>
NDArray.transpose(self: NDArray<Quantity<delta_degF>>) -> NDArray<Quantity<delta_degF>>
NDArray.transpose(self: NDArray<Quantity<kg>>) -> NDArray<Quantity<kg>>
NDArray.transpose(self: NDArray<Quantity<J>>) -> NDArray<Quantity<J>>
NDArray.transpose(self: NDArray<Quantity<kWh>>) -> NDArray<Quantity<kWh>>
NDArray.transpose(self: NDArray<Quantity<W>>) -> NDArray<Quantity<W>>
NDArray.transpose(self: NDArray<Quantity<kW>>) -> NDArray<Quantity<kW>>
NDArray.transpose(self: NDArray<Quantity<Pa>>) -> NDArray<Quantity<Pa>>
```

Reverse the order of all axes and return a detached contiguous row-major copy; for a rank-two matrix, swap rows and columns. The receiver is unchanged. An active-axis odometer visits every output once. Time O(n + r); auxiliary space O(r), plus allocated output space O(n + r). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.unit

```text
NDArray.unit(self: NDArray<Quantity<"1">>) -> String
NDArray.unit(self: NDArray<Quantity<m>>) -> String
NDArray.unit(self: NDArray<Quantity<cm>>) -> String
NDArray.unit(self: NDArray<Quantity<mm>>) -> String
NDArray.unit(self: NDArray<Quantity<km>>) -> String
NDArray.unit(self: NDArray<Quantity<s>>) -> String
NDArray.unit(self: NDArray<Quantity<h>>) -> String
NDArray.unit(self: NDArray<Quantity<"m/s">>) -> String
NDArray.unit(self: NDArray<Quantity<"km/h">>) -> String
NDArray.unit(self: NDArray<Quantity<N>>) -> String
NDArray.unit(self: NDArray<Quantity<"N/m">>) -> String
NDArray.unit(self: NDArray<Point<degC>>) -> String
NDArray.unit(self: NDArray<Point<K>>) -> String
NDArray.unit(self: NDArray<Point<degF>>) -> String
NDArray.unit(self: NDArray<Quantity<delta_degC>>) -> String
NDArray.unit(self: NDArray<Quantity<delta_K>>) -> String
NDArray.unit(self: NDArray<Quantity<delta_degF>>) -> String
NDArray.unit(self: NDArray<Quantity<kg>>) -> String
NDArray.unit(self: NDArray<Quantity<J>>) -> String
NDArray.unit(self: NDArray<Quantity<kWh>>) -> String
NDArray.unit(self: NDArray<Quantity<W>>) -> String
NDArray.unit(self: NDArray<Quantity<kW>>) -> String
NDArray.unit(self: NDArray<Quantity<Pa>>) -> String
```

Return the exact declared unit code. Time O(1); bounded output space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.values

```text
NDArray.values(self: NDArray<Quantity<"1">>) -> NDArray<Float64>
NDArray.values(self: NDArray<Quantity<m>>) -> NDArray<Float64>
NDArray.values(self: NDArray<Quantity<cm>>) -> NDArray<Float64>
NDArray.values(self: NDArray<Quantity<mm>>) -> NDArray<Float64>
NDArray.values(self: NDArray<Quantity<km>>) -> NDArray<Float64>
NDArray.values(self: NDArray<Quantity<s>>) -> NDArray<Float64>
NDArray.values(self: NDArray<Quantity<h>>) -> NDArray<Float64>
NDArray.values(self: NDArray<Quantity<"m/s">>) -> NDArray<Float64>
NDArray.values(self: NDArray<Quantity<"km/h">>) -> NDArray<Float64>
NDArray.values(self: NDArray<Quantity<N>>) -> NDArray<Float64>
NDArray.values(self: NDArray<Quantity<"N/m">>) -> NDArray<Float64>
NDArray.values(self: NDArray<Point<degC>>) -> NDArray<Float64>
NDArray.values(self: NDArray<Point<K>>) -> NDArray<Float64>
NDArray.values(self: NDArray<Point<degF>>) -> NDArray<Float64>
NDArray.values(self: NDArray<Quantity<delta_degC>>) -> NDArray<Float64>
NDArray.values(self: NDArray<Quantity<delta_K>>) -> NDArray<Float64>
NDArray.values(self: NDArray<Quantity<delta_degF>>) -> NDArray<Float64>
NDArray.values(self: NDArray<Quantity<kg>>) -> NDArray<Float64>
NDArray.values(self: NDArray<Quantity<J>>) -> NDArray<Float64>
NDArray.values(self: NDArray<Quantity<kWh>>) -> NDArray<Float64>
NDArray.values(self: NDArray<Quantity<W>>) -> NDArray<Float64>
NDArray.values(self: NDArray<Quantity<kW>>) -> NDArray<Float64>
NDArray.values(self: NDArray<Quantity<Pa>>) -> NDArray<Float64>
```

Explicitly project detached Float64 magnitudes in the current unit. This returned buffer has no physical unit; retain unit() separately for exported data. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray.variance

```text
NDArray.variance(self: NDArray<Int8>) -> Float64
NDArray.variance(self: NDArray<UInt8>) -> Float64
NDArray.variance(self: NDArray<Int16>) -> Float64
NDArray.variance(self: NDArray<UInt16>) -> Float64
NDArray.variance(self: NDArray<Int32>) -> Float64
NDArray.variance(self: NDArray<UInt32>) -> Float64
NDArray.variance(self: NDArray<Int64>) -> Float64
NDArray.variance(self: NDArray<UInt64>) -> Float64
```

Return population variance across all axes (ddof=0) as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Intermediate Integer arithmetic overflow raises R3001. Float64 reductions and explicit to_float() conversion may round integer values beyond 2^53; elementwise arithmetic never silently promotes the dtype.

```text
NDArray.variance(self: NDArray<Float32>) -> Float64
```

Return population variance across all axes (ddof=0) as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Floating inputs and arithmetic results must be finite; invalid results raise R3001. Sum and matmul accumulate in Float64 and round final results to Float32.

```text
NDArray.variance(self: NDArray<Float64>) -> Float64
```

Return population variance across all axes (ddof=0) as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Floating inputs and arithmetic results must be finite; invalid results raise R3001.

```text
NDArray.variance(self: NDArray<Quantity<"1">>) -> Quantity<"1">
```

Return population variance only when squared dimensions have a registered canonical linear unit; empty arrays fail. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Bool>

```text
NDArray<Bool>(shape: List, fill: Bool) -> NDArray<Bool>
```

Create a fixed-size typed contiguous row-major multidimensional array without an import. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## NDArray<Decimal>

```text
NDArray<Decimal>(shape: List, fill: Decimal) -> NDArray<Decimal>
```

Create a fixed-size typed contiguous row-major multidimensional array without an import. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## NDArray<Float32>

```text
NDArray<Float32>(shape: List, fill: Float32) -> NDArray<Float32>
```

Create a fixed-size typed contiguous row-major multidimensional array without an import. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## NDArray<Float64>

```text
NDArray<Float64>(shape: List, fill: Float64) -> NDArray<Float64>
```

Create a fixed-size typed contiguous row-major multidimensional array without an import. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## NDArray<Int16>

```text
NDArray<Int16>(shape: List, fill: Int16) -> NDArray<Int16>
```

Create a fixed-size typed contiguous row-major multidimensional array without an import. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## NDArray<Int32>

```text
NDArray<Int32>(shape: List, fill: Int32) -> NDArray<Int32>
```

Create a fixed-size typed contiguous row-major multidimensional array without an import. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## NDArray<Int64>

```text
NDArray<Int64>(shape: List, fill: Int64) -> NDArray<Int64>
```

Create a fixed-size typed contiguous row-major multidimensional array without an import. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## NDArray<Int8>

```text
NDArray<Int8>(shape: List, fill: Int8) -> NDArray<Int8>
```

Create a fixed-size typed contiguous row-major multidimensional array without an import. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## NDArray<Point<K>>

```text
NDArray<Point<K>>(shape: List, fill: Point<K>) -> NDArray<Point<K>>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Point<degC>>

```text
NDArray<Point<degC>>(shape: List, fill: Point<degC>) -> NDArray<Point<degC>>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Point<degF>>

```text
NDArray<Point<degF>>(shape: List, fill: Point<degF>) -> NDArray<Point<degF>>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<"1">>

```text
NDArray<Quantity<"1">>(shape: List, fill: Quantity<"1">) -> NDArray<Quantity<"1">>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<"N/m">>

```text
NDArray<Quantity<"N/m">>(shape: List, fill: Quantity<"N/m">) -> NDArray<Quantity<"N/m">>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<"km/h">>

```text
NDArray<Quantity<"km/h">>(shape: List, fill: Quantity<"km/h">) -> NDArray<Quantity<"km/h">>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<"m/s">>

```text
NDArray<Quantity<"m/s">>(shape: List, fill: Quantity<"m/s">) -> NDArray<Quantity<"m/s">>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<J>>

```text
NDArray<Quantity<J>>(shape: List, fill: Quantity<J>) -> NDArray<Quantity<J>>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<N>>

```text
NDArray<Quantity<N>>(shape: List, fill: Quantity<N>) -> NDArray<Quantity<N>>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<Pa>>

```text
NDArray<Quantity<Pa>>(shape: List, fill: Quantity<Pa>) -> NDArray<Quantity<Pa>>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<W>>

```text
NDArray<Quantity<W>>(shape: List, fill: Quantity<W>) -> NDArray<Quantity<W>>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<cm>>

```text
NDArray<Quantity<cm>>(shape: List, fill: Quantity<cm>) -> NDArray<Quantity<cm>>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<delta_K>>

```text
NDArray<Quantity<delta_K>>(shape: List, fill: Quantity<delta_K>) -> NDArray<Quantity<delta_K>>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<delta_degC>>

```text
NDArray<Quantity<delta_degC>>(shape: List, fill: Quantity<delta_degC>) -> NDArray<Quantity<delta_degC>>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<delta_degF>>

```text
NDArray<Quantity<delta_degF>>(shape: List, fill: Quantity<delta_degF>) -> NDArray<Quantity<delta_degF>>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<h>>

```text
NDArray<Quantity<h>>(shape: List, fill: Quantity<h>) -> NDArray<Quantity<h>>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<kW>>

```text
NDArray<Quantity<kW>>(shape: List, fill: Quantity<kW>) -> NDArray<Quantity<kW>>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<kWh>>

```text
NDArray<Quantity<kWh>>(shape: List, fill: Quantity<kWh>) -> NDArray<Quantity<kWh>>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<kg>>

```text
NDArray<Quantity<kg>>(shape: List, fill: Quantity<kg>) -> NDArray<Quantity<kg>>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<km>>

```text
NDArray<Quantity<km>>(shape: List, fill: Quantity<km>) -> NDArray<Quantity<km>>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<m>>

```text
NDArray<Quantity<m>>(shape: List, fill: Quantity<m>) -> NDArray<Quantity<m>>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<mm>>

```text
NDArray<Quantity<mm>>(shape: List, fill: Quantity<mm>) -> NDArray<Quantity<mm>>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<Quantity<s>>

```text
NDArray<Quantity<s>>(shape: List, fill: Quantity<s>) -> NDArray<Quantity<s>>
```

Create a fixed-size typed contiguous row-major multidimensional array with aner.units. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## NDArray<String>

```text
NDArray<String>(shape: List, fill: String) -> NDArray<String>
```

Create a fixed-size typed contiguous row-major multidimensional array without an import. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Copying String payloads adds O(B) time and space for B copied bytes; get/set add the selected String bytes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## NDArray<UInt16>

```text
NDArray<UInt16>(shape: List, fill: UInt16) -> NDArray<UInt16>
```

Create a fixed-size typed contiguous row-major multidimensional array without an import. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## NDArray<UInt32>

```text
NDArray<UInt32>(shape: List, fill: UInt32) -> NDArray<UInt32>
```

Create a fixed-size typed contiguous row-major multidimensional array without an import. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## NDArray<UInt64>

```text
NDArray<UInt64>(shape: List, fill: UInt64) -> NDArray<UInt64>
```

Create a fixed-size typed contiguous row-major multidimensional array without an import. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## NDArray<UInt8>

```text
NDArray<UInt8>(shape: List, fill: UInt8) -> NDArray<UInt8>
```

Create a fixed-size typed contiguous row-major multidimensional array without an import. Shape has 1–8 Int64 axes, each 0–10,000,000, total at most 10,000,000 elements; empty axes are allowed, -1 inference is unavailable. Dtype is explicit; integer conversions preserve exact values or fail; Float64 must be finite. Time O(n + r); allocated space O(n + r), for n elements and r axes. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).
