# DynamicArray in Aner 0.1.3

See the requirements of the selected operation.

## DynamicArray.add

```text
DynamicArray.add(self: DynamicArray<Int8>, other: DynamicArray<Int8>) -> DynamicArray<Int8>
DynamicArray.add(self: DynamicArray<UInt8>, other: DynamicArray<UInt8>) -> DynamicArray<UInt8>
DynamicArray.add(self: DynamicArray<Int16>, other: DynamicArray<Int16>) -> DynamicArray<Int16>
DynamicArray.add(self: DynamicArray<UInt16>, other: DynamicArray<UInt16>) -> DynamicArray<UInt16>
DynamicArray.add(self: DynamicArray<Int32>, other: DynamicArray<Int32>) -> DynamicArray<Int32>
DynamicArray.add(self: DynamicArray<UInt32>, other: DynamicArray<UInt32>) -> DynamicArray<UInt32>
DynamicArray.add(self: DynamicArray<Int64>, other: DynamicArray<Int64>) -> DynamicArray<Int64>
DynamicArray.add(self: DynamicArray<UInt64>, other: DynamicArray<UInt64>) -> DynamicArray<UInt64>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Integer arithmetic overflow raises R3001.

```text
DynamicArray.add(self: DynamicArray<Float32>, other: DynamicArray<Float32>) -> DynamicArray<Float32>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
DynamicArray.add(self: DynamicArray<Float64>, other: DynamicArray<Float64>) -> DynamicArray<Float64>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001.

```text
DynamicArray.add(self: DynamicArray<Decimal>, other: DynamicArray<Decimal>) -> DynamicArray<Decimal>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
DynamicArray.add(self: DynamicArray<Quantity<"1">>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Quantity<m>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Quantity<cm>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Quantity<mm>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Quantity<km>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Quantity<s>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Quantity<h>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Quantity<"m/s">>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Quantity<"km/h">>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Quantity<N>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Quantity<"N/m">>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Point<degC>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Point<K>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Point<degF>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Quantity<delta_degC>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Quantity<delta_K>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Quantity<delta_degF>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Quantity<kg>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Quantity<J>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Quantity<kWh>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Quantity<W>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Quantity<kW>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.add(self: DynamicArray<Quantity<Pa>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
```

Return fresh elementwise physical arithmetic of equal-length buffers; affine point rules and registered derived dimensions determine the result type. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.append

```text
DynamicArray.append(self: DynamicArray<Int8>, value: Int8) -> Unit
DynamicArray.append(self: DynamicArray<UInt8>, value: UInt8) -> Unit
DynamicArray.append(self: DynamicArray<Int16>, value: Int16) -> Unit
DynamicArray.append(self: DynamicArray<UInt16>, value: UInt16) -> Unit
DynamicArray.append(self: DynamicArray<Int32>, value: Int32) -> Unit
DynamicArray.append(self: DynamicArray<UInt32>, value: UInt32) -> Unit
DynamicArray.append(self: DynamicArray<Int64>, value: Int64) -> Unit
DynamicArray.append(self: DynamicArray<UInt64>, value: UInt64) -> Unit
DynamicArray.append(self: DynamicArray<Float32>, value: Float32) -> Unit
DynamicArray.append(self: DynamicArray<Float64>, value: Float64) -> Unit
DynamicArray.append(self: DynamicArray<Decimal>, value: Decimal) -> Unit
DynamicArray.append(self: DynamicArray<Bool>, value: Bool) -> Unit
```

Append one element. When full, capacity doubles (0 → 1), or reaches the required size up to 10,000,000, subject to the shared 64 MiB array-heap budget. No automatic shrink. Time amortized O(1), worst O(n) with growth; auxiliary space O(1), growth space O(n).

```text
DynamicArray.append(self: DynamicArray<String>, value: String) -> Unit
```

Append one element. When full, capacity doubles (0 → 1), or reaches the required size up to 10,000,000, subject to the shared 64 MiB array-heap budget. No automatic shrink. Time amortized O(1), worst O(n) with growth; auxiliary space O(1), growth space O(n). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.append(self: DynamicArray<Quantity<"1">>, value: Quantity<"1">) -> Unit
DynamicArray.append(self: DynamicArray<Quantity<m>>, value: Quantity<m>) -> Unit
DynamicArray.append(self: DynamicArray<Quantity<cm>>, value: Quantity<cm>) -> Unit
DynamicArray.append(self: DynamicArray<Quantity<mm>>, value: Quantity<mm>) -> Unit
DynamicArray.append(self: DynamicArray<Quantity<km>>, value: Quantity<km>) -> Unit
DynamicArray.append(self: DynamicArray<Quantity<s>>, value: Quantity<s>) -> Unit
DynamicArray.append(self: DynamicArray<Quantity<h>>, value: Quantity<h>) -> Unit
DynamicArray.append(self: DynamicArray<Quantity<"m/s">>, value: Quantity<"m/s">) -> Unit
DynamicArray.append(self: DynamicArray<Quantity<"km/h">>, value: Quantity<"km/h">) -> Unit
DynamicArray.append(self: DynamicArray<Quantity<N>>, value: Quantity<N>) -> Unit
DynamicArray.append(self: DynamicArray<Quantity<"N/m">>, value: Quantity<"N/m">) -> Unit
DynamicArray.append(self: DynamicArray<Point<degC>>, value: Point<degC>) -> Unit
DynamicArray.append(self: DynamicArray<Point<K>>, value: Point<K>) -> Unit
DynamicArray.append(self: DynamicArray<Point<degF>>, value: Point<degF>) -> Unit
DynamicArray.append(self: DynamicArray<Quantity<delta_degC>>, value: Quantity<delta_degC>) -> Unit
DynamicArray.append(self: DynamicArray<Quantity<delta_K>>, value: Quantity<delta_K>) -> Unit
DynamicArray.append(self: DynamicArray<Quantity<delta_degF>>, value: Quantity<delta_degF>) -> Unit
DynamicArray.append(self: DynamicArray<Quantity<kg>>, value: Quantity<kg>) -> Unit
DynamicArray.append(self: DynamicArray<Quantity<J>>, value: Quantity<J>) -> Unit
DynamicArray.append(self: DynamicArray<Quantity<kWh>>, value: Quantity<kWh>) -> Unit
DynamicArray.append(self: DynamicArray<Quantity<W>>, value: Quantity<W>) -> Unit
DynamicArray.append(self: DynamicArray<Quantity<kW>>, value: Quantity<kW>) -> Unit
DynamicArray.append(self: DynamicArray<Quantity<Pa>>, value: Quantity<Pa>) -> Unit
```

Append one element. When full, capacity doubles (0 → 1), or reaches the required size up to 10,000,000, subject to the shared 64 MiB array-heap budget. No automatic shrink. Time amortized O(1), worst O(n) with growth; auxiliary space O(1), growth space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.argmax

```text
DynamicArray.argmax(self: DynamicArray<Int8>) -> Int64
DynamicArray.argmax(self: DynamicArray<UInt8>) -> Int64
DynamicArray.argmax(self: DynamicArray<Int16>) -> Int64
DynamicArray.argmax(self: DynamicArray<UInt16>) -> Int64
DynamicArray.argmax(self: DynamicArray<Int32>) -> Int64
DynamicArray.argmax(self: DynamicArray<UInt32>) -> Int64
DynamicArray.argmax(self: DynamicArray<Int64>) -> Int64
DynamicArray.argmax(self: DynamicArray<UInt64>) -> Int64
```

Return the first index of the largest element; empty arrays raise R3001. Time O(n); auxiliary space O(1).

```text
DynamicArray.argmax(self: DynamicArray<Float32>) -> Int64
```

Return the first index of the largest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
DynamicArray.argmax(self: DynamicArray<Float64>) -> Int64
```

Return the first index of the largest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001.

```text
DynamicArray.argmax(self: DynamicArray<Decimal>) -> Int64
```

Return the first index of the largest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
DynamicArray.argmax(self: DynamicArray<Quantity<"1">>) -> Int64
DynamicArray.argmax(self: DynamicArray<Quantity<m>>) -> Int64
DynamicArray.argmax(self: DynamicArray<Quantity<cm>>) -> Int64
DynamicArray.argmax(self: DynamicArray<Quantity<mm>>) -> Int64
DynamicArray.argmax(self: DynamicArray<Quantity<km>>) -> Int64
DynamicArray.argmax(self: DynamicArray<Quantity<s>>) -> Int64
DynamicArray.argmax(self: DynamicArray<Quantity<h>>) -> Int64
DynamicArray.argmax(self: DynamicArray<Quantity<"m/s">>) -> Int64
DynamicArray.argmax(self: DynamicArray<Quantity<"km/h">>) -> Int64
DynamicArray.argmax(self: DynamicArray<Quantity<N>>) -> Int64
DynamicArray.argmax(self: DynamicArray<Quantity<"N/m">>) -> Int64
DynamicArray.argmax(self: DynamicArray<Point<degC>>) -> Int64
DynamicArray.argmax(self: DynamicArray<Point<K>>) -> Int64
DynamicArray.argmax(self: DynamicArray<Point<degF>>) -> Int64
DynamicArray.argmax(self: DynamicArray<Quantity<delta_degC>>) -> Int64
DynamicArray.argmax(self: DynamicArray<Quantity<delta_K>>) -> Int64
DynamicArray.argmax(self: DynamicArray<Quantity<delta_degF>>) -> Int64
DynamicArray.argmax(self: DynamicArray<Quantity<kg>>) -> Int64
DynamicArray.argmax(self: DynamicArray<Quantity<J>>) -> Int64
DynamicArray.argmax(self: DynamicArray<Quantity<kWh>>) -> Int64
DynamicArray.argmax(self: DynamicArray<Quantity<W>>) -> Int64
DynamicArray.argmax(self: DynamicArray<Quantity<kW>>) -> Int64
DynamicArray.argmax(self: DynamicArray<Quantity<Pa>>) -> Int64
```

Return the first index of the maximum; empty arrays fail. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.argmin

```text
DynamicArray.argmin(self: DynamicArray<Int8>) -> Int64
DynamicArray.argmin(self: DynamicArray<UInt8>) -> Int64
DynamicArray.argmin(self: DynamicArray<Int16>) -> Int64
DynamicArray.argmin(self: DynamicArray<UInt16>) -> Int64
DynamicArray.argmin(self: DynamicArray<Int32>) -> Int64
DynamicArray.argmin(self: DynamicArray<UInt32>) -> Int64
DynamicArray.argmin(self: DynamicArray<Int64>) -> Int64
DynamicArray.argmin(self: DynamicArray<UInt64>) -> Int64
```

Return the first index of the smallest element; empty arrays raise R3001. Time O(n); auxiliary space O(1).

```text
DynamicArray.argmin(self: DynamicArray<Float32>) -> Int64
```

Return the first index of the smallest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
DynamicArray.argmin(self: DynamicArray<Float64>) -> Int64
```

Return the first index of the smallest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001.

```text
DynamicArray.argmin(self: DynamicArray<Decimal>) -> Int64
```

Return the first index of the smallest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
DynamicArray.argmin(self: DynamicArray<Quantity<"1">>) -> Int64
DynamicArray.argmin(self: DynamicArray<Quantity<m>>) -> Int64
DynamicArray.argmin(self: DynamicArray<Quantity<cm>>) -> Int64
DynamicArray.argmin(self: DynamicArray<Quantity<mm>>) -> Int64
DynamicArray.argmin(self: DynamicArray<Quantity<km>>) -> Int64
DynamicArray.argmin(self: DynamicArray<Quantity<s>>) -> Int64
DynamicArray.argmin(self: DynamicArray<Quantity<h>>) -> Int64
DynamicArray.argmin(self: DynamicArray<Quantity<"m/s">>) -> Int64
DynamicArray.argmin(self: DynamicArray<Quantity<"km/h">>) -> Int64
DynamicArray.argmin(self: DynamicArray<Quantity<N>>) -> Int64
DynamicArray.argmin(self: DynamicArray<Quantity<"N/m">>) -> Int64
DynamicArray.argmin(self: DynamicArray<Point<degC>>) -> Int64
DynamicArray.argmin(self: DynamicArray<Point<K>>) -> Int64
DynamicArray.argmin(self: DynamicArray<Point<degF>>) -> Int64
DynamicArray.argmin(self: DynamicArray<Quantity<delta_degC>>) -> Int64
DynamicArray.argmin(self: DynamicArray<Quantity<delta_K>>) -> Int64
DynamicArray.argmin(self: DynamicArray<Quantity<delta_degF>>) -> Int64
DynamicArray.argmin(self: DynamicArray<Quantity<kg>>) -> Int64
DynamicArray.argmin(self: DynamicArray<Quantity<J>>) -> Int64
DynamicArray.argmin(self: DynamicArray<Quantity<kWh>>) -> Int64
DynamicArray.argmin(self: DynamicArray<Quantity<W>>) -> Int64
DynamicArray.argmin(self: DynamicArray<Quantity<kW>>) -> Int64
DynamicArray.argmin(self: DynamicArray<Quantity<Pa>>) -> Int64
```

Return the first index of the minimum; empty arrays fail. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.astype

```text
DynamicArray.astype(self: DynamicArray<Int8>, dtype: String) -> DynamicArray<dtype>
DynamicArray.astype(self: DynamicArray<UInt8>, dtype: String) -> DynamicArray<dtype>
DynamicArray.astype(self: DynamicArray<Int16>, dtype: String) -> DynamicArray<dtype>
DynamicArray.astype(self: DynamicArray<UInt16>, dtype: String) -> DynamicArray<dtype>
DynamicArray.astype(self: DynamicArray<Int32>, dtype: String) -> DynamicArray<dtype>
DynamicArray.astype(self: DynamicArray<UInt32>, dtype: String) -> DynamicArray<dtype>
DynamicArray.astype(self: DynamicArray<Int64>, dtype: String) -> DynamicArray<dtype>
DynamicArray.astype(self: DynamicArray<UInt64>, dtype: String) -> DynamicArray<dtype>
DynamicArray.astype(self: DynamicArray<Float32>, dtype: String) -> DynamicArray<dtype>
DynamicArray.astype(self: DynamicArray<Float64>, dtype: String) -> DynamicArray<dtype>
```

Explicitly copy to literal Float32/Float64, or from concrete integer elements to Decimal exactly. Binary float to Decimal is unsupported. Rounding and underflow are permitted; nonfinite or out-of-range buffer values fail before publication. Time O(n); result space O(n).

```text
DynamicArray.astype(self: DynamicArray<Decimal>, dtype: String) -> DynamicArray<dtype>
```

Explicitly copy to literal Decimal or Float64 dtype. Decimal copies preserve exact values; Float32 conversion is unsupported. Rounding and underflow are permitted; nonfinite or out-of-range buffer values fail before publication. Time O(n); result space O(n).

## DynamicArray.capacity

```text
DynamicArray.capacity(self: DynamicArray<Int8>) -> Int64
DynamicArray.capacity(self: DynamicArray<UInt8>) -> Int64
DynamicArray.capacity(self: DynamicArray<Int16>) -> Int64
DynamicArray.capacity(self: DynamicArray<UInt16>) -> Int64
DynamicArray.capacity(self: DynamicArray<Int32>) -> Int64
DynamicArray.capacity(self: DynamicArray<UInt32>) -> Int64
DynamicArray.capacity(self: DynamicArray<Int64>) -> Int64
DynamicArray.capacity(self: DynamicArray<UInt64>) -> Int64
DynamicArray.capacity(self: DynamicArray<Float32>) -> Int64
DynamicArray.capacity(self: DynamicArray<Float64>) -> Int64
DynamicArray.capacity(self: DynamicArray<Decimal>) -> Int64
DynamicArray.capacity(self: DynamicArray<Bool>) -> Int64
```

Return reserved element capacity; fixed arrays have capacity equal to length. Time O(1); auxiliary space O(1).

```text
DynamicArray.capacity(self: DynamicArray<String>) -> Int64
```

Return reserved element capacity; fixed arrays have capacity equal to length. Time O(1); auxiliary space O(1). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.capacity(self: DynamicArray<Quantity<"1">>) -> Int64
DynamicArray.capacity(self: DynamicArray<Quantity<m>>) -> Int64
DynamicArray.capacity(self: DynamicArray<Quantity<cm>>) -> Int64
DynamicArray.capacity(self: DynamicArray<Quantity<mm>>) -> Int64
DynamicArray.capacity(self: DynamicArray<Quantity<km>>) -> Int64
DynamicArray.capacity(self: DynamicArray<Quantity<s>>) -> Int64
DynamicArray.capacity(self: DynamicArray<Quantity<h>>) -> Int64
DynamicArray.capacity(self: DynamicArray<Quantity<"m/s">>) -> Int64
DynamicArray.capacity(self: DynamicArray<Quantity<"km/h">>) -> Int64
DynamicArray.capacity(self: DynamicArray<Quantity<N>>) -> Int64
DynamicArray.capacity(self: DynamicArray<Quantity<"N/m">>) -> Int64
DynamicArray.capacity(self: DynamicArray<Point<degC>>) -> Int64
DynamicArray.capacity(self: DynamicArray<Point<K>>) -> Int64
DynamicArray.capacity(self: DynamicArray<Point<degF>>) -> Int64
DynamicArray.capacity(self: DynamicArray<Quantity<delta_degC>>) -> Int64
DynamicArray.capacity(self: DynamicArray<Quantity<delta_K>>) -> Int64
DynamicArray.capacity(self: DynamicArray<Quantity<delta_degF>>) -> Int64
DynamicArray.capacity(self: DynamicArray<Quantity<kg>>) -> Int64
DynamicArray.capacity(self: DynamicArray<Quantity<J>>) -> Int64
DynamicArray.capacity(self: DynamicArray<Quantity<kWh>>) -> Int64
DynamicArray.capacity(self: DynamicArray<Quantity<W>>) -> Int64
DynamicArray.capacity(self: DynamicArray<Quantity<kW>>) -> Int64
DynamicArray.capacity(self: DynamicArray<Quantity<Pa>>) -> Int64
```

Return reserved element capacity; fixed arrays have capacity equal to length. Time O(1); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.clear

```text
DynamicArray.clear(self: DynamicArray<Int8>) -> Unit
DynamicArray.clear(self: DynamicArray<UInt8>) -> Unit
DynamicArray.clear(self: DynamicArray<Int16>) -> Unit
DynamicArray.clear(self: DynamicArray<UInt16>) -> Unit
DynamicArray.clear(self: DynamicArray<Int32>) -> Unit
DynamicArray.clear(self: DynamicArray<UInt32>) -> Unit
DynamicArray.clear(self: DynamicArray<Int64>) -> Unit
DynamicArray.clear(self: DynamicArray<UInt64>) -> Unit
DynamicArray.clear(self: DynamicArray<Float32>) -> Unit
DynamicArray.clear(self: DynamicArray<Float64>) -> Unit
DynamicArray.clear(self: DynamicArray<Decimal>) -> Unit
DynamicArray.clear(self: DynamicArray<Bool>) -> Unit
```

Remove all elements while retaining capacity. Time O(n); auxiliary space O(1). String destruction adds its payload release cost.

```text
DynamicArray.clear(self: DynamicArray<String>) -> Unit
```

Remove all elements while retaining capacity. Time O(n); auxiliary space O(1). String destruction adds its payload release cost. Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.clear(self: DynamicArray<Quantity<"1">>) -> Unit
DynamicArray.clear(self: DynamicArray<Quantity<m>>) -> Unit
DynamicArray.clear(self: DynamicArray<Quantity<cm>>) -> Unit
DynamicArray.clear(self: DynamicArray<Quantity<mm>>) -> Unit
DynamicArray.clear(self: DynamicArray<Quantity<km>>) -> Unit
DynamicArray.clear(self: DynamicArray<Quantity<s>>) -> Unit
DynamicArray.clear(self: DynamicArray<Quantity<h>>) -> Unit
DynamicArray.clear(self: DynamicArray<Quantity<"m/s">>) -> Unit
DynamicArray.clear(self: DynamicArray<Quantity<"km/h">>) -> Unit
DynamicArray.clear(self: DynamicArray<Quantity<N>>) -> Unit
DynamicArray.clear(self: DynamicArray<Quantity<"N/m">>) -> Unit
DynamicArray.clear(self: DynamicArray<Point<degC>>) -> Unit
DynamicArray.clear(self: DynamicArray<Point<K>>) -> Unit
DynamicArray.clear(self: DynamicArray<Point<degF>>) -> Unit
DynamicArray.clear(self: DynamicArray<Quantity<delta_degC>>) -> Unit
DynamicArray.clear(self: DynamicArray<Quantity<delta_K>>) -> Unit
DynamicArray.clear(self: DynamicArray<Quantity<delta_degF>>) -> Unit
DynamicArray.clear(self: DynamicArray<Quantity<kg>>) -> Unit
DynamicArray.clear(self: DynamicArray<Quantity<J>>) -> Unit
DynamicArray.clear(self: DynamicArray<Quantity<kWh>>) -> Unit
DynamicArray.clear(self: DynamicArray<Quantity<W>>) -> Unit
DynamicArray.clear(self: DynamicArray<Quantity<kW>>) -> Unit
DynamicArray.clear(self: DynamicArray<Quantity<Pa>>) -> Unit
```

Remove all elements while retaining capacity. Time O(n); auxiliary space O(1). String destruction adds its payload release cost. Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.contains

```text
DynamicArray.contains(self: DynamicArray<Int8>, value: Int8) -> Bool
DynamicArray.contains(self: DynamicArray<UInt8>, value: UInt8) -> Bool
DynamicArray.contains(self: DynamicArray<Int16>, value: Int16) -> Bool
DynamicArray.contains(self: DynamicArray<UInt16>, value: UInt16) -> Bool
DynamicArray.contains(self: DynamicArray<Int32>, value: Int32) -> Bool
DynamicArray.contains(self: DynamicArray<UInt32>, value: UInt32) -> Bool
DynamicArray.contains(self: DynamicArray<Int64>, value: Int64) -> Bool
DynamicArray.contains(self: DynamicArray<UInt64>, value: UInt64) -> Bool
DynamicArray.contains(self: DynamicArray<Float32>, value: Float32) -> Bool
DynamicArray.contains(self: DynamicArray<Float64>, value: Float64) -> Bool
DynamicArray.contains(self: DynamicArray<Decimal>, value: Decimal) -> Bool
DynamicArray.contains(self: DynamicArray<Bool>, value: Bool) -> Bool
```

Test membership using binary search when sorted, otherwise a linear scan. Time O(log n) comparisons when sorted, O(n) when unsorted; auxiliary space O(1).

```text
DynamicArray.contains(self: DynamicArray<String>, value: String) -> Bool
```

Test membership using binary search when sorted, otherwise a linear scan. Time O(log n) comparisons when sorted, O(n) when unsorted; auxiliary space O(1). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.contains(self: DynamicArray<Quantity<"1">>, value: Quantity<"1">) -> Bool
DynamicArray.contains(self: DynamicArray<Quantity<m>>, value: Quantity<m>) -> Bool
DynamicArray.contains(self: DynamicArray<Quantity<cm>>, value: Quantity<cm>) -> Bool
DynamicArray.contains(self: DynamicArray<Quantity<mm>>, value: Quantity<mm>) -> Bool
DynamicArray.contains(self: DynamicArray<Quantity<km>>, value: Quantity<km>) -> Bool
DynamicArray.contains(self: DynamicArray<Quantity<s>>, value: Quantity<s>) -> Bool
DynamicArray.contains(self: DynamicArray<Quantity<h>>, value: Quantity<h>) -> Bool
DynamicArray.contains(self: DynamicArray<Quantity<"m/s">>, value: Quantity<"m/s">) -> Bool
DynamicArray.contains(self: DynamicArray<Quantity<"km/h">>, value: Quantity<"km/h">) -> Bool
DynamicArray.contains(self: DynamicArray<Quantity<N>>, value: Quantity<N>) -> Bool
DynamicArray.contains(self: DynamicArray<Quantity<"N/m">>, value: Quantity<"N/m">) -> Bool
DynamicArray.contains(self: DynamicArray<Point<degC>>, value: Point<degC>) -> Bool
DynamicArray.contains(self: DynamicArray<Point<K>>, value: Point<K>) -> Bool
DynamicArray.contains(self: DynamicArray<Point<degF>>, value: Point<degF>) -> Bool
DynamicArray.contains(self: DynamicArray<Quantity<delta_degC>>, value: Quantity<delta_degC>) -> Bool
DynamicArray.contains(self: DynamicArray<Quantity<delta_K>>, value: Quantity<delta_K>) -> Bool
DynamicArray.contains(self: DynamicArray<Quantity<delta_degF>>, value: Quantity<delta_degF>) -> Bool
DynamicArray.contains(self: DynamicArray<Quantity<kg>>, value: Quantity<kg>) -> Bool
DynamicArray.contains(self: DynamicArray<Quantity<J>>, value: Quantity<J>) -> Bool
DynamicArray.contains(self: DynamicArray<Quantity<kWh>>, value: Quantity<kWh>) -> Bool
DynamicArray.contains(self: DynamicArray<Quantity<W>>, value: Quantity<W>) -> Bool
DynamicArray.contains(self: DynamicArray<Quantity<kW>>, value: Quantity<kW>) -> Bool
DynamicArray.contains(self: DynamicArray<Quantity<Pa>>, value: Quantity<Pa>) -> Bool
```

Test membership using binary search when sorted, otherwise a linear scan. Time O(log n) comparisons when sorted, O(n) when unsorted; auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.copy

```text
DynamicArray.copy(self: DynamicArray<Int8>) -> DynamicArray<Int8>
DynamicArray.copy(self: DynamicArray<UInt8>) -> DynamicArray<UInt8>
DynamicArray.copy(self: DynamicArray<Int16>) -> DynamicArray<Int16>
DynamicArray.copy(self: DynamicArray<UInt16>) -> DynamicArray<UInt16>
DynamicArray.copy(self: DynamicArray<Int32>) -> DynamicArray<Int32>
DynamicArray.copy(self: DynamicArray<UInt32>) -> DynamicArray<UInt32>
DynamicArray.copy(self: DynamicArray<Int64>) -> DynamicArray<Int64>
DynamicArray.copy(self: DynamicArray<UInt64>) -> DynamicArray<UInt64>
DynamicArray.copy(self: DynamicArray<Float32>) -> DynamicArray<Float32>
DynamicArray.copy(self: DynamicArray<Float64>) -> DynamicArray<Float64>
DynamicArray.copy(self: DynamicArray<Decimal>) -> DynamicArray<Decimal>
DynamicArray.copy(self: DynamicArray<Bool>) -> DynamicArray<Bool>
```

Return an independent same-kind, same-dtype copy retaining capacity c. Time O(c); allocated output space O(c).

```text
DynamicArray.copy(self: DynamicArray<String>) -> DynamicArray<String>
```

Return an independent same-kind, same-dtype copy retaining capacity c. Time O(c); allocated output space O(c). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.copy(self: DynamicArray<Quantity<"1">>) -> DynamicArray<Quantity<"1">>
DynamicArray.copy(self: DynamicArray<Quantity<m>>) -> DynamicArray<Quantity<m>>
DynamicArray.copy(self: DynamicArray<Quantity<cm>>) -> DynamicArray<Quantity<cm>>
DynamicArray.copy(self: DynamicArray<Quantity<mm>>) -> DynamicArray<Quantity<mm>>
DynamicArray.copy(self: DynamicArray<Quantity<km>>) -> DynamicArray<Quantity<km>>
DynamicArray.copy(self: DynamicArray<Quantity<s>>) -> DynamicArray<Quantity<s>>
DynamicArray.copy(self: DynamicArray<Quantity<h>>) -> DynamicArray<Quantity<h>>
DynamicArray.copy(self: DynamicArray<Quantity<"m/s">>) -> DynamicArray<Quantity<"m/s">>
DynamicArray.copy(self: DynamicArray<Quantity<"km/h">>) -> DynamicArray<Quantity<"km/h">>
DynamicArray.copy(self: DynamicArray<Quantity<N>>) -> DynamicArray<Quantity<N>>
DynamicArray.copy(self: DynamicArray<Quantity<"N/m">>) -> DynamicArray<Quantity<"N/m">>
DynamicArray.copy(self: DynamicArray<Point<degC>>) -> DynamicArray<Point<degC>>
DynamicArray.copy(self: DynamicArray<Point<K>>) -> DynamicArray<Point<K>>
DynamicArray.copy(self: DynamicArray<Point<degF>>) -> DynamicArray<Point<degF>>
DynamicArray.copy(self: DynamicArray<Quantity<delta_degC>>) -> DynamicArray<Quantity<delta_degC>>
DynamicArray.copy(self: DynamicArray<Quantity<delta_K>>) -> DynamicArray<Quantity<delta_K>>
DynamicArray.copy(self: DynamicArray<Quantity<delta_degF>>) -> DynamicArray<Quantity<delta_degF>>
DynamicArray.copy(self: DynamicArray<Quantity<kg>>) -> DynamicArray<Quantity<kg>>
DynamicArray.copy(self: DynamicArray<Quantity<J>>) -> DynamicArray<Quantity<J>>
DynamicArray.copy(self: DynamicArray<Quantity<kWh>>) -> DynamicArray<Quantity<kWh>>
DynamicArray.copy(self: DynamicArray<Quantity<W>>) -> DynamicArray<Quantity<W>>
DynamicArray.copy(self: DynamicArray<Quantity<kW>>) -> DynamicArray<Quantity<kW>>
DynamicArray.copy(self: DynamicArray<Quantity<Pa>>) -> DynamicArray<Quantity<Pa>>
```

Return an independent same-kind, same-dtype copy retaining capacity c. Time O(c); allocated output space O(c). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.cumsum

```text
DynamicArray.cumsum(self: DynamicArray<Int8>) -> DynamicArray<Int8>
DynamicArray.cumsum(self: DynamicArray<UInt8>) -> DynamicArray<UInt8>
DynamicArray.cumsum(self: DynamicArray<Int16>) -> DynamicArray<Int16>
DynamicArray.cumsum(self: DynamicArray<UInt16>) -> DynamicArray<UInt16>
DynamicArray.cumsum(self: DynamicArray<Int32>) -> DynamicArray<Int32>
DynamicArray.cumsum(self: DynamicArray<UInt32>) -> DynamicArray<UInt32>
DynamicArray.cumsum(self: DynamicArray<Int64>) -> DynamicArray<Int64>
DynamicArray.cumsum(self: DynamicArray<UInt64>) -> DynamicArray<UInt64>
```

Return a new typed array of inclusive cumulative sums. The receiver is unchanged; empty arrays succeed. Time O(n); allocated output space O(n). Integer arithmetic overflow raises R3001.

```text
DynamicArray.cumsum(self: DynamicArray<Float32>) -> DynamicArray<Float32>
```

Return a new typed array of inclusive cumulative sums. The receiver is unchanged; empty arrays succeed. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
DynamicArray.cumsum(self: DynamicArray<Float64>) -> DynamicArray<Float64>
```

Return a new typed array of inclusive cumulative sums. The receiver is unchanged; empty arrays succeed. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001.

```text
DynamicArray.cumsum(self: DynamicArray<Decimal>) -> DynamicArray<Decimal>
```

Return a new typed array of inclusive cumulative sums. The receiver is unchanged; empty arrays succeed. Time O(n); allocated output space O(n). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
DynamicArray.cumsum(self: DynamicArray<Quantity<"1">>) -> DynamicArray<Quantity<"1">>
DynamicArray.cumsum(self: DynamicArray<Quantity<m>>) -> DynamicArray<Quantity<m>>
DynamicArray.cumsum(self: DynamicArray<Quantity<cm>>) -> DynamicArray<Quantity<cm>>
DynamicArray.cumsum(self: DynamicArray<Quantity<mm>>) -> DynamicArray<Quantity<mm>>
DynamicArray.cumsum(self: DynamicArray<Quantity<km>>) -> DynamicArray<Quantity<km>>
DynamicArray.cumsum(self: DynamicArray<Quantity<s>>) -> DynamicArray<Quantity<s>>
DynamicArray.cumsum(self: DynamicArray<Quantity<h>>) -> DynamicArray<Quantity<h>>
DynamicArray.cumsum(self: DynamicArray<Quantity<"m/s">>) -> DynamicArray<Quantity<"m/s">>
DynamicArray.cumsum(self: DynamicArray<Quantity<"km/h">>) -> DynamicArray<Quantity<"km/h">>
DynamicArray.cumsum(self: DynamicArray<Quantity<N>>) -> DynamicArray<Quantity<N>>
DynamicArray.cumsum(self: DynamicArray<Quantity<"N/m">>) -> DynamicArray<Quantity<"N/m">>
DynamicArray.cumsum(self: DynamicArray<Quantity<delta_degC>>) -> DynamicArray<Quantity<delta_degC>>
DynamicArray.cumsum(self: DynamicArray<Quantity<delta_K>>) -> DynamicArray<Quantity<delta_K>>
DynamicArray.cumsum(self: DynamicArray<Quantity<delta_degF>>) -> DynamicArray<Quantity<delta_degF>>
DynamicArray.cumsum(self: DynamicArray<Quantity<kg>>) -> DynamicArray<Quantity<kg>>
DynamicArray.cumsum(self: DynamicArray<Quantity<J>>) -> DynamicArray<Quantity<J>>
DynamicArray.cumsum(self: DynamicArray<Quantity<kWh>>) -> DynamicArray<Quantity<kWh>>
DynamicArray.cumsum(self: DynamicArray<Quantity<W>>) -> DynamicArray<Quantity<W>>
DynamicArray.cumsum(self: DynamicArray<Quantity<kW>>) -> DynamicArray<Quantity<kW>>
DynamicArray.cumsum(self: DynamicArray<Quantity<Pa>>) -> DynamicArray<Quantity<Pa>>
```

Return an independent same-unit cumulative quantity sum. Point and NDArray cumulative sums are unavailable. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.div

```text
DynamicArray.div(self: DynamicArray<Float32>, other: DynamicArray<Float32>) -> DynamicArray<Float32>
```

Return a new array of elementwise quotients; zero divisors fail. Inputs are unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
DynamicArray.div(self: DynamicArray<Float64>, other: DynamicArray<Float64>) -> DynamicArray<Float64>
```

Return a new array of elementwise quotients; zero divisors fail. Inputs are unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001.

```text
DynamicArray.div(self: DynamicArray<Decimal>, other: DynamicArray<Decimal>) -> DynamicArray<Decimal>
```

Return a new array of elementwise quotients; zero divisors fail. Inputs are unchanged. Time O(n); allocated output space O(n). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
DynamicArray.div(self: DynamicArray<Quantity<"1">>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.div(self: DynamicArray<Quantity<m>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.div(self: DynamicArray<Quantity<cm>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.div(self: DynamicArray<Quantity<mm>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.div(self: DynamicArray<Quantity<km>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.div(self: DynamicArray<Quantity<s>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.div(self: DynamicArray<Quantity<h>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.div(self: DynamicArray<Quantity<"m/s">>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.div(self: DynamicArray<Quantity<"km/h">>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.div(self: DynamicArray<Quantity<N>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.div(self: DynamicArray<Quantity<"N/m">>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.div(self: DynamicArray<Quantity<delta_degC>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.div(self: DynamicArray<Quantity<delta_K>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.div(self: DynamicArray<Quantity<delta_degF>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.div(self: DynamicArray<Quantity<kg>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.div(self: DynamicArray<Quantity<J>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.div(self: DynamicArray<Quantity<kWh>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.div(self: DynamicArray<Quantity<W>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.div(self: DynamicArray<Quantity<kW>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.div(self: DynamicArray<Quantity<Pa>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
```

Return fresh elementwise physical arithmetic of equal-length buffers; affine point rules and registered derived dimensions determine the result type. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.dot

```text
DynamicArray.dot(self: DynamicArray<Int8>, other: DynamicArray<Int8>) -> Int8
DynamicArray.dot(self: DynamicArray<UInt8>, other: DynamicArray<UInt8>) -> UInt8
DynamicArray.dot(self: DynamicArray<Int16>, other: DynamicArray<Int16>) -> Int16
DynamicArray.dot(self: DynamicArray<UInt16>, other: DynamicArray<UInt16>) -> UInt16
DynamicArray.dot(self: DynamicArray<Int32>, other: DynamicArray<Int32>) -> Int32
DynamicArray.dot(self: DynamicArray<UInt32>, other: DynamicArray<UInt32>) -> UInt32
DynamicArray.dot(self: DynamicArray<Int64>, other: DynamicArray<Int64>) -> Int64
DynamicArray.dot(self: DynamicArray<UInt64>, other: DynamicArray<UInt64>) -> UInt64
```

Return the scalar dot product of matching arrays; empty arrays return zero. Time O(n); auxiliary space O(1). Integer arithmetic overflow raises R3001.

```text
DynamicArray.dot(self: DynamicArray<Float32>, other: DynamicArray<Float32>) -> Float32
```

Return the scalar dot product of matching arrays; empty arrays return zero. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
DynamicArray.dot(self: DynamicArray<Float64>, other: DynamicArray<Float64>) -> Float64
```

Return the scalar dot product of matching arrays; empty arrays return zero. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001.

```text
DynamicArray.dot(self: DynamicArray<Decimal>, other: DynamicArray<Decimal>) -> Decimal
```

Return the scalar dot product of matching arrays; empty arrays return zero. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
DynamicArray.dot(self: DynamicArray<Quantity<"1">>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
DynamicArray.dot(self: DynamicArray<Quantity<m>>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
DynamicArray.dot(self: DynamicArray<Quantity<cm>>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
DynamicArray.dot(self: DynamicArray<Quantity<mm>>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
DynamicArray.dot(self: DynamicArray<Quantity<km>>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
DynamicArray.dot(self: DynamicArray<Quantity<s>>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
DynamicArray.dot(self: DynamicArray<Quantity<h>>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
DynamicArray.dot(self: DynamicArray<Quantity<"m/s">>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
DynamicArray.dot(self: DynamicArray<Quantity<"km/h">>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
DynamicArray.dot(self: DynamicArray<Quantity<N>>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
DynamicArray.dot(self: DynamicArray<Quantity<"N/m">>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
DynamicArray.dot(self: DynamicArray<Quantity<delta_degC>>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
DynamicArray.dot(self: DynamicArray<Quantity<delta_K>>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
DynamicArray.dot(self: DynamicArray<Quantity<delta_degF>>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
DynamicArray.dot(self: DynamicArray<Quantity<kg>>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
DynamicArray.dot(self: DynamicArray<Quantity<J>>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
DynamicArray.dot(self: DynamicArray<Quantity<kWh>>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
DynamicArray.dot(self: DynamicArray<Quantity<W>>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
DynamicArray.dot(self: DynamicArray<Quantity<kW>>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
DynamicArray.dot(self: DynamicArray<Quantity<Pa>>, other: DynamicArray<Quantity<unit>>) -> Quantity<product>
```

Return a dot product of equal-length quantity buffers in a registered canonical product unit. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.fill

```text
DynamicArray.fill(self: DynamicArray<Int8>, value: Int8) -> Unit
DynamicArray.fill(self: DynamicArray<UInt8>, value: UInt8) -> Unit
DynamicArray.fill(self: DynamicArray<Int16>, value: Int16) -> Unit
DynamicArray.fill(self: DynamicArray<UInt16>, value: UInt16) -> Unit
DynamicArray.fill(self: DynamicArray<Int32>, value: Int32) -> Unit
DynamicArray.fill(self: DynamicArray<UInt32>, value: UInt32) -> Unit
DynamicArray.fill(self: DynamicArray<Int64>, value: Int64) -> Unit
DynamicArray.fill(self: DynamicArray<UInt64>, value: UInt64) -> Unit
DynamicArray.fill(self: DynamicArray<Float32>, value: Float32) -> Unit
DynamicArray.fill(self: DynamicArray<Float64>, value: Float64) -> Unit
DynamicArray.fill(self: DynamicArray<Decimal>, value: Decimal) -> Unit
DynamicArray.fill(self: DynamicArray<Bool>, value: Bool) -> Unit
```

Replace every existing element without changing length/capacity. The result is sorted. Time O(n); auxiliary space O(1).

```text
DynamicArray.fill(self: DynamicArray<String>, value: String) -> Unit
```

Replace every existing element without changing length/capacity. Prepare a complete replacement buffer atomically; the result is sorted. Time O(c + B); auxiliary space O(c + B), where c is capacity and B is the total copied String bytes. Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.fill(self: DynamicArray<Quantity<"1">>, value: Quantity<"1">) -> Unit
DynamicArray.fill(self: DynamicArray<Quantity<m>>, value: Quantity<m>) -> Unit
DynamicArray.fill(self: DynamicArray<Quantity<cm>>, value: Quantity<cm>) -> Unit
DynamicArray.fill(self: DynamicArray<Quantity<mm>>, value: Quantity<mm>) -> Unit
DynamicArray.fill(self: DynamicArray<Quantity<km>>, value: Quantity<km>) -> Unit
DynamicArray.fill(self: DynamicArray<Quantity<s>>, value: Quantity<s>) -> Unit
DynamicArray.fill(self: DynamicArray<Quantity<h>>, value: Quantity<h>) -> Unit
DynamicArray.fill(self: DynamicArray<Quantity<"m/s">>, value: Quantity<"m/s">) -> Unit
DynamicArray.fill(self: DynamicArray<Quantity<"km/h">>, value: Quantity<"km/h">) -> Unit
DynamicArray.fill(self: DynamicArray<Quantity<N>>, value: Quantity<N>) -> Unit
DynamicArray.fill(self: DynamicArray<Quantity<"N/m">>, value: Quantity<"N/m">) -> Unit
DynamicArray.fill(self: DynamicArray<Point<degC>>, value: Point<degC>) -> Unit
DynamicArray.fill(self: DynamicArray<Point<K>>, value: Point<K>) -> Unit
DynamicArray.fill(self: DynamicArray<Point<degF>>, value: Point<degF>) -> Unit
DynamicArray.fill(self: DynamicArray<Quantity<delta_degC>>, value: Quantity<delta_degC>) -> Unit
DynamicArray.fill(self: DynamicArray<Quantity<delta_K>>, value: Quantity<delta_K>) -> Unit
DynamicArray.fill(self: DynamicArray<Quantity<delta_degF>>, value: Quantity<delta_degF>) -> Unit
DynamicArray.fill(self: DynamicArray<Quantity<kg>>, value: Quantity<kg>) -> Unit
DynamicArray.fill(self: DynamicArray<Quantity<J>>, value: Quantity<J>) -> Unit
DynamicArray.fill(self: DynamicArray<Quantity<kWh>>, value: Quantity<kWh>) -> Unit
DynamicArray.fill(self: DynamicArray<Quantity<W>>, value: Quantity<W>) -> Unit
DynamicArray.fill(self: DynamicArray<Quantity<kW>>, value: Quantity<kW>) -> Unit
DynamicArray.fill(self: DynamicArray<Quantity<Pa>>, value: Quantity<Pa>) -> Unit
```

Replace every existing element without changing length/capacity. The result is sorted. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.find

```text
DynamicArray.find(self: DynamicArray<Int8>, value: Int8) -> Int64
DynamicArray.find(self: DynamicArray<UInt8>, value: UInt8) -> Int64
DynamicArray.find(self: DynamicArray<Int16>, value: Int16) -> Int64
DynamicArray.find(self: DynamicArray<UInt16>, value: UInt16) -> Int64
DynamicArray.find(self: DynamicArray<Int32>, value: Int32) -> Int64
DynamicArray.find(self: DynamicArray<UInt32>, value: UInt32) -> Int64
DynamicArray.find(self: DynamicArray<Int64>, value: Int64) -> Int64
DynamicArray.find(self: DynamicArray<UInt64>, value: UInt64) -> Int64
DynamicArray.find(self: DynamicArray<Float32>, value: Float32) -> Int64
DynamicArray.find(self: DynamicArray<Float64>, value: Float64) -> Int64
DynamicArray.find(self: DynamicArray<Decimal>, value: Decimal) -> Int64
DynamicArray.find(self: DynamicArray<Bool>, value: Bool) -> Int64
```

Return the first matching zero-based index, or -1 if absent. Exact sorted metadata selects lower-bound binary search for sorted arrays and linear search otherwise; no tree is allocated. Time O(log n) comparisons when sorted, O(n) when unsorted; auxiliary space O(1).

```text
DynamicArray.find(self: DynamicArray<String>, value: String) -> Int64
```

Return the first matching zero-based index, or -1 if absent. Exact sorted metadata selects lower-bound binary search for sorted arrays and linear search otherwise; no tree is allocated. Time O(log n) comparisons when sorted, O(n) when unsorted; auxiliary space O(1). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.find(self: DynamicArray<Quantity<"1">>, value: Quantity<"1">) -> Int64
DynamicArray.find(self: DynamicArray<Quantity<m>>, value: Quantity<m>) -> Int64
DynamicArray.find(self: DynamicArray<Quantity<cm>>, value: Quantity<cm>) -> Int64
DynamicArray.find(self: DynamicArray<Quantity<mm>>, value: Quantity<mm>) -> Int64
DynamicArray.find(self: DynamicArray<Quantity<km>>, value: Quantity<km>) -> Int64
DynamicArray.find(self: DynamicArray<Quantity<s>>, value: Quantity<s>) -> Int64
DynamicArray.find(self: DynamicArray<Quantity<h>>, value: Quantity<h>) -> Int64
DynamicArray.find(self: DynamicArray<Quantity<"m/s">>, value: Quantity<"m/s">) -> Int64
DynamicArray.find(self: DynamicArray<Quantity<"km/h">>, value: Quantity<"km/h">) -> Int64
DynamicArray.find(self: DynamicArray<Quantity<N>>, value: Quantity<N>) -> Int64
DynamicArray.find(self: DynamicArray<Quantity<"N/m">>, value: Quantity<"N/m">) -> Int64
DynamicArray.find(self: DynamicArray<Point<degC>>, value: Point<degC>) -> Int64
DynamicArray.find(self: DynamicArray<Point<K>>, value: Point<K>) -> Int64
DynamicArray.find(self: DynamicArray<Point<degF>>, value: Point<degF>) -> Int64
DynamicArray.find(self: DynamicArray<Quantity<delta_degC>>, value: Quantity<delta_degC>) -> Int64
DynamicArray.find(self: DynamicArray<Quantity<delta_K>>, value: Quantity<delta_K>) -> Int64
DynamicArray.find(self: DynamicArray<Quantity<delta_degF>>, value: Quantity<delta_degF>) -> Int64
DynamicArray.find(self: DynamicArray<Quantity<kg>>, value: Quantity<kg>) -> Int64
DynamicArray.find(self: DynamicArray<Quantity<J>>, value: Quantity<J>) -> Int64
DynamicArray.find(self: DynamicArray<Quantity<kWh>>, value: Quantity<kWh>) -> Int64
DynamicArray.find(self: DynamicArray<Quantity<W>>, value: Quantity<W>) -> Int64
DynamicArray.find(self: DynamicArray<Quantity<kW>>, value: Quantity<kW>) -> Int64
DynamicArray.find(self: DynamicArray<Quantity<Pa>>, value: Quantity<Pa>) -> Int64
```

Return the first matching zero-based index, or -1 if absent. Exact sorted metadata selects lower-bound binary search for sorted arrays and linear search otherwise; no tree is allocated. Time O(log n) comparisons when sorted, O(n) when unsorted; auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.from_tensor<Float32>

```text
DynamicArray.from_tensor<Float32>(tensor: Tensor) -> DynamicArray<Float32>
```

Copy a Tensor with exactly matching Float32 dtype into independent detached DynamicArray storage. Convert tensor precision explicitly with astype first. Flattens logical elements in row-major order. Time O(n); result space O(n).

## DynamicArray.from_tensor<Float64>

```text
DynamicArray.from_tensor<Float64>(tensor: Tensor) -> DynamicArray<Float64>
```

Copy a Tensor with exactly matching Float64 dtype into independent detached DynamicArray storage. Convert tensor precision explicitly with astype first. Flattens logical elements in row-major order. Time O(n); result space O(n).

## DynamicArray.get

```text
DynamicArray.get(self: DynamicArray<Int8>, index: Int64) -> Int8
DynamicArray.get(self: DynamicArray<UInt8>, index: Int64) -> UInt8
DynamicArray.get(self: DynamicArray<Int16>, index: Int64) -> Int16
DynamicArray.get(self: DynamicArray<UInt16>, index: Int64) -> UInt16
DynamicArray.get(self: DynamicArray<Int32>, index: Int64) -> Int32
DynamicArray.get(self: DynamicArray<UInt32>, index: Int64) -> UInt32
DynamicArray.get(self: DynamicArray<Int64>, index: Int64) -> Int64
DynamicArray.get(self: DynamicArray<UInt64>, index: Int64) -> UInt64
DynamicArray.get(self: DynamicArray<Float32>, index: Int64) -> Float32
DynamicArray.get(self: DynamicArray<Float64>, index: Int64) -> Float64
DynamicArray.get(self: DynamicArray<Decimal>, index: Int64) -> Decimal
DynamicArray.get(self: DynamicArray<Bool>, index: Int64) -> Bool
```

Return the indexed element; an invalid index raises R3001. Time O(1); auxiliary space O(1).

```text
DynamicArray.get(self: DynamicArray<String>, index: Int64) -> String
```

Return the indexed element; an invalid index raises R3001. Time O(1); auxiliary space O(1). Returned/copied String payloads add their byte space. Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.get(self: DynamicArray<Quantity<"1">>, index: Int64) -> Quantity<"1">
DynamicArray.get(self: DynamicArray<Quantity<m>>, index: Int64) -> Quantity<m>
DynamicArray.get(self: DynamicArray<Quantity<cm>>, index: Int64) -> Quantity<cm>
DynamicArray.get(self: DynamicArray<Quantity<mm>>, index: Int64) -> Quantity<mm>
DynamicArray.get(self: DynamicArray<Quantity<km>>, index: Int64) -> Quantity<km>
DynamicArray.get(self: DynamicArray<Quantity<s>>, index: Int64) -> Quantity<s>
DynamicArray.get(self: DynamicArray<Quantity<h>>, index: Int64) -> Quantity<h>
DynamicArray.get(self: DynamicArray<Quantity<"m/s">>, index: Int64) -> Quantity<"m/s">
DynamicArray.get(self: DynamicArray<Quantity<"km/h">>, index: Int64) -> Quantity<"km/h">
DynamicArray.get(self: DynamicArray<Quantity<N>>, index: Int64) -> Quantity<N>
DynamicArray.get(self: DynamicArray<Quantity<"N/m">>, index: Int64) -> Quantity<"N/m">
DynamicArray.get(self: DynamicArray<Point<degC>>, index: Int64) -> Point<degC>
DynamicArray.get(self: DynamicArray<Point<K>>, index: Int64) -> Point<K>
DynamicArray.get(self: DynamicArray<Point<degF>>, index: Int64) -> Point<degF>
DynamicArray.get(self: DynamicArray<Quantity<delta_degC>>, index: Int64) -> Quantity<delta_degC>
DynamicArray.get(self: DynamicArray<Quantity<delta_K>>, index: Int64) -> Quantity<delta_K>
DynamicArray.get(self: DynamicArray<Quantity<delta_degF>>, index: Int64) -> Quantity<delta_degF>
DynamicArray.get(self: DynamicArray<Quantity<kg>>, index: Int64) -> Quantity<kg>
DynamicArray.get(self: DynamicArray<Quantity<J>>, index: Int64) -> Quantity<J>
DynamicArray.get(self: DynamicArray<Quantity<kWh>>, index: Int64) -> Quantity<kWh>
DynamicArray.get(self: DynamicArray<Quantity<W>>, index: Int64) -> Quantity<W>
DynamicArray.get(self: DynamicArray<Quantity<kW>>, index: Int64) -> Quantity<kW>
DynamicArray.get(self: DynamicArray<Quantity<Pa>>, index: Int64) -> Quantity<Pa>
```

Return the indexed element; an invalid index raises R3001. Time O(1); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.insert

```text
DynamicArray.insert(self: DynamicArray<Int8>, index: Int64, value: Int8) -> Unit
DynamicArray.insert(self: DynamicArray<UInt8>, index: Int64, value: UInt8) -> Unit
DynamicArray.insert(self: DynamicArray<Int16>, index: Int64, value: Int16) -> Unit
DynamicArray.insert(self: DynamicArray<UInt16>, index: Int64, value: UInt16) -> Unit
DynamicArray.insert(self: DynamicArray<Int32>, index: Int64, value: Int32) -> Unit
DynamicArray.insert(self: DynamicArray<UInt32>, index: Int64, value: UInt32) -> Unit
DynamicArray.insert(self: DynamicArray<Int64>, index: Int64, value: Int64) -> Unit
DynamicArray.insert(self: DynamicArray<UInt64>, index: Int64, value: UInt64) -> Unit
DynamicArray.insert(self: DynamicArray<Float32>, index: Int64, value: Float32) -> Unit
DynamicArray.insert(self: DynamicArray<Float64>, index: Int64, value: Float64) -> Unit
DynamicArray.insert(self: DynamicArray<Decimal>, index: Int64, value: Decimal) -> Unit
DynamicArray.insert(self: DynamicArray<Bool>, index: Int64, value: Bool) -> Unit
```

Insert before index; index == len() appends. Shift later elements and grow using doubling if needed. Time O(n − index + 1), worst O(n) with growth; auxiliary space O(1), growth space O(n).

```text
DynamicArray.insert(self: DynamicArray<String>, index: Int64, value: String) -> Unit
```

Insert before index; index == len() appends. Shift later elements and grow using doubling if needed. Time O(n − index + 1), worst O(n) with growth; auxiliary space O(1), growth space O(n). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.insert(self: DynamicArray<Quantity<"1">>, index: Int64, value: Quantity<"1">) -> Unit
DynamicArray.insert(self: DynamicArray<Quantity<m>>, index: Int64, value: Quantity<m>) -> Unit
DynamicArray.insert(self: DynamicArray<Quantity<cm>>, index: Int64, value: Quantity<cm>) -> Unit
DynamicArray.insert(self: DynamicArray<Quantity<mm>>, index: Int64, value: Quantity<mm>) -> Unit
DynamicArray.insert(self: DynamicArray<Quantity<km>>, index: Int64, value: Quantity<km>) -> Unit
DynamicArray.insert(self: DynamicArray<Quantity<s>>, index: Int64, value: Quantity<s>) -> Unit
DynamicArray.insert(self: DynamicArray<Quantity<h>>, index: Int64, value: Quantity<h>) -> Unit
DynamicArray.insert(self: DynamicArray<Quantity<"m/s">>, index: Int64, value: Quantity<"m/s">) -> Unit
DynamicArray.insert(self: DynamicArray<Quantity<"km/h">>, index: Int64, value: Quantity<"km/h">) -> Unit
DynamicArray.insert(self: DynamicArray<Quantity<N>>, index: Int64, value: Quantity<N>) -> Unit
DynamicArray.insert(self: DynamicArray<Quantity<"N/m">>, index: Int64, value: Quantity<"N/m">) -> Unit
DynamicArray.insert(self: DynamicArray<Point<degC>>, index: Int64, value: Point<degC>) -> Unit
DynamicArray.insert(self: DynamicArray<Point<K>>, index: Int64, value: Point<K>) -> Unit
DynamicArray.insert(self: DynamicArray<Point<degF>>, index: Int64, value: Point<degF>) -> Unit
DynamicArray.insert(self: DynamicArray<Quantity<delta_degC>>, index: Int64, value: Quantity<delta_degC>) -> Unit
DynamicArray.insert(self: DynamicArray<Quantity<delta_K>>, index: Int64, value: Quantity<delta_K>) -> Unit
DynamicArray.insert(self: DynamicArray<Quantity<delta_degF>>, index: Int64, value: Quantity<delta_degF>) -> Unit
DynamicArray.insert(self: DynamicArray<Quantity<kg>>, index: Int64, value: Quantity<kg>) -> Unit
DynamicArray.insert(self: DynamicArray<Quantity<J>>, index: Int64, value: Quantity<J>) -> Unit
DynamicArray.insert(self: DynamicArray<Quantity<kWh>>, index: Int64, value: Quantity<kWh>) -> Unit
DynamicArray.insert(self: DynamicArray<Quantity<W>>, index: Int64, value: Quantity<W>) -> Unit
DynamicArray.insert(self: DynamicArray<Quantity<kW>>, index: Int64, value: Quantity<kW>) -> Unit
DynamicArray.insert(self: DynamicArray<Quantity<Pa>>, index: Int64, value: Quantity<Pa>) -> Unit
```

Insert before index; index == len() appends. Shift later elements and grow using doubling if needed. Time O(n − index + 1), worst O(n) with growth; auxiliary space O(1), growth space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.is_empty

```text
DynamicArray.is_empty(self: DynamicArray<Int8>) -> Bool
DynamicArray.is_empty(self: DynamicArray<UInt8>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Int16>) -> Bool
DynamicArray.is_empty(self: DynamicArray<UInt16>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Int32>) -> Bool
DynamicArray.is_empty(self: DynamicArray<UInt32>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Int64>) -> Bool
DynamicArray.is_empty(self: DynamicArray<UInt64>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Float32>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Float64>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Decimal>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Bool>) -> Bool
```

Return whether length is zero. Time O(1); auxiliary space O(1).

```text
DynamicArray.is_empty(self: DynamicArray<String>) -> Bool
```

Return whether length is zero. Time O(1); auxiliary space O(1). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.is_empty(self: DynamicArray<Quantity<"1">>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Quantity<m>>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Quantity<cm>>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Quantity<mm>>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Quantity<km>>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Quantity<s>>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Quantity<h>>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Quantity<"m/s">>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Quantity<"km/h">>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Quantity<N>>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Quantity<"N/m">>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Point<degC>>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Point<K>>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Point<degF>>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Quantity<delta_degC>>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Quantity<delta_K>>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Quantity<delta_degF>>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Quantity<kg>>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Quantity<J>>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Quantity<kWh>>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Quantity<W>>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Quantity<kW>>) -> Bool
DynamicArray.is_empty(self: DynamicArray<Quantity<Pa>>) -> Bool
```

Return whether length is zero. Time O(1); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.is_sorted

```text
DynamicArray.is_sorted(self: DynamicArray<Int8>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<UInt8>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Int16>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<UInt16>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Int32>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<UInt32>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Int64>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<UInt64>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Float32>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Float64>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Decimal>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Bool>) -> Bool
```

Return whether elements are in nondecreasing order; exact adjacent-inversion metadata is maintained during mutation. Empty/singleton arrays are sorted. Time O(1); auxiliary space O(1).

```text
DynamicArray.is_sorted(self: DynamicArray<String>) -> Bool
```

Return whether elements are in nondecreasing order; exact adjacent-inversion metadata is maintained during mutation. Empty/singleton arrays are sorted. Time O(1); auxiliary space O(1). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.is_sorted(self: DynamicArray<Quantity<"1">>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Quantity<m>>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Quantity<cm>>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Quantity<mm>>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Quantity<km>>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Quantity<s>>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Quantity<h>>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Quantity<"m/s">>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Quantity<"km/h">>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Quantity<N>>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Quantity<"N/m">>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Point<degC>>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Point<K>>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Point<degF>>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Quantity<delta_degC>>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Quantity<delta_K>>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Quantity<delta_degF>>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Quantity<kg>>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Quantity<J>>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Quantity<kWh>>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Quantity<W>>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Quantity<kW>>) -> Bool
DynamicArray.is_sorted(self: DynamicArray<Quantity<Pa>>) -> Bool
```

Return whether elements are in nondecreasing order; exact adjacent-inversion metadata is maintained during mutation. Empty/singleton arrays are sorted. Time O(1); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.len

```text
DynamicArray.len(self: DynamicArray<Int8>) -> Int64
DynamicArray.len(self: DynamicArray<UInt8>) -> Int64
DynamicArray.len(self: DynamicArray<Int16>) -> Int64
DynamicArray.len(self: DynamicArray<UInt16>) -> Int64
DynamicArray.len(self: DynamicArray<Int32>) -> Int64
DynamicArray.len(self: DynamicArray<UInt32>) -> Int64
DynamicArray.len(self: DynamicArray<Int64>) -> Int64
DynamicArray.len(self: DynamicArray<UInt64>) -> Int64
DynamicArray.len(self: DynamicArray<Float32>) -> Int64
DynamicArray.len(self: DynamicArray<Float64>) -> Int64
DynamicArray.len(self: DynamicArray<Decimal>) -> Int64
DynamicArray.len(self: DynamicArray<Bool>) -> Int64
```

Return the element count. Time O(1); auxiliary space O(1).

```text
DynamicArray.len(self: DynamicArray<String>) -> Int64
```

Return the element count. Time O(1); auxiliary space O(1). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.len(self: DynamicArray<Quantity<"1">>) -> Int64
DynamicArray.len(self: DynamicArray<Quantity<m>>) -> Int64
DynamicArray.len(self: DynamicArray<Quantity<cm>>) -> Int64
DynamicArray.len(self: DynamicArray<Quantity<mm>>) -> Int64
DynamicArray.len(self: DynamicArray<Quantity<km>>) -> Int64
DynamicArray.len(self: DynamicArray<Quantity<s>>) -> Int64
DynamicArray.len(self: DynamicArray<Quantity<h>>) -> Int64
DynamicArray.len(self: DynamicArray<Quantity<"m/s">>) -> Int64
DynamicArray.len(self: DynamicArray<Quantity<"km/h">>) -> Int64
DynamicArray.len(self: DynamicArray<Quantity<N>>) -> Int64
DynamicArray.len(self: DynamicArray<Quantity<"N/m">>) -> Int64
DynamicArray.len(self: DynamicArray<Point<degC>>) -> Int64
DynamicArray.len(self: DynamicArray<Point<K>>) -> Int64
DynamicArray.len(self: DynamicArray<Point<degF>>) -> Int64
DynamicArray.len(self: DynamicArray<Quantity<delta_degC>>) -> Int64
DynamicArray.len(self: DynamicArray<Quantity<delta_K>>) -> Int64
DynamicArray.len(self: DynamicArray<Quantity<delta_degF>>) -> Int64
DynamicArray.len(self: DynamicArray<Quantity<kg>>) -> Int64
DynamicArray.len(self: DynamicArray<Quantity<J>>) -> Int64
DynamicArray.len(self: DynamicArray<Quantity<kWh>>) -> Int64
DynamicArray.len(self: DynamicArray<Quantity<W>>) -> Int64
DynamicArray.len(self: DynamicArray<Quantity<kW>>) -> Int64
DynamicArray.len(self: DynamicArray<Quantity<Pa>>) -> Int64
```

Return the element count. Time O(1); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.max

```text
DynamicArray.max(self: DynamicArray<Int8>) -> Int8
DynamicArray.max(self: DynamicArray<UInt8>) -> UInt8
DynamicArray.max(self: DynamicArray<Int16>) -> Int16
DynamicArray.max(self: DynamicArray<UInt16>) -> UInt16
DynamicArray.max(self: DynamicArray<Int32>) -> Int32
DynamicArray.max(self: DynamicArray<UInt32>) -> UInt32
DynamicArray.max(self: DynamicArray<Int64>) -> Int64
DynamicArray.max(self: DynamicArray<UInt64>) -> UInt64
```

Return the largest element; empty arrays raise R3001. Time O(n); auxiliary space O(1).

```text
DynamicArray.max(self: DynamicArray<Float32>) -> Float32
```

Return the largest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
DynamicArray.max(self: DynamicArray<Float64>) -> Float64
```

Return the largest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001.

```text
DynamicArray.max(self: DynamicArray<Decimal>) -> Decimal
```

Return the largest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
DynamicArray.max(self: DynamicArray<Quantity<"1">>) -> Quantity<"1">
DynamicArray.max(self: DynamicArray<Quantity<m>>) -> Quantity<m>
DynamicArray.max(self: DynamicArray<Quantity<cm>>) -> Quantity<cm>
DynamicArray.max(self: DynamicArray<Quantity<mm>>) -> Quantity<mm>
DynamicArray.max(self: DynamicArray<Quantity<km>>) -> Quantity<km>
DynamicArray.max(self: DynamicArray<Quantity<s>>) -> Quantity<s>
DynamicArray.max(self: DynamicArray<Quantity<h>>) -> Quantity<h>
DynamicArray.max(self: DynamicArray<Quantity<"m/s">>) -> Quantity<"m/s">
DynamicArray.max(self: DynamicArray<Quantity<"km/h">>) -> Quantity<"km/h">
DynamicArray.max(self: DynamicArray<Quantity<N>>) -> Quantity<N>
DynamicArray.max(self: DynamicArray<Quantity<"N/m">>) -> Quantity<"N/m">
DynamicArray.max(self: DynamicArray<Point<degC>>) -> Point<degC>
DynamicArray.max(self: DynamicArray<Point<K>>) -> Point<K>
DynamicArray.max(self: DynamicArray<Point<degF>>) -> Point<degF>
DynamicArray.max(self: DynamicArray<Quantity<delta_degC>>) -> Quantity<delta_degC>
DynamicArray.max(self: DynamicArray<Quantity<delta_K>>) -> Quantity<delta_K>
DynamicArray.max(self: DynamicArray<Quantity<delta_degF>>) -> Quantity<delta_degF>
DynamicArray.max(self: DynamicArray<Quantity<kg>>) -> Quantity<kg>
DynamicArray.max(self: DynamicArray<Quantity<J>>) -> Quantity<J>
DynamicArray.max(self: DynamicArray<Quantity<kWh>>) -> Quantity<kWh>
DynamicArray.max(self: DynamicArray<Quantity<W>>) -> Quantity<W>
DynamicArray.max(self: DynamicArray<Quantity<kW>>) -> Quantity<kW>
DynamicArray.max(self: DynamicArray<Quantity<Pa>>) -> Quantity<Pa>
```

Return the max in the original declared unit/kind; empty arrays fail. A Point mean remains a Point. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.mean

```text
DynamicArray.mean(self: DynamicArray<Int8>) -> Float64
DynamicArray.mean(self: DynamicArray<UInt8>) -> Float64
DynamicArray.mean(self: DynamicArray<Int16>) -> Float64
DynamicArray.mean(self: DynamicArray<UInt16>) -> Float64
DynamicArray.mean(self: DynamicArray<Int32>) -> Float64
DynamicArray.mean(self: DynamicArray<UInt32>) -> Float64
DynamicArray.mean(self: DynamicArray<Int64>) -> Float64
DynamicArray.mean(self: DynamicArray<UInt64>) -> Float64
```

Return the arithmetic mean as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Integer values are converted to Float64 and may round beyond 2^53; nonfinite results raise R3001.

```text
DynamicArray.mean(self: DynamicArray<Float32>) -> Float64
```

Return the arithmetic mean as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
DynamicArray.mean(self: DynamicArray<Float64>) -> Float64
```

Return the arithmetic mean as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001.

```text
DynamicArray.mean(self: DynamicArray<Decimal>) -> Decimal
```

Return the arithmetic mean as Decimal; empty arrays raise R3001. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
DynamicArray.mean(self: DynamicArray<Quantity<"1">>) -> Quantity<"1">
DynamicArray.mean(self: DynamicArray<Quantity<m>>) -> Quantity<m>
DynamicArray.mean(self: DynamicArray<Quantity<cm>>) -> Quantity<cm>
DynamicArray.mean(self: DynamicArray<Quantity<mm>>) -> Quantity<mm>
DynamicArray.mean(self: DynamicArray<Quantity<km>>) -> Quantity<km>
DynamicArray.mean(self: DynamicArray<Quantity<s>>) -> Quantity<s>
DynamicArray.mean(self: DynamicArray<Quantity<h>>) -> Quantity<h>
DynamicArray.mean(self: DynamicArray<Quantity<"m/s">>) -> Quantity<"m/s">
DynamicArray.mean(self: DynamicArray<Quantity<"km/h">>) -> Quantity<"km/h">
DynamicArray.mean(self: DynamicArray<Quantity<N>>) -> Quantity<N>
DynamicArray.mean(self: DynamicArray<Quantity<"N/m">>) -> Quantity<"N/m">
DynamicArray.mean(self: DynamicArray<Point<degC>>) -> Point<degC>
DynamicArray.mean(self: DynamicArray<Point<K>>) -> Point<K>
DynamicArray.mean(self: DynamicArray<Point<degF>>) -> Point<degF>
DynamicArray.mean(self: DynamicArray<Quantity<delta_degC>>) -> Quantity<delta_degC>
DynamicArray.mean(self: DynamicArray<Quantity<delta_K>>) -> Quantity<delta_K>
DynamicArray.mean(self: DynamicArray<Quantity<delta_degF>>) -> Quantity<delta_degF>
DynamicArray.mean(self: DynamicArray<Quantity<kg>>) -> Quantity<kg>
DynamicArray.mean(self: DynamicArray<Quantity<J>>) -> Quantity<J>
DynamicArray.mean(self: DynamicArray<Quantity<kWh>>) -> Quantity<kWh>
DynamicArray.mean(self: DynamicArray<Quantity<W>>) -> Quantity<W>
DynamicArray.mean(self: DynamicArray<Quantity<kW>>) -> Quantity<kW>
DynamicArray.mean(self: DynamicArray<Quantity<Pa>>) -> Quantity<Pa>
```

Return the mean in the original declared unit/kind; empty arrays fail. A Point mean remains a Point. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.min

```text
DynamicArray.min(self: DynamicArray<Int8>) -> Int8
DynamicArray.min(self: DynamicArray<UInt8>) -> UInt8
DynamicArray.min(self: DynamicArray<Int16>) -> Int16
DynamicArray.min(self: DynamicArray<UInt16>) -> UInt16
DynamicArray.min(self: DynamicArray<Int32>) -> Int32
DynamicArray.min(self: DynamicArray<UInt32>) -> UInt32
DynamicArray.min(self: DynamicArray<Int64>) -> Int64
DynamicArray.min(self: DynamicArray<UInt64>) -> UInt64
```

Return the smallest element; empty arrays raise R3001. Time O(n); auxiliary space O(1).

```text
DynamicArray.min(self: DynamicArray<Float32>) -> Float32
```

Return the smallest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
DynamicArray.min(self: DynamicArray<Float64>) -> Float64
```

Return the smallest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001.

```text
DynamicArray.min(self: DynamicArray<Decimal>) -> Decimal
```

Return the smallest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
DynamicArray.min(self: DynamicArray<Quantity<"1">>) -> Quantity<"1">
DynamicArray.min(self: DynamicArray<Quantity<m>>) -> Quantity<m>
DynamicArray.min(self: DynamicArray<Quantity<cm>>) -> Quantity<cm>
DynamicArray.min(self: DynamicArray<Quantity<mm>>) -> Quantity<mm>
DynamicArray.min(self: DynamicArray<Quantity<km>>) -> Quantity<km>
DynamicArray.min(self: DynamicArray<Quantity<s>>) -> Quantity<s>
DynamicArray.min(self: DynamicArray<Quantity<h>>) -> Quantity<h>
DynamicArray.min(self: DynamicArray<Quantity<"m/s">>) -> Quantity<"m/s">
DynamicArray.min(self: DynamicArray<Quantity<"km/h">>) -> Quantity<"km/h">
DynamicArray.min(self: DynamicArray<Quantity<N>>) -> Quantity<N>
DynamicArray.min(self: DynamicArray<Quantity<"N/m">>) -> Quantity<"N/m">
DynamicArray.min(self: DynamicArray<Point<degC>>) -> Point<degC>
DynamicArray.min(self: DynamicArray<Point<K>>) -> Point<K>
DynamicArray.min(self: DynamicArray<Point<degF>>) -> Point<degF>
DynamicArray.min(self: DynamicArray<Quantity<delta_degC>>) -> Quantity<delta_degC>
DynamicArray.min(self: DynamicArray<Quantity<delta_K>>) -> Quantity<delta_K>
DynamicArray.min(self: DynamicArray<Quantity<delta_degF>>) -> Quantity<delta_degF>
DynamicArray.min(self: DynamicArray<Quantity<kg>>) -> Quantity<kg>
DynamicArray.min(self: DynamicArray<Quantity<J>>) -> Quantity<J>
DynamicArray.min(self: DynamicArray<Quantity<kWh>>) -> Quantity<kWh>
DynamicArray.min(self: DynamicArray<Quantity<W>>) -> Quantity<W>
DynamicArray.min(self: DynamicArray<Quantity<kW>>) -> Quantity<kW>
DynamicArray.min(self: DynamicArray<Quantity<Pa>>) -> Quantity<Pa>
```

Return the min in the original declared unit/kind; empty arrays fail. A Point mean remains a Point. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.mul

```text
DynamicArray.mul(self: DynamicArray<Int8>, other: DynamicArray<Int8>) -> DynamicArray<Int8>
DynamicArray.mul(self: DynamicArray<UInt8>, other: DynamicArray<UInt8>) -> DynamicArray<UInt8>
DynamicArray.mul(self: DynamicArray<Int16>, other: DynamicArray<Int16>) -> DynamicArray<Int16>
DynamicArray.mul(self: DynamicArray<UInt16>, other: DynamicArray<UInt16>) -> DynamicArray<UInt16>
DynamicArray.mul(self: DynamicArray<Int32>, other: DynamicArray<Int32>) -> DynamicArray<Int32>
DynamicArray.mul(self: DynamicArray<UInt32>, other: DynamicArray<UInt32>) -> DynamicArray<UInt32>
DynamicArray.mul(self: DynamicArray<Int64>, other: DynamicArray<Int64>) -> DynamicArray<Int64>
DynamicArray.mul(self: DynamicArray<UInt64>, other: DynamicArray<UInt64>) -> DynamicArray<UInt64>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Integer arithmetic overflow raises R3001.

```text
DynamicArray.mul(self: DynamicArray<Float32>, other: DynamicArray<Float32>) -> DynamicArray<Float32>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
DynamicArray.mul(self: DynamicArray<Float64>, other: DynamicArray<Float64>) -> DynamicArray<Float64>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001.

```text
DynamicArray.mul(self: DynamicArray<Decimal>, other: DynamicArray<Decimal>) -> DynamicArray<Decimal>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
DynamicArray.mul(self: DynamicArray<Quantity<"1">>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.mul(self: DynamicArray<Quantity<m>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.mul(self: DynamicArray<Quantity<cm>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.mul(self: DynamicArray<Quantity<mm>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.mul(self: DynamicArray<Quantity<km>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.mul(self: DynamicArray<Quantity<s>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.mul(self: DynamicArray<Quantity<h>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.mul(self: DynamicArray<Quantity<"m/s">>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.mul(self: DynamicArray<Quantity<"km/h">>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.mul(self: DynamicArray<Quantity<N>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.mul(self: DynamicArray<Quantity<"N/m">>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.mul(self: DynamicArray<Quantity<delta_degC>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.mul(self: DynamicArray<Quantity<delta_K>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.mul(self: DynamicArray<Quantity<delta_degF>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.mul(self: DynamicArray<Quantity<kg>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.mul(self: DynamicArray<Quantity<J>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.mul(self: DynamicArray<Quantity<kWh>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.mul(self: DynamicArray<Quantity<W>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.mul(self: DynamicArray<Quantity<kW>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.mul(self: DynamicArray<Quantity<Pa>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
```

Return fresh elementwise physical arithmetic of equal-length buffers; affine point rules and registered derived dimensions determine the result type. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.pop

```text
DynamicArray.pop(self: DynamicArray<Int8>) -> Int8
DynamicArray.pop(self: DynamicArray<UInt8>) -> UInt8
DynamicArray.pop(self: DynamicArray<Int16>) -> Int16
DynamicArray.pop(self: DynamicArray<UInt16>) -> UInt16
DynamicArray.pop(self: DynamicArray<Int32>) -> Int32
DynamicArray.pop(self: DynamicArray<UInt32>) -> UInt32
DynamicArray.pop(self: DynamicArray<Int64>) -> Int64
DynamicArray.pop(self: DynamicArray<UInt64>) -> UInt64
DynamicArray.pop(self: DynamicArray<Float32>) -> Float32
DynamicArray.pop(self: DynamicArray<Float64>) -> Float64
DynamicArray.pop(self: DynamicArray<Decimal>) -> Decimal
DynamicArray.pop(self: DynamicArray<Bool>) -> Bool
```

Remove and return the last element; empty arrays raise R3001. Capacity is retained. Time O(1); auxiliary space O(1).

```text
DynamicArray.pop(self: DynamicArray<String>) -> String
```

Remove and return the last element; empty arrays raise R3001. Capacity is retained. Time O(1); auxiliary space O(1). Returned/copied String payloads add their byte space. Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.pop(self: DynamicArray<Quantity<"1">>) -> Quantity<"1">
DynamicArray.pop(self: DynamicArray<Quantity<m>>) -> Quantity<m>
DynamicArray.pop(self: DynamicArray<Quantity<cm>>) -> Quantity<cm>
DynamicArray.pop(self: DynamicArray<Quantity<mm>>) -> Quantity<mm>
DynamicArray.pop(self: DynamicArray<Quantity<km>>) -> Quantity<km>
DynamicArray.pop(self: DynamicArray<Quantity<s>>) -> Quantity<s>
DynamicArray.pop(self: DynamicArray<Quantity<h>>) -> Quantity<h>
DynamicArray.pop(self: DynamicArray<Quantity<"m/s">>) -> Quantity<"m/s">
DynamicArray.pop(self: DynamicArray<Quantity<"km/h">>) -> Quantity<"km/h">
DynamicArray.pop(self: DynamicArray<Quantity<N>>) -> Quantity<N>
DynamicArray.pop(self: DynamicArray<Quantity<"N/m">>) -> Quantity<"N/m">
DynamicArray.pop(self: DynamicArray<Point<degC>>) -> Point<degC>
DynamicArray.pop(self: DynamicArray<Point<K>>) -> Point<K>
DynamicArray.pop(self: DynamicArray<Point<degF>>) -> Point<degF>
DynamicArray.pop(self: DynamicArray<Quantity<delta_degC>>) -> Quantity<delta_degC>
DynamicArray.pop(self: DynamicArray<Quantity<delta_K>>) -> Quantity<delta_K>
DynamicArray.pop(self: DynamicArray<Quantity<delta_degF>>) -> Quantity<delta_degF>
DynamicArray.pop(self: DynamicArray<Quantity<kg>>) -> Quantity<kg>
DynamicArray.pop(self: DynamicArray<Quantity<J>>) -> Quantity<J>
DynamicArray.pop(self: DynamicArray<Quantity<kWh>>) -> Quantity<kWh>
DynamicArray.pop(self: DynamicArray<Quantity<W>>) -> Quantity<W>
DynamicArray.pop(self: DynamicArray<Quantity<kW>>) -> Quantity<kW>
DynamicArray.pop(self: DynamicArray<Quantity<Pa>>) -> Quantity<Pa>
```

Remove and return the last element; empty arrays raise R3001. Capacity is retained. Time O(1); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.remove_at

```text
DynamicArray.remove_at(self: DynamicArray<Int8>, index: Int64) -> Int8
DynamicArray.remove_at(self: DynamicArray<UInt8>, index: Int64) -> UInt8
DynamicArray.remove_at(self: DynamicArray<Int16>, index: Int64) -> Int16
DynamicArray.remove_at(self: DynamicArray<UInt16>, index: Int64) -> UInt16
DynamicArray.remove_at(self: DynamicArray<Int32>, index: Int64) -> Int32
DynamicArray.remove_at(self: DynamicArray<UInt32>, index: Int64) -> UInt32
DynamicArray.remove_at(self: DynamicArray<Int64>, index: Int64) -> Int64
DynamicArray.remove_at(self: DynamicArray<UInt64>, index: Int64) -> UInt64
DynamicArray.remove_at(self: DynamicArray<Float32>, index: Int64) -> Float32
DynamicArray.remove_at(self: DynamicArray<Float64>, index: Int64) -> Float64
DynamicArray.remove_at(self: DynamicArray<Decimal>, index: Int64) -> Decimal
DynamicArray.remove_at(self: DynamicArray<Bool>, index: Int64) -> Bool
```

Remove and return an element, shifting later elements left; invalid index raises R3001. Capacity is retained. Time O(n − index); auxiliary space O(1).

```text
DynamicArray.remove_at(self: DynamicArray<String>, index: Int64) -> String
```

Remove and return an element, shifting later elements left; invalid index raises R3001. Capacity is retained. Time O(n − index); auxiliary space O(1). Returned/copied String payloads add their byte space. Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.remove_at(self: DynamicArray<Quantity<"1">>, index: Int64) -> Quantity<"1">
DynamicArray.remove_at(self: DynamicArray<Quantity<m>>, index: Int64) -> Quantity<m>
DynamicArray.remove_at(self: DynamicArray<Quantity<cm>>, index: Int64) -> Quantity<cm>
DynamicArray.remove_at(self: DynamicArray<Quantity<mm>>, index: Int64) -> Quantity<mm>
DynamicArray.remove_at(self: DynamicArray<Quantity<km>>, index: Int64) -> Quantity<km>
DynamicArray.remove_at(self: DynamicArray<Quantity<s>>, index: Int64) -> Quantity<s>
DynamicArray.remove_at(self: DynamicArray<Quantity<h>>, index: Int64) -> Quantity<h>
DynamicArray.remove_at(self: DynamicArray<Quantity<"m/s">>, index: Int64) -> Quantity<"m/s">
DynamicArray.remove_at(self: DynamicArray<Quantity<"km/h">>, index: Int64) -> Quantity<"km/h">
DynamicArray.remove_at(self: DynamicArray<Quantity<N>>, index: Int64) -> Quantity<N>
DynamicArray.remove_at(self: DynamicArray<Quantity<"N/m">>, index: Int64) -> Quantity<"N/m">
DynamicArray.remove_at(self: DynamicArray<Point<degC>>, index: Int64) -> Point<degC>
DynamicArray.remove_at(self: DynamicArray<Point<K>>, index: Int64) -> Point<K>
DynamicArray.remove_at(self: DynamicArray<Point<degF>>, index: Int64) -> Point<degF>
DynamicArray.remove_at(self: DynamicArray<Quantity<delta_degC>>, index: Int64) -> Quantity<delta_degC>
DynamicArray.remove_at(self: DynamicArray<Quantity<delta_K>>, index: Int64) -> Quantity<delta_K>
DynamicArray.remove_at(self: DynamicArray<Quantity<delta_degF>>, index: Int64) -> Quantity<delta_degF>
DynamicArray.remove_at(self: DynamicArray<Quantity<kg>>, index: Int64) -> Quantity<kg>
DynamicArray.remove_at(self: DynamicArray<Quantity<J>>, index: Int64) -> Quantity<J>
DynamicArray.remove_at(self: DynamicArray<Quantity<kWh>>, index: Int64) -> Quantity<kWh>
DynamicArray.remove_at(self: DynamicArray<Quantity<W>>, index: Int64) -> Quantity<W>
DynamicArray.remove_at(self: DynamicArray<Quantity<kW>>, index: Int64) -> Quantity<kW>
DynamicArray.remove_at(self: DynamicArray<Quantity<Pa>>, index: Int64) -> Quantity<Pa>
```

Remove and return an element, shifting later elements left; invalid index raises R3001. Capacity is retained. Time O(n − index); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.reserve

```text
DynamicArray.reserve(self: DynamicArray<Int8>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<UInt8>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Int16>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<UInt16>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Int32>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<UInt32>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Int64>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<UInt64>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Float32>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Float64>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Decimal>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Bool>, capacity: Int64) -> Unit
```

Ensure at least the requested capacity. Requests at/below capacity are no-ops; larger requests reserve exactly that capacity c without changing length. Time O(1) without growth, O(n + c) with growth; auxiliary space O(1), growth space O(c).

```text
DynamicArray.reserve(self: DynamicArray<String>, capacity: Int64) -> Unit
```

Ensure at least the requested capacity. Requests at/below capacity are no-ops; larger requests reserve exactly that capacity c without changing length. Time O(1) without growth, O(n + c) with growth; auxiliary space O(1), growth space O(c). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.reserve(self: DynamicArray<Quantity<"1">>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Quantity<m>>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Quantity<cm>>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Quantity<mm>>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Quantity<km>>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Quantity<s>>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Quantity<h>>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Quantity<"m/s">>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Quantity<"km/h">>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Quantity<N>>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Quantity<"N/m">>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Point<degC>>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Point<K>>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Point<degF>>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Quantity<delta_degC>>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Quantity<delta_K>>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Quantity<delta_degF>>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Quantity<kg>>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Quantity<J>>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Quantity<kWh>>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Quantity<W>>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Quantity<kW>>, capacity: Int64) -> Unit
DynamicArray.reserve(self: DynamicArray<Quantity<Pa>>, capacity: Int64) -> Unit
```

Ensure at least the requested capacity. Requests at/below capacity are no-ops; larger requests reserve exactly that capacity c without changing length. Time O(1) without growth, O(n + c) with growth; auxiliary space O(1), growth space O(c). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.reshape

```text
DynamicArray.reshape(self: DynamicArray<Int8>, shape: List) -> NDArray<Int8>
DynamicArray.reshape(self: DynamicArray<UInt8>, shape: List) -> NDArray<UInt8>
DynamicArray.reshape(self: DynamicArray<Int16>, shape: List) -> NDArray<Int16>
DynamicArray.reshape(self: DynamicArray<UInt16>, shape: List) -> NDArray<UInt16>
DynamicArray.reshape(self: DynamicArray<Int32>, shape: List) -> NDArray<Int32>
DynamicArray.reshape(self: DynamicArray<UInt32>, shape: List) -> NDArray<UInt32>
DynamicArray.reshape(self: DynamicArray<Int64>, shape: List) -> NDArray<Int64>
DynamicArray.reshape(self: DynamicArray<UInt64>, shape: List) -> NDArray<UInt64>
DynamicArray.reshape(self: DynamicArray<Float32>, shape: List) -> NDArray<Float32>
DynamicArray.reshape(self: DynamicArray<Float64>, shape: List) -> NDArray<Float64>
DynamicArray.reshape(self: DynamicArray<Decimal>, shape: List) -> NDArray<Decimal>
DynamicArray.reshape(self: DynamicArray<Bool>, shape: List) -> NDArray<Bool>
```

Copy only live elements into an independent row-major NDArray, leaving reserved capacity behind; later growth or mutation of either array cannot affect the other. Shape product must equal length. Time O(n + r); allocated output space O(n + r), for r axes.

```text
DynamicArray.reshape(self: DynamicArray<String>, shape: List) -> NDArray<String>
```

Copy only live elements into an independent row-major NDArray, leaving reserved capacity behind; later growth or mutation of either array cannot affect the other. Shape product must equal length. Time O(n + r); allocated output space O(n + r), for r axes. Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.reshape(self: DynamicArray<Quantity<"1">>, shape: List) -> NDArray<Quantity<"1">>
DynamicArray.reshape(self: DynamicArray<Quantity<m>>, shape: List) -> NDArray<Quantity<m>>
DynamicArray.reshape(self: DynamicArray<Quantity<cm>>, shape: List) -> NDArray<Quantity<cm>>
DynamicArray.reshape(self: DynamicArray<Quantity<mm>>, shape: List) -> NDArray<Quantity<mm>>
DynamicArray.reshape(self: DynamicArray<Quantity<km>>, shape: List) -> NDArray<Quantity<km>>
DynamicArray.reshape(self: DynamicArray<Quantity<s>>, shape: List) -> NDArray<Quantity<s>>
DynamicArray.reshape(self: DynamicArray<Quantity<h>>, shape: List) -> NDArray<Quantity<h>>
DynamicArray.reshape(self: DynamicArray<Quantity<"m/s">>, shape: List) -> NDArray<Quantity<"m/s">>
DynamicArray.reshape(self: DynamicArray<Quantity<"km/h">>, shape: List) -> NDArray<Quantity<"km/h">>
DynamicArray.reshape(self: DynamicArray<Quantity<N>>, shape: List) -> NDArray<Quantity<N>>
DynamicArray.reshape(self: DynamicArray<Quantity<"N/m">>, shape: List) -> NDArray<Quantity<"N/m">>
DynamicArray.reshape(self: DynamicArray<Point<degC>>, shape: List) -> NDArray<Point<degC>>
DynamicArray.reshape(self: DynamicArray<Point<K>>, shape: List) -> NDArray<Point<K>>
DynamicArray.reshape(self: DynamicArray<Point<degF>>, shape: List) -> NDArray<Point<degF>>
DynamicArray.reshape(self: DynamicArray<Quantity<delta_degC>>, shape: List) -> NDArray<Quantity<delta_degC>>
DynamicArray.reshape(self: DynamicArray<Quantity<delta_K>>, shape: List) -> NDArray<Quantity<delta_K>>
DynamicArray.reshape(self: DynamicArray<Quantity<delta_degF>>, shape: List) -> NDArray<Quantity<delta_degF>>
DynamicArray.reshape(self: DynamicArray<Quantity<kg>>, shape: List) -> NDArray<Quantity<kg>>
DynamicArray.reshape(self: DynamicArray<Quantity<J>>, shape: List) -> NDArray<Quantity<J>>
DynamicArray.reshape(self: DynamicArray<Quantity<kWh>>, shape: List) -> NDArray<Quantity<kWh>>
DynamicArray.reshape(self: DynamicArray<Quantity<W>>, shape: List) -> NDArray<Quantity<W>>
DynamicArray.reshape(self: DynamicArray<Quantity<kW>>, shape: List) -> NDArray<Quantity<kW>>
DynamicArray.reshape(self: DynamicArray<Quantity<Pa>>, shape: List) -> NDArray<Quantity<Pa>>
```

Copy only live elements into an independent row-major NDArray, leaving reserved capacity behind; later growth or mutation of either array cannot affect the other. Shape product must equal length. Time O(n + r); allocated output space O(n + r), for r axes. Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.resize

```text
DynamicArray.resize(self: DynamicArray<Int8>, size: Int64, fill: Int8) -> Unit
DynamicArray.resize(self: DynamicArray<UInt8>, size: Int64, fill: UInt8) -> Unit
DynamicArray.resize(self: DynamicArray<Int16>, size: Int64, fill: Int16) -> Unit
DynamicArray.resize(self: DynamicArray<UInt16>, size: Int64, fill: UInt16) -> Unit
DynamicArray.resize(self: DynamicArray<Int32>, size: Int64, fill: Int32) -> Unit
DynamicArray.resize(self: DynamicArray<UInt32>, size: Int64, fill: UInt32) -> Unit
DynamicArray.resize(self: DynamicArray<Int64>, size: Int64, fill: Int64) -> Unit
DynamicArray.resize(self: DynamicArray<UInt64>, size: Int64, fill: UInt64) -> Unit
DynamicArray.resize(self: DynamicArray<Float32>, size: Int64, fill: Float32) -> Unit
DynamicArray.resize(self: DynamicArray<Float64>, size: Int64, fill: Float64) -> Unit
DynamicArray.resize(self: DynamicArray<Decimal>, size: Int64, fill: Decimal) -> Unit
DynamicArray.resize(self: DynamicArray<Bool>, size: Int64, fill: Bool) -> Unit
```

Change length, appending fill values or removing trailing elements. Growth chooses max(required, doubled capacity), subject to the element limit; shrinking retains capacity. Time O(k) for k changed elements, worst O(n + k) with growth; auxiliary space O(1), growth space O(n + k).

```text
DynamicArray.resize(self: DynamicArray<String>, size: Int64, fill: String) -> Unit
```

Change length, appending fill values or removing trailing elements. Growth chooses max(required, doubled capacity), subject to the element limit; shrinking retains capacity. Time O(k) for k changed elements, worst O(n + k) with growth; auxiliary space O(k + B) when staging k additions with B copied String bytes, growth space O(n + k + retained/copied String bytes). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.resize(self: DynamicArray<Quantity<"1">>, size: Int64, fill: Quantity<"1">) -> Unit
DynamicArray.resize(self: DynamicArray<Quantity<m>>, size: Int64, fill: Quantity<m>) -> Unit
DynamicArray.resize(self: DynamicArray<Quantity<cm>>, size: Int64, fill: Quantity<cm>) -> Unit
DynamicArray.resize(self: DynamicArray<Quantity<mm>>, size: Int64, fill: Quantity<mm>) -> Unit
DynamicArray.resize(self: DynamicArray<Quantity<km>>, size: Int64, fill: Quantity<km>) -> Unit
DynamicArray.resize(self: DynamicArray<Quantity<s>>, size: Int64, fill: Quantity<s>) -> Unit
DynamicArray.resize(self: DynamicArray<Quantity<h>>, size: Int64, fill: Quantity<h>) -> Unit
DynamicArray.resize(self: DynamicArray<Quantity<"m/s">>, size: Int64, fill: Quantity<"m/s">) -> Unit
DynamicArray.resize(self: DynamicArray<Quantity<"km/h">>, size: Int64, fill: Quantity<"km/h">) -> Unit
DynamicArray.resize(self: DynamicArray<Quantity<N>>, size: Int64, fill: Quantity<N>) -> Unit
DynamicArray.resize(self: DynamicArray<Quantity<"N/m">>, size: Int64, fill: Quantity<"N/m">) -> Unit
DynamicArray.resize(self: DynamicArray<Point<degC>>, size: Int64, fill: Point<degC>) -> Unit
DynamicArray.resize(self: DynamicArray<Point<K>>, size: Int64, fill: Point<K>) -> Unit
DynamicArray.resize(self: DynamicArray<Point<degF>>, size: Int64, fill: Point<degF>) -> Unit
DynamicArray.resize(self: DynamicArray<Quantity<delta_degC>>, size: Int64, fill: Quantity<delta_degC>) -> Unit
DynamicArray.resize(self: DynamicArray<Quantity<delta_K>>, size: Int64, fill: Quantity<delta_K>) -> Unit
DynamicArray.resize(self: DynamicArray<Quantity<delta_degF>>, size: Int64, fill: Quantity<delta_degF>) -> Unit
DynamicArray.resize(self: DynamicArray<Quantity<kg>>, size: Int64, fill: Quantity<kg>) -> Unit
DynamicArray.resize(self: DynamicArray<Quantity<J>>, size: Int64, fill: Quantity<J>) -> Unit
DynamicArray.resize(self: DynamicArray<Quantity<kWh>>, size: Int64, fill: Quantity<kWh>) -> Unit
DynamicArray.resize(self: DynamicArray<Quantity<W>>, size: Int64, fill: Quantity<W>) -> Unit
DynamicArray.resize(self: DynamicArray<Quantity<kW>>, size: Int64, fill: Quantity<kW>) -> Unit
DynamicArray.resize(self: DynamicArray<Quantity<Pa>>, size: Int64, fill: Quantity<Pa>) -> Unit
```

Change length, appending fill values or removing trailing elements. Growth chooses max(required, doubled capacity), subject to the element limit; shrinking retains capacity. Time O(k) for k changed elements, worst O(n + k) with growth; auxiliary space O(1), growth space O(n + k). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.reverse

```text
DynamicArray.reverse(self: DynamicArray<Int8>) -> Unit
DynamicArray.reverse(self: DynamicArray<UInt8>) -> Unit
DynamicArray.reverse(self: DynamicArray<Int16>) -> Unit
DynamicArray.reverse(self: DynamicArray<UInt16>) -> Unit
DynamicArray.reverse(self: DynamicArray<Int32>) -> Unit
DynamicArray.reverse(self: DynamicArray<UInt32>) -> Unit
DynamicArray.reverse(self: DynamicArray<Int64>) -> Unit
DynamicArray.reverse(self: DynamicArray<UInt64>) -> Unit
DynamicArray.reverse(self: DynamicArray<Float32>) -> Unit
DynamicArray.reverse(self: DynamicArray<Float64>) -> Unit
DynamicArray.reverse(self: DynamicArray<Decimal>) -> Unit
DynamicArray.reverse(self: DynamicArray<Bool>) -> Unit
```

Reverse elements in place and update sorted metadata. Length/capacity stay unchanged. Time O(n); auxiliary space O(1).

```text
DynamicArray.reverse(self: DynamicArray<String>) -> Unit
```

Reverse elements in place and update sorted metadata. Length/capacity stay unchanged. Time O(n); auxiliary space O(1). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.reverse(self: DynamicArray<Quantity<"1">>) -> Unit
DynamicArray.reverse(self: DynamicArray<Quantity<m>>) -> Unit
DynamicArray.reverse(self: DynamicArray<Quantity<cm>>) -> Unit
DynamicArray.reverse(self: DynamicArray<Quantity<mm>>) -> Unit
DynamicArray.reverse(self: DynamicArray<Quantity<km>>) -> Unit
DynamicArray.reverse(self: DynamicArray<Quantity<s>>) -> Unit
DynamicArray.reverse(self: DynamicArray<Quantity<h>>) -> Unit
DynamicArray.reverse(self: DynamicArray<Quantity<"m/s">>) -> Unit
DynamicArray.reverse(self: DynamicArray<Quantity<"km/h">>) -> Unit
DynamicArray.reverse(self: DynamicArray<Quantity<N>>) -> Unit
DynamicArray.reverse(self: DynamicArray<Quantity<"N/m">>) -> Unit
DynamicArray.reverse(self: DynamicArray<Point<degC>>) -> Unit
DynamicArray.reverse(self: DynamicArray<Point<K>>) -> Unit
DynamicArray.reverse(self: DynamicArray<Point<degF>>) -> Unit
DynamicArray.reverse(self: DynamicArray<Quantity<delta_degC>>) -> Unit
DynamicArray.reverse(self: DynamicArray<Quantity<delta_K>>) -> Unit
DynamicArray.reverse(self: DynamicArray<Quantity<delta_degF>>) -> Unit
DynamicArray.reverse(self: DynamicArray<Quantity<kg>>) -> Unit
DynamicArray.reverse(self: DynamicArray<Quantity<J>>) -> Unit
DynamicArray.reverse(self: DynamicArray<Quantity<kWh>>) -> Unit
DynamicArray.reverse(self: DynamicArray<Quantity<W>>) -> Unit
DynamicArray.reverse(self: DynamicArray<Quantity<kW>>) -> Unit
DynamicArray.reverse(self: DynamicArray<Quantity<Pa>>) -> Unit
```

Reverse elements in place and update sorted metadata. Length/capacity stay unchanged. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.scale

```text
DynamicArray.scale(self: DynamicArray<Int8>, factor: Int8) -> DynamicArray<Int8>
DynamicArray.scale(self: DynamicArray<UInt8>, factor: UInt8) -> DynamicArray<UInt8>
DynamicArray.scale(self: DynamicArray<Int16>, factor: Int16) -> DynamicArray<Int16>
DynamicArray.scale(self: DynamicArray<UInt16>, factor: UInt16) -> DynamicArray<UInt16>
DynamicArray.scale(self: DynamicArray<Int32>, factor: Int32) -> DynamicArray<Int32>
DynamicArray.scale(self: DynamicArray<UInt32>, factor: UInt32) -> DynamicArray<UInt32>
DynamicArray.scale(self: DynamicArray<Int64>, factor: Int64) -> DynamicArray<Int64>
DynamicArray.scale(self: DynamicArray<UInt64>, factor: UInt64) -> DynamicArray<UInt64>
```

Return a new typed array multiplied by the scalar factor. The receiver is unchanged. Time O(n); allocated output space O(n). Integer arithmetic overflow raises R3001.

```text
DynamicArray.scale(self: DynamicArray<Float32>, factor: Float32) -> DynamicArray<Float32>
```

Return a new typed array multiplied by the scalar factor. The receiver is unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
DynamicArray.scale(self: DynamicArray<Float64>, factor: Float64) -> DynamicArray<Float64>
```

Return a new typed array multiplied by the scalar factor. The receiver is unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001.

```text
DynamicArray.scale(self: DynamicArray<Decimal>, factor: Decimal) -> DynamicArray<Decimal>
```

Return a new typed array multiplied by the scalar factor. The receiver is unchanged. Time O(n); allocated output space O(n). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
DynamicArray.scale(self: DynamicArray<Quantity<"1">>, factor: Float64) -> DynamicArray<Quantity<"1">>
DynamicArray.scale(self: DynamicArray<Quantity<m>>, factor: Float64) -> DynamicArray<Quantity<m>>
DynamicArray.scale(self: DynamicArray<Quantity<cm>>, factor: Float64) -> DynamicArray<Quantity<cm>>
DynamicArray.scale(self: DynamicArray<Quantity<mm>>, factor: Float64) -> DynamicArray<Quantity<mm>>
DynamicArray.scale(self: DynamicArray<Quantity<km>>, factor: Float64) -> DynamicArray<Quantity<km>>
DynamicArray.scale(self: DynamicArray<Quantity<s>>, factor: Float64) -> DynamicArray<Quantity<s>>
DynamicArray.scale(self: DynamicArray<Quantity<h>>, factor: Float64) -> DynamicArray<Quantity<h>>
DynamicArray.scale(self: DynamicArray<Quantity<"m/s">>, factor: Float64) -> DynamicArray<Quantity<"m/s">>
DynamicArray.scale(self: DynamicArray<Quantity<"km/h">>, factor: Float64) -> DynamicArray<Quantity<"km/h">>
DynamicArray.scale(self: DynamicArray<Quantity<N>>, factor: Float64) -> DynamicArray<Quantity<N>>
DynamicArray.scale(self: DynamicArray<Quantity<"N/m">>, factor: Float64) -> DynamicArray<Quantity<"N/m">>
DynamicArray.scale(self: DynamicArray<Quantity<delta_degC>>, factor: Float64) -> DynamicArray<Quantity<delta_degC>>
DynamicArray.scale(self: DynamicArray<Quantity<delta_K>>, factor: Float64) -> DynamicArray<Quantity<delta_K>>
DynamicArray.scale(self: DynamicArray<Quantity<delta_degF>>, factor: Float64) -> DynamicArray<Quantity<delta_degF>>
DynamicArray.scale(self: DynamicArray<Quantity<kg>>, factor: Float64) -> DynamicArray<Quantity<kg>>
DynamicArray.scale(self: DynamicArray<Quantity<J>>, factor: Float64) -> DynamicArray<Quantity<J>>
DynamicArray.scale(self: DynamicArray<Quantity<kWh>>, factor: Float64) -> DynamicArray<Quantity<kWh>>
DynamicArray.scale(self: DynamicArray<Quantity<W>>, factor: Float64) -> DynamicArray<Quantity<W>>
DynamicArray.scale(self: DynamicArray<Quantity<kW>>, factor: Float64) -> DynamicArray<Quantity<kW>>
DynamicArray.scale(self: DynamicArray<Quantity<Pa>>, factor: Float64) -> DynamicArray<Quantity<Pa>>
```

Return a fresh same-unit buffer scaled by a finite Float64; point scaling is unavailable. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.set

```text
DynamicArray.set(self: DynamicArray<Int8>, index: Int64, value: Int8) -> Unit
DynamicArray.set(self: DynamicArray<UInt8>, index: Int64, value: UInt8) -> Unit
DynamicArray.set(self: DynamicArray<Int16>, index: Int64, value: Int16) -> Unit
DynamicArray.set(self: DynamicArray<UInt16>, index: Int64, value: UInt16) -> Unit
DynamicArray.set(self: DynamicArray<Int32>, index: Int64, value: Int32) -> Unit
DynamicArray.set(self: DynamicArray<UInt32>, index: Int64, value: UInt32) -> Unit
DynamicArray.set(self: DynamicArray<Int64>, index: Int64, value: Int64) -> Unit
DynamicArray.set(self: DynamicArray<UInt64>, index: Int64, value: UInt64) -> Unit
DynamicArray.set(self: DynamicArray<Float32>, index: Int64, value: Float32) -> Unit
DynamicArray.set(self: DynamicArray<Float64>, index: Int64, value: Float64) -> Unit
DynamicArray.set(self: DynamicArray<Decimal>, index: Int64, value: Decimal) -> Unit
DynamicArray.set(self: DynamicArray<Bool>, index: Int64, value: Bool) -> Unit
```

Replace an existing element, updating exact sorted metadata from adjacent comparisons. Invalid indices, dtype mismatches, or nonfinite Float64 values fail before mutation. Time O(1); auxiliary space O(1).

```text
DynamicArray.set(self: DynamicArray<String>, index: Int64, value: String) -> Unit
```

Replace an existing element, updating exact sorted metadata from adjacent comparisons. Invalid indices, dtype mismatches, or nonfinite Float64 values fail before mutation. Time O(1); auxiliary space O(1). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.set(self: DynamicArray<Quantity<"1">>, index: Int64, value: Quantity<"1">) -> Unit
DynamicArray.set(self: DynamicArray<Quantity<m>>, index: Int64, value: Quantity<m>) -> Unit
DynamicArray.set(self: DynamicArray<Quantity<cm>>, index: Int64, value: Quantity<cm>) -> Unit
DynamicArray.set(self: DynamicArray<Quantity<mm>>, index: Int64, value: Quantity<mm>) -> Unit
DynamicArray.set(self: DynamicArray<Quantity<km>>, index: Int64, value: Quantity<km>) -> Unit
DynamicArray.set(self: DynamicArray<Quantity<s>>, index: Int64, value: Quantity<s>) -> Unit
DynamicArray.set(self: DynamicArray<Quantity<h>>, index: Int64, value: Quantity<h>) -> Unit
DynamicArray.set(self: DynamicArray<Quantity<"m/s">>, index: Int64, value: Quantity<"m/s">) -> Unit
DynamicArray.set(self: DynamicArray<Quantity<"km/h">>, index: Int64, value: Quantity<"km/h">) -> Unit
DynamicArray.set(self: DynamicArray<Quantity<N>>, index: Int64, value: Quantity<N>) -> Unit
DynamicArray.set(self: DynamicArray<Quantity<"N/m">>, index: Int64, value: Quantity<"N/m">) -> Unit
DynamicArray.set(self: DynamicArray<Point<degC>>, index: Int64, value: Point<degC>) -> Unit
DynamicArray.set(self: DynamicArray<Point<K>>, index: Int64, value: Point<K>) -> Unit
DynamicArray.set(self: DynamicArray<Point<degF>>, index: Int64, value: Point<degF>) -> Unit
DynamicArray.set(self: DynamicArray<Quantity<delta_degC>>, index: Int64, value: Quantity<delta_degC>) -> Unit
DynamicArray.set(self: DynamicArray<Quantity<delta_K>>, index: Int64, value: Quantity<delta_K>) -> Unit
DynamicArray.set(self: DynamicArray<Quantity<delta_degF>>, index: Int64, value: Quantity<delta_degF>) -> Unit
DynamicArray.set(self: DynamicArray<Quantity<kg>>, index: Int64, value: Quantity<kg>) -> Unit
DynamicArray.set(self: DynamicArray<Quantity<J>>, index: Int64, value: Quantity<J>) -> Unit
DynamicArray.set(self: DynamicArray<Quantity<kWh>>, index: Int64, value: Quantity<kWh>) -> Unit
DynamicArray.set(self: DynamicArray<Quantity<W>>, index: Int64, value: Quantity<W>) -> Unit
DynamicArray.set(self: DynamicArray<Quantity<kW>>, index: Int64, value: Quantity<kW>) -> Unit
DynamicArray.set(self: DynamicArray<Quantity<Pa>>, index: Int64, value: Quantity<Pa>) -> Unit
```

Replace an existing element, updating exact sorted metadata from adjacent comparisons. Invalid indices, dtype mismatches, or nonfinite Float64 values fail before mutation. Time O(1); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.slice

```text
DynamicArray.slice(self: DynamicArray<Int8>, start: Int64, stop: Int64) -> DynamicArray<Int8>
DynamicArray.slice(self: DynamicArray<UInt8>, start: Int64, stop: Int64) -> DynamicArray<UInt8>
DynamicArray.slice(self: DynamicArray<Int16>, start: Int64, stop: Int64) -> DynamicArray<Int16>
DynamicArray.slice(self: DynamicArray<UInt16>, start: Int64, stop: Int64) -> DynamicArray<UInt16>
DynamicArray.slice(self: DynamicArray<Int32>, start: Int64, stop: Int64) -> DynamicArray<Int32>
DynamicArray.slice(self: DynamicArray<UInt32>, start: Int64, stop: Int64) -> DynamicArray<UInt32>
DynamicArray.slice(self: DynamicArray<Int64>, start: Int64, stop: Int64) -> DynamicArray<Int64>
DynamicArray.slice(self: DynamicArray<UInt64>, start: Int64, stop: Int64) -> DynamicArray<UInt64>
DynamicArray.slice(self: DynamicArray<Float32>, start: Int64, stop: Int64) -> DynamicArray<Float32>
DynamicArray.slice(self: DynamicArray<Float64>, start: Int64, stop: Int64) -> DynamicArray<Float64>
DynamicArray.slice(self: DynamicArray<Decimal>, start: Int64, stop: Int64) -> DynamicArray<Decimal>
DynamicArray.slice(self: DynamicArray<Bool>, start: Int64, stop: Int64) -> DynamicArray<Bool>
```

Copy the half-open range [start, stop) into an independent same-kind, same-dtype array of length/capacity k. Time O(k); allocated output space O(k).

```text
DynamicArray.slice(self: DynamicArray<String>, start: Int64, stop: Int64) -> DynamicArray<String>
```

Copy the half-open range [start, stop) into an independent same-kind, same-dtype array of length/capacity k. Time O(k); allocated output space O(k). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.slice(self: DynamicArray<Quantity<"1">>, start: Int64, stop: Int64) -> DynamicArray<Quantity<"1">>
DynamicArray.slice(self: DynamicArray<Quantity<m>>, start: Int64, stop: Int64) -> DynamicArray<Quantity<m>>
DynamicArray.slice(self: DynamicArray<Quantity<cm>>, start: Int64, stop: Int64) -> DynamicArray<Quantity<cm>>
DynamicArray.slice(self: DynamicArray<Quantity<mm>>, start: Int64, stop: Int64) -> DynamicArray<Quantity<mm>>
DynamicArray.slice(self: DynamicArray<Quantity<km>>, start: Int64, stop: Int64) -> DynamicArray<Quantity<km>>
DynamicArray.slice(self: DynamicArray<Quantity<s>>, start: Int64, stop: Int64) -> DynamicArray<Quantity<s>>
DynamicArray.slice(self: DynamicArray<Quantity<h>>, start: Int64, stop: Int64) -> DynamicArray<Quantity<h>>
DynamicArray.slice(self: DynamicArray<Quantity<"m/s">>, start: Int64, stop: Int64) -> DynamicArray<Quantity<"m/s">>
DynamicArray.slice(self: DynamicArray<Quantity<"km/h">>, start: Int64, stop: Int64) -> DynamicArray<Quantity<"km/h">>
DynamicArray.slice(self: DynamicArray<Quantity<N>>, start: Int64, stop: Int64) -> DynamicArray<Quantity<N>>
DynamicArray.slice(self: DynamicArray<Quantity<"N/m">>, start: Int64, stop: Int64) -> DynamicArray<Quantity<"N/m">>
DynamicArray.slice(self: DynamicArray<Point<degC>>, start: Int64, stop: Int64) -> DynamicArray<Point<degC>>
DynamicArray.slice(self: DynamicArray<Point<K>>, start: Int64, stop: Int64) -> DynamicArray<Point<K>>
DynamicArray.slice(self: DynamicArray<Point<degF>>, start: Int64, stop: Int64) -> DynamicArray<Point<degF>>
DynamicArray.slice(self: DynamicArray<Quantity<delta_degC>>, start: Int64, stop: Int64) -> DynamicArray<Quantity<delta_degC>>
DynamicArray.slice(self: DynamicArray<Quantity<delta_K>>, start: Int64, stop: Int64) -> DynamicArray<Quantity<delta_K>>
DynamicArray.slice(self: DynamicArray<Quantity<delta_degF>>, start: Int64, stop: Int64) -> DynamicArray<Quantity<delta_degF>>
DynamicArray.slice(self: DynamicArray<Quantity<kg>>, start: Int64, stop: Int64) -> DynamicArray<Quantity<kg>>
DynamicArray.slice(self: DynamicArray<Quantity<J>>, start: Int64, stop: Int64) -> DynamicArray<Quantity<J>>
DynamicArray.slice(self: DynamicArray<Quantity<kWh>>, start: Int64, stop: Int64) -> DynamicArray<Quantity<kWh>>
DynamicArray.slice(self: DynamicArray<Quantity<W>>, start: Int64, stop: Int64) -> DynamicArray<Quantity<W>>
DynamicArray.slice(self: DynamicArray<Quantity<kW>>, start: Int64, stop: Int64) -> DynamicArray<Quantity<kW>>
DynamicArray.slice(self: DynamicArray<Quantity<Pa>>, start: Int64, stop: Int64) -> DynamicArray<Quantity<Pa>>
```

Copy the half-open range [start, stop) into an independent same-kind, same-dtype array of length/capacity k. Time O(k); allocated output space O(k). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.snapshot

```text
DynamicArray.snapshot(self: DynamicArray<Int8>) -> FrozenArray<Int8>
```

Copy live elements once into an immutable FrozenArray<Int8>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
DynamicArray.snapshot(self: DynamicArray<UInt8>) -> FrozenArray<UInt8>
```

Copy live elements once into an immutable FrozenArray<UInt8>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
DynamicArray.snapshot(self: DynamicArray<Int16>) -> FrozenArray<Int16>
```

Copy live elements once into an immutable FrozenArray<Int16>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
DynamicArray.snapshot(self: DynamicArray<UInt16>) -> FrozenArray<UInt16>
```

Copy live elements once into an immutable FrozenArray<UInt16>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
DynamicArray.snapshot(self: DynamicArray<Int32>) -> FrozenArray<Int32>
```

Copy live elements once into an immutable FrozenArray<Int32>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
DynamicArray.snapshot(self: DynamicArray<UInt32>) -> FrozenArray<UInt32>
```

Copy live elements once into an immutable FrozenArray<UInt32>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
DynamicArray.snapshot(self: DynamicArray<Int64>) -> FrozenArray<Int64>
```

Copy live elements once into an immutable FrozenArray<Int64>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
DynamicArray.snapshot(self: DynamicArray<UInt64>) -> FrozenArray<UInt64>
```

Copy live elements once into an immutable FrozenArray<UInt64>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
DynamicArray.snapshot(self: DynamicArray<Float32>) -> FrozenArray<Float32>
```

Copy live elements once into an immutable FrozenArray<Float32>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
DynamicArray.snapshot(self: DynamicArray<Float64>) -> FrozenArray<Float64>
```

Copy live elements once into an immutable FrozenArray<Float64>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
DynamicArray.snapshot(self: DynamicArray<Decimal>) -> FrozenArray<Decimal>
```

Copy live elements once into an immutable FrozenArray<Decimal>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Decimal transport preserves scale and signed zero in canonical 24-byte slots. Receiving frozen Decimal storage uses owned immutable handles, with no shared-page import claim. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

## DynamicArray.sort

```text
DynamicArray.sort(self: DynamicArray<Int8>) -> Unit
DynamicArray.sort(self: DynamicArray<UInt8>) -> Unit
DynamicArray.sort(self: DynamicArray<Int16>) -> Unit
DynamicArray.sort(self: DynamicArray<UInt16>) -> Unit
DynamicArray.sort(self: DynamicArray<Int32>) -> Unit
DynamicArray.sort(self: DynamicArray<UInt32>) -> Unit
DynamicArray.sort(self: DynamicArray<Int64>) -> Unit
DynamicArray.sort(self: DynamicArray<UInt64>) -> Unit
DynamicArray.sort(self: DynamicArray<Float32>) -> Unit
DynamicArray.sort(self: DynamicArray<Float64>) -> Unit
DynamicArray.sort(self: DynamicArray<Decimal>) -> Unit
DynamicArray.sort(self: DynamicArray<Bool>) -> Unit
```

Sort in place ascending with heapsort; unstable for equal values. Numeric arrays use their declared dtype, Strings compare case sensitively, and Bools order false before true. Time O(n log n) comparisons; auxiliary space O(1).

```text
DynamicArray.sort(self: DynamicArray<String>) -> Unit
```

Sort in place ascending with heapsort; unstable for equal values. Numeric arrays use their declared dtype, Strings compare case sensitively, and Bools order false before true. Time O(n log n) comparisons; auxiliary space O(1). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.sort(self: DynamicArray<Quantity<"1">>) -> Unit
DynamicArray.sort(self: DynamicArray<Quantity<m>>) -> Unit
DynamicArray.sort(self: DynamicArray<Quantity<cm>>) -> Unit
DynamicArray.sort(self: DynamicArray<Quantity<mm>>) -> Unit
DynamicArray.sort(self: DynamicArray<Quantity<km>>) -> Unit
DynamicArray.sort(self: DynamicArray<Quantity<s>>) -> Unit
DynamicArray.sort(self: DynamicArray<Quantity<h>>) -> Unit
DynamicArray.sort(self: DynamicArray<Quantity<"m/s">>) -> Unit
DynamicArray.sort(self: DynamicArray<Quantity<"km/h">>) -> Unit
DynamicArray.sort(self: DynamicArray<Quantity<N>>) -> Unit
DynamicArray.sort(self: DynamicArray<Quantity<"N/m">>) -> Unit
DynamicArray.sort(self: DynamicArray<Point<degC>>) -> Unit
DynamicArray.sort(self: DynamicArray<Point<K>>) -> Unit
DynamicArray.sort(self: DynamicArray<Point<degF>>) -> Unit
DynamicArray.sort(self: DynamicArray<Quantity<delta_degC>>) -> Unit
DynamicArray.sort(self: DynamicArray<Quantity<delta_K>>) -> Unit
DynamicArray.sort(self: DynamicArray<Quantity<delta_degF>>) -> Unit
DynamicArray.sort(self: DynamicArray<Quantity<kg>>) -> Unit
DynamicArray.sort(self: DynamicArray<Quantity<J>>) -> Unit
DynamicArray.sort(self: DynamicArray<Quantity<kWh>>) -> Unit
DynamicArray.sort(self: DynamicArray<Quantity<W>>) -> Unit
DynamicArray.sort(self: DynamicArray<Quantity<kW>>) -> Unit
DynamicArray.sort(self: DynamicArray<Quantity<Pa>>) -> Unit
```

Sort in place ascending with heapsort; unstable for equal values. Numeric arrays use their declared dtype, Strings compare case sensitively, and Bools order false before true. Time O(n log n) comparisons; auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.std

```text
DynamicArray.std(self: DynamicArray<Int8>) -> Float64
DynamicArray.std(self: DynamicArray<UInt8>) -> Float64
DynamicArray.std(self: DynamicArray<Int16>) -> Float64
DynamicArray.std(self: DynamicArray<UInt16>) -> Float64
DynamicArray.std(self: DynamicArray<Int32>) -> Float64
DynamicArray.std(self: DynamicArray<UInt32>) -> Float64
DynamicArray.std(self: DynamicArray<Int64>) -> Float64
DynamicArray.std(self: DynamicArray<UInt64>) -> Float64
```

Return population standard deviation (ddof=0) as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Integer values are converted to Float64 and may round beyond 2^53; nonfinite results raise R3001.

```text
DynamicArray.std(self: DynamicArray<Float32>) -> Float64
```

Return population standard deviation (ddof=0) as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
DynamicArray.std(self: DynamicArray<Float64>) -> Float64
```

Return population standard deviation (ddof=0) as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001.

```text
DynamicArray.std(self: DynamicArray<Quantity<"1">>) -> Quantity<"1">
DynamicArray.std(self: DynamicArray<Quantity<m>>) -> Quantity<m>
DynamicArray.std(self: DynamicArray<Quantity<cm>>) -> Quantity<cm>
DynamicArray.std(self: DynamicArray<Quantity<mm>>) -> Quantity<mm>
DynamicArray.std(self: DynamicArray<Quantity<km>>) -> Quantity<km>
DynamicArray.std(self: DynamicArray<Quantity<s>>) -> Quantity<s>
DynamicArray.std(self: DynamicArray<Quantity<h>>) -> Quantity<h>
DynamicArray.std(self: DynamicArray<Quantity<"m/s">>) -> Quantity<"m/s">
DynamicArray.std(self: DynamicArray<Quantity<"km/h">>) -> Quantity<"km/h">
DynamicArray.std(self: DynamicArray<Quantity<N>>) -> Quantity<N>
DynamicArray.std(self: DynamicArray<Quantity<"N/m">>) -> Quantity<"N/m">
DynamicArray.std(self: DynamicArray<Point<degC>>) -> Quantity<delta_degC>
DynamicArray.std(self: DynamicArray<Point<K>>) -> Quantity<delta_K>
DynamicArray.std(self: DynamicArray<Point<degF>>) -> Quantity<delta_degF>
DynamicArray.std(self: DynamicArray<Quantity<delta_degC>>) -> Quantity<delta_degC>
DynamicArray.std(self: DynamicArray<Quantity<delta_K>>) -> Quantity<delta_K>
DynamicArray.std(self: DynamicArray<Quantity<delta_degF>>) -> Quantity<delta_degF>
DynamicArray.std(self: DynamicArray<Quantity<kg>>) -> Quantity<kg>
DynamicArray.std(self: DynamicArray<Quantity<J>>) -> Quantity<J>
DynamicArray.std(self: DynamicArray<Quantity<kWh>>) -> Quantity<kWh>
DynamicArray.std(self: DynamicArray<Quantity<W>>) -> Quantity<W>
DynamicArray.std(self: DynamicArray<Quantity<kW>>) -> Quantity<kW>
DynamicArray.std(self: DynamicArray<Quantity<Pa>>) -> Quantity<Pa>
```

Return population standard deviation in the original quantity unit or the Point difference unit; empty arrays fail. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.sub

```text
DynamicArray.sub(self: DynamicArray<Int8>, other: DynamicArray<Int8>) -> DynamicArray<Int8>
DynamicArray.sub(self: DynamicArray<UInt8>, other: DynamicArray<UInt8>) -> DynamicArray<UInt8>
DynamicArray.sub(self: DynamicArray<Int16>, other: DynamicArray<Int16>) -> DynamicArray<Int16>
DynamicArray.sub(self: DynamicArray<UInt16>, other: DynamicArray<UInt16>) -> DynamicArray<UInt16>
DynamicArray.sub(self: DynamicArray<Int32>, other: DynamicArray<Int32>) -> DynamicArray<Int32>
DynamicArray.sub(self: DynamicArray<UInt32>, other: DynamicArray<UInt32>) -> DynamicArray<UInt32>
DynamicArray.sub(self: DynamicArray<Int64>, other: DynamicArray<Int64>) -> DynamicArray<Int64>
DynamicArray.sub(self: DynamicArray<UInt64>, other: DynamicArray<UInt64>) -> DynamicArray<UInt64>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Integer arithmetic overflow raises R3001.

```text
DynamicArray.sub(self: DynamicArray<Float32>, other: DynamicArray<Float32>) -> DynamicArray<Float32>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
DynamicArray.sub(self: DynamicArray<Float64>, other: DynamicArray<Float64>) -> DynamicArray<Float64>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001.

```text
DynamicArray.sub(self: DynamicArray<Decimal>, other: DynamicArray<Decimal>) -> DynamicArray<Decimal>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
DynamicArray.sub(self: DynamicArray<Quantity<"1">>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Quantity<m>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Quantity<cm>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Quantity<mm>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Quantity<km>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Quantity<s>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Quantity<h>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Quantity<"m/s">>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Quantity<"km/h">>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Quantity<N>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Quantity<"N/m">>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Point<degC>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Point<K>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Point<degF>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Quantity<delta_degC>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Quantity<delta_K>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Quantity<delta_degF>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Quantity<kg>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Quantity<J>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Quantity<kWh>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Quantity<W>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Quantity<kW>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
DynamicArray.sub(self: DynamicArray<Quantity<Pa>>, other: DynamicArray<QuantityOrPoint<unit>>) -> DynamicArray<physical_result>
```

Return fresh elementwise physical arithmetic of equal-length buffers; affine point rules and registered derived dimensions determine the result type. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.sum

```text
DynamicArray.sum(self: DynamicArray<Int8>) -> Int8
DynamicArray.sum(self: DynamicArray<UInt8>) -> UInt8
DynamicArray.sum(self: DynamicArray<Int16>) -> Int16
DynamicArray.sum(self: DynamicArray<UInt16>) -> UInt16
DynamicArray.sum(self: DynamicArray<Int32>) -> Int32
DynamicArray.sum(self: DynamicArray<UInt32>) -> UInt32
DynamicArray.sum(self: DynamicArray<Int64>) -> Int64
DynamicArray.sum(self: DynamicArray<UInt64>) -> UInt64
```

Return the element sum in the declared dtype; an empty sum is zero. Time O(n); auxiliary space O(1). Integer arithmetic overflow raises R3001.

```text
DynamicArray.sum(self: DynamicArray<Float32>) -> Float32
```

Return the element sum in the declared dtype; an empty sum is zero. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
DynamicArray.sum(self: DynamicArray<Float64>) -> Float64
```

Return the element sum in the declared dtype; an empty sum is zero. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001.

```text
DynamicArray.sum(self: DynamicArray<Decimal>) -> Decimal
```

Return the element sum in the declared dtype; an empty sum is zero. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
DynamicArray.sum(self: DynamicArray<Quantity<"1">>) -> Quantity<"1">
DynamicArray.sum(self: DynamicArray<Quantity<m>>) -> Quantity<m>
DynamicArray.sum(self: DynamicArray<Quantity<cm>>) -> Quantity<cm>
DynamicArray.sum(self: DynamicArray<Quantity<mm>>) -> Quantity<mm>
DynamicArray.sum(self: DynamicArray<Quantity<km>>) -> Quantity<km>
DynamicArray.sum(self: DynamicArray<Quantity<s>>) -> Quantity<s>
DynamicArray.sum(self: DynamicArray<Quantity<h>>) -> Quantity<h>
DynamicArray.sum(self: DynamicArray<Quantity<"m/s">>) -> Quantity<"m/s">
DynamicArray.sum(self: DynamicArray<Quantity<"km/h">>) -> Quantity<"km/h">
DynamicArray.sum(self: DynamicArray<Quantity<N>>) -> Quantity<N>
DynamicArray.sum(self: DynamicArray<Quantity<"N/m">>) -> Quantity<"N/m">
DynamicArray.sum(self: DynamicArray<Quantity<delta_degC>>) -> Quantity<delta_degC>
DynamicArray.sum(self: DynamicArray<Quantity<delta_K>>) -> Quantity<delta_K>
DynamicArray.sum(self: DynamicArray<Quantity<delta_degF>>) -> Quantity<delta_degF>
DynamicArray.sum(self: DynamicArray<Quantity<kg>>) -> Quantity<kg>
DynamicArray.sum(self: DynamicArray<Quantity<J>>) -> Quantity<J>
DynamicArray.sum(self: DynamicArray<Quantity<kWh>>) -> Quantity<kWh>
DynamicArray.sum(self: DynamicArray<Quantity<W>>) -> Quantity<W>
DynamicArray.sum(self: DynamicArray<Quantity<kW>>) -> Quantity<kW>
DynamicArray.sum(self: DynamicArray<Quantity<Pa>>) -> Quantity<Pa>
```

Return the sum in the declared quantity unit; an empty sum is zero in that unit. Point sums are unavailable. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.to

```text
DynamicArray.to(self: DynamicArray<Quantity<"1">>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
DynamicArray.to(self: DynamicArray<Quantity<m>>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
DynamicArray.to(self: DynamicArray<Quantity<cm>>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
DynamicArray.to(self: DynamicArray<Quantity<mm>>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
DynamicArray.to(self: DynamicArray<Quantity<km>>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
DynamicArray.to(self: DynamicArray<Quantity<s>>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
DynamicArray.to(self: DynamicArray<Quantity<h>>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
DynamicArray.to(self: DynamicArray<Quantity<"m/s">>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
DynamicArray.to(self: DynamicArray<Quantity<"km/h">>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
DynamicArray.to(self: DynamicArray<Quantity<N>>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
DynamicArray.to(self: DynamicArray<Quantity<"N/m">>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
DynamicArray.to(self: DynamicArray<Point<degC>>, target_unit: String) -> DynamicArray<Point<target_unit>>
DynamicArray.to(self: DynamicArray<Point<K>>, target_unit: String) -> DynamicArray<Point<target_unit>>
DynamicArray.to(self: DynamicArray<Point<degF>>, target_unit: String) -> DynamicArray<Point<target_unit>>
DynamicArray.to(self: DynamicArray<Quantity<delta_degC>>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
DynamicArray.to(self: DynamicArray<Quantity<delta_K>>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
DynamicArray.to(self: DynamicArray<Quantity<delta_degF>>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
DynamicArray.to(self: DynamicArray<Quantity<kg>>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
DynamicArray.to(self: DynamicArray<Quantity<J>>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
DynamicArray.to(self: DynamicArray<Quantity<kWh>>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
DynamicArray.to(self: DynamicArray<Quantity<W>>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
DynamicArray.to(self: DynamicArray<Quantity<kW>>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
DynamicArray.to(self: DynamicArray<Quantity<Pa>>, target_unit: String) -> DynamicArray<Quantity<target_unit>>
```

Convert to a literal compatible target unit in a fresh buffer, including a same-unit request. The receiver and its aliases remain unchanged. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.to_float

```text
DynamicArray.to_float(self: DynamicArray<Int8>) -> DynamicArray<Float64>
DynamicArray.to_float(self: DynamicArray<UInt8>) -> DynamicArray<Float64>
DynamicArray.to_float(self: DynamicArray<Int16>) -> DynamicArray<Float64>
DynamicArray.to_float(self: DynamicArray<UInt16>) -> DynamicArray<Float64>
DynamicArray.to_float(self: DynamicArray<Int32>) -> DynamicArray<Float64>
DynamicArray.to_float(self: DynamicArray<UInt32>) -> DynamicArray<Float64>
DynamicArray.to_float(self: DynamicArray<Int64>) -> DynamicArray<Float64>
DynamicArray.to_float(self: DynamicArray<UInt64>) -> DynamicArray<Float64>
DynamicArray.to_float(self: DynamicArray<Float32>) -> DynamicArray<Float64>
DynamicArray.to_float(self: DynamicArray<Float64>) -> DynamicArray<Float64>
DynamicArray.to_float(self: DynamicArray<Decimal>) -> DynamicArray<Float64>
```

Return an independent same-kind Float64 array. Conversion is explicit and permits binary rounding, including Decimal underflow to zero; finite overflow fails. Time O(n); allocated output space O(n).

## DynamicArray.to_list

```text
DynamicArray.to_list(self: DynamicArray<Int8>) -> List
DynamicArray.to_list(self: DynamicArray<UInt8>) -> List
DynamicArray.to_list(self: DynamicArray<Int16>) -> List
DynamicArray.to_list(self: DynamicArray<UInt16>) -> List
DynamicArray.to_list(self: DynamicArray<Int32>) -> List
DynamicArray.to_list(self: DynamicArray<UInt32>) -> List
DynamicArray.to_list(self: DynamicArray<Int64>) -> List
DynamicArray.to_list(self: DynamicArray<UInt64>) -> List
DynamicArray.to_list(self: DynamicArray<Float32>) -> List
DynamicArray.to_list(self: DynamicArray<Float64>) -> List
DynamicArray.to_list(self: DynamicArray<Decimal>) -> List
DynamicArray.to_list(self: DynamicArray<Bool>) -> List
```

Copy typed elements into a new mixed-value List. The array is unchanged. Time O(n); allocated output space O(n).

```text
DynamicArray.to_list(self: DynamicArray<String>) -> List
```

Copy typed elements into a new mixed-value List. The array is unchanged. Time O(n); allocated output space O(n). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
DynamicArray.to_list(self: DynamicArray<Quantity<"1">>) -> List
DynamicArray.to_list(self: DynamicArray<Quantity<m>>) -> List
DynamicArray.to_list(self: DynamicArray<Quantity<cm>>) -> List
DynamicArray.to_list(self: DynamicArray<Quantity<mm>>) -> List
DynamicArray.to_list(self: DynamicArray<Quantity<km>>) -> List
DynamicArray.to_list(self: DynamicArray<Quantity<s>>) -> List
DynamicArray.to_list(self: DynamicArray<Quantity<h>>) -> List
DynamicArray.to_list(self: DynamicArray<Quantity<"m/s">>) -> List
DynamicArray.to_list(self: DynamicArray<Quantity<"km/h">>) -> List
DynamicArray.to_list(self: DynamicArray<Quantity<N>>) -> List
DynamicArray.to_list(self: DynamicArray<Quantity<"N/m">>) -> List
DynamicArray.to_list(self: DynamicArray<Point<degC>>) -> List
DynamicArray.to_list(self: DynamicArray<Point<K>>) -> List
DynamicArray.to_list(self: DynamicArray<Point<degF>>) -> List
DynamicArray.to_list(self: DynamicArray<Quantity<delta_degC>>) -> List
DynamicArray.to_list(self: DynamicArray<Quantity<delta_K>>) -> List
DynamicArray.to_list(self: DynamicArray<Quantity<delta_degF>>) -> List
DynamicArray.to_list(self: DynamicArray<Quantity<kg>>) -> List
DynamicArray.to_list(self: DynamicArray<Quantity<J>>) -> List
DynamicArray.to_list(self: DynamicArray<Quantity<kWh>>) -> List
DynamicArray.to_list(self: DynamicArray<Quantity<W>>) -> List
DynamicArray.to_list(self: DynamicArray<Quantity<kW>>) -> List
DynamicArray.to_list(self: DynamicArray<Quantity<Pa>>) -> List
```

Copy typed elements into a new mixed-value List. The array is unchanged. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.to_tensor

```text
DynamicArray.to_tensor(self: DynamicArray<Float32>, rows: Int64, cols: Int64) -> Tensor
DynamicArray.to_tensor(self: DynamicArray<Float64>, rows: Int64, cols: Int64) -> Tensor
```

Copy numeric elements in row-major order to a detached Tensor preserving its Float32 or Float64 dtype. Positive rows × cols must equal length. Integer arrays must first call to_float() explicitly. This bridge needs no import; Tensor operations require aner.tensor or another numerical module. Time O(n); allocated output space O(n).

## DynamicArray.unit

```text
DynamicArray.unit(self: DynamicArray<Quantity<"1">>) -> String
DynamicArray.unit(self: DynamicArray<Quantity<m>>) -> String
DynamicArray.unit(self: DynamicArray<Quantity<cm>>) -> String
DynamicArray.unit(self: DynamicArray<Quantity<mm>>) -> String
DynamicArray.unit(self: DynamicArray<Quantity<km>>) -> String
DynamicArray.unit(self: DynamicArray<Quantity<s>>) -> String
DynamicArray.unit(self: DynamicArray<Quantity<h>>) -> String
DynamicArray.unit(self: DynamicArray<Quantity<"m/s">>) -> String
DynamicArray.unit(self: DynamicArray<Quantity<"km/h">>) -> String
DynamicArray.unit(self: DynamicArray<Quantity<N>>) -> String
DynamicArray.unit(self: DynamicArray<Quantity<"N/m">>) -> String
DynamicArray.unit(self: DynamicArray<Point<degC>>) -> String
DynamicArray.unit(self: DynamicArray<Point<K>>) -> String
DynamicArray.unit(self: DynamicArray<Point<degF>>) -> String
DynamicArray.unit(self: DynamicArray<Quantity<delta_degC>>) -> String
DynamicArray.unit(self: DynamicArray<Quantity<delta_K>>) -> String
DynamicArray.unit(self: DynamicArray<Quantity<delta_degF>>) -> String
DynamicArray.unit(self: DynamicArray<Quantity<kg>>) -> String
DynamicArray.unit(self: DynamicArray<Quantity<J>>) -> String
DynamicArray.unit(self: DynamicArray<Quantity<kWh>>) -> String
DynamicArray.unit(self: DynamicArray<Quantity<W>>) -> String
DynamicArray.unit(self: DynamicArray<Quantity<kW>>) -> String
DynamicArray.unit(self: DynamicArray<Quantity<Pa>>) -> String
```

Return the exact declared unit code. Time O(1); bounded output space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.values

```text
DynamicArray.values(self: DynamicArray<Quantity<"1">>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Quantity<m>>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Quantity<cm>>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Quantity<mm>>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Quantity<km>>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Quantity<s>>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Quantity<h>>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Quantity<"m/s">>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Quantity<"km/h">>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Quantity<N>>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Quantity<"N/m">>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Point<degC>>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Point<K>>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Point<degF>>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Quantity<delta_degC>>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Quantity<delta_K>>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Quantity<delta_degF>>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Quantity<kg>>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Quantity<J>>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Quantity<kWh>>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Quantity<W>>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Quantity<kW>>) -> DynamicArray<Float64>
DynamicArray.values(self: DynamicArray<Quantity<Pa>>) -> DynamicArray<Float64>
```

Explicitly project detached Float64 magnitudes in the current unit. This returned buffer has no physical unit; retain unit() separately for exported data. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray.variance

```text
DynamicArray.variance(self: DynamicArray<Int8>) -> Float64
DynamicArray.variance(self: DynamicArray<UInt8>) -> Float64
DynamicArray.variance(self: DynamicArray<Int16>) -> Float64
DynamicArray.variance(self: DynamicArray<UInt16>) -> Float64
DynamicArray.variance(self: DynamicArray<Int32>) -> Float64
DynamicArray.variance(self: DynamicArray<UInt32>) -> Float64
DynamicArray.variance(self: DynamicArray<Int64>) -> Float64
DynamicArray.variance(self: DynamicArray<UInt64>) -> Float64
```

Return population variance (divide by n, ddof=0) as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Integer values are converted to Float64 and may round beyond 2^53; nonfinite results raise R3001.

```text
DynamicArray.variance(self: DynamicArray<Float32>) -> Float64
```

Return population variance (divide by n, ddof=0) as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
DynamicArray.variance(self: DynamicArray<Float64>) -> Float64
```

Return population variance (divide by n, ddof=0) as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001.

```text
DynamicArray.variance(self: DynamicArray<Quantity<"1">>) -> Quantity<"1">
```

Return population variance only when squared dimensions have a registered canonical linear unit; empty arrays fail. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Bool>

```text
DynamicArray<Bool>(capacity: Int64) -> DynamicArray<Bool>
```

Create an empty typed contiguous DynamicArray<Bool> without an import. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Bool slots use 1 byte each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## DynamicArray<Decimal>

```text
DynamicArray<Decimal>(capacity: Int64) -> DynamicArray<Decimal>
```

Create an empty typed contiguous DynamicArray<Decimal> without an import. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Contiguous slots retain immutable Decimal values; slot and bounded coefficient storage count toward the array-heap budget. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## DynamicArray<Float32>

```text
DynamicArray<Float32>(capacity: Int64) -> DynamicArray<Float32>
```

Create an empty typed contiguous DynamicArray<Float32> without an import. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float32 slots use 4 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## DynamicArray<Float64>

```text
DynamicArray<Float64>(capacity: Int64) -> DynamicArray<Float64>
```

Create an empty typed contiguous DynamicArray<Float64> without an import. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## DynamicArray<Int16>

```text
DynamicArray<Int16>(capacity: Int64) -> DynamicArray<Int16>
```

Create an empty typed contiguous DynamicArray<Int16> without an import. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Int16 slots use 2 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## DynamicArray<Int32>

```text
DynamicArray<Int32>(capacity: Int64) -> DynamicArray<Int32>
```

Create an empty typed contiguous DynamicArray<Int32> without an import. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Int32 slots use 4 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## DynamicArray<Int64>

```text
DynamicArray<Int64>(capacity: Int64) -> DynamicArray<Int64>
```

Create an empty typed contiguous DynamicArray<Int64> without an import. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Int64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## DynamicArray<Int8>

```text
DynamicArray<Int8>(capacity: Int64) -> DynamicArray<Int8>
```

Create an empty typed contiguous DynamicArray<Int8> without an import. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Int8 slots use 1 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## DynamicArray<Point<K>>

```text
DynamicArray<Point<K>>(capacity: Int64) -> DynamicArray<Point<K>>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Point<degC>>

```text
DynamicArray<Point<degC>>(capacity: Int64) -> DynamicArray<Point<degC>>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Point<degF>>

```text
DynamicArray<Point<degF>>(capacity: Int64) -> DynamicArray<Point<degF>>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<"1">>

```text
DynamicArray<Quantity<"1">>(capacity: Int64) -> DynamicArray<Quantity<"1">>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<"N/m">>

```text
DynamicArray<Quantity<"N/m">>(capacity: Int64) -> DynamicArray<Quantity<"N/m">>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<"km/h">>

```text
DynamicArray<Quantity<"km/h">>(capacity: Int64) -> DynamicArray<Quantity<"km/h">>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<"m/s">>

```text
DynamicArray<Quantity<"m/s">>(capacity: Int64) -> DynamicArray<Quantity<"m/s">>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<J>>

```text
DynamicArray<Quantity<J>>(capacity: Int64) -> DynamicArray<Quantity<J>>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<N>>

```text
DynamicArray<Quantity<N>>(capacity: Int64) -> DynamicArray<Quantity<N>>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<Pa>>

```text
DynamicArray<Quantity<Pa>>(capacity: Int64) -> DynamicArray<Quantity<Pa>>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<W>>

```text
DynamicArray<Quantity<W>>(capacity: Int64) -> DynamicArray<Quantity<W>>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<cm>>

```text
DynamicArray<Quantity<cm>>(capacity: Int64) -> DynamicArray<Quantity<cm>>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<delta_K>>

```text
DynamicArray<Quantity<delta_K>>(capacity: Int64) -> DynamicArray<Quantity<delta_K>>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<delta_degC>>

```text
DynamicArray<Quantity<delta_degC>>(capacity: Int64) -> DynamicArray<Quantity<delta_degC>>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<delta_degF>>

```text
DynamicArray<Quantity<delta_degF>>(capacity: Int64) -> DynamicArray<Quantity<delta_degF>>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<h>>

```text
DynamicArray<Quantity<h>>(capacity: Int64) -> DynamicArray<Quantity<h>>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<kW>>

```text
DynamicArray<Quantity<kW>>(capacity: Int64) -> DynamicArray<Quantity<kW>>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<kWh>>

```text
DynamicArray<Quantity<kWh>>(capacity: Int64) -> DynamicArray<Quantity<kWh>>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<kg>>

```text
DynamicArray<Quantity<kg>>(capacity: Int64) -> DynamicArray<Quantity<kg>>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<km>>

```text
DynamicArray<Quantity<km>>(capacity: Int64) -> DynamicArray<Quantity<km>>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<m>>

```text
DynamicArray<Quantity<m>>(capacity: Int64) -> DynamicArray<Quantity<m>>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<mm>>

```text
DynamicArray<Quantity<mm>>(capacity: Int64) -> DynamicArray<Quantity<mm>>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<Quantity<s>>

```text
DynamicArray<Quantity<s>>(capacity: Int64) -> DynamicArray<Quantity<s>>
```

Create an empty typed contiguous DynamicArray<Float64> with aner.units. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## DynamicArray<String>

```text
DynamicArray<String>(capacity: Int64) -> DynamicArray<String>
```

Create an empty typed contiguous DynamicArray<String> without an import. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Contiguous String slots own their UTF-8 text; String payload bytes add storage. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## DynamicArray<UInt16>

```text
DynamicArray<UInt16>(capacity: Int64) -> DynamicArray<UInt16>
```

Create an empty typed contiguous DynamicArray<UInt16> without an import. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed UInt16 slots use 2 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## DynamicArray<UInt32>

```text
DynamicArray<UInt32>(capacity: Int64) -> DynamicArray<UInt32>
```

Create an empty typed contiguous DynamicArray<UInt32> without an import. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed UInt32 slots use 4 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## DynamicArray<UInt64>

```text
DynamicArray<UInt64>(capacity: Int64) -> DynamicArray<UInt64>
```

Create an empty typed contiguous DynamicArray<UInt64> without an import. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed UInt64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## DynamicArray<UInt8>

```text
DynamicArray<UInt8>(capacity: Int64) -> DynamicArray<UInt8>
```

Create an empty typed contiguous DynamicArray<UInt8> without an import. Explicit capacity reserves slots; len() is 0. Growth doubles capacity (0 → 1), up to 10,000,000; no automatic shrinking. Time O(c) to reserve c slots; allocated space O(c). Native unboxed UInt8 slots use 1 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).
