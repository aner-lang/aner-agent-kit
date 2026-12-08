# Array in Aner 0.1.3

See the requirements of the selected operation.

## Array.add

```text
Array.add(self: Array<Int8>, other: Array<Int8>) -> Array<Int8>
Array.add(self: Array<UInt8>, other: Array<UInt8>) -> Array<UInt8>
Array.add(self: Array<Int16>, other: Array<Int16>) -> Array<Int16>
Array.add(self: Array<UInt16>, other: Array<UInt16>) -> Array<UInt16>
Array.add(self: Array<Int32>, other: Array<Int32>) -> Array<Int32>
Array.add(self: Array<UInt32>, other: Array<UInt32>) -> Array<UInt32>
Array.add(self: Array<Int64>, other: Array<Int64>) -> Array<Int64>
Array.add(self: Array<UInt64>, other: Array<UInt64>) -> Array<UInt64>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Integer arithmetic overflow raises R3001.

```text
Array.add(self: Array<Float32>, other: Array<Float32>) -> Array<Float32>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
Array.add(self: Array<Float64>, other: Array<Float64>) -> Array<Float64>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001.

```text
Array.add(self: Array<Decimal>, other: Array<Decimal>) -> Array<Decimal>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
Array.add(self: Array<Quantity<"1">>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Quantity<m>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Quantity<cm>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Quantity<mm>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Quantity<km>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Quantity<s>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Quantity<h>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Quantity<"m/s">>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Quantity<"km/h">>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Quantity<N>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Quantity<"N/m">>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Point<degC>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Point<K>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Point<degF>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Quantity<delta_degC>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Quantity<delta_K>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Quantity<delta_degF>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Quantity<kg>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Quantity<J>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Quantity<kWh>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Quantity<W>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Quantity<kW>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.add(self: Array<Quantity<Pa>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
```

Return fresh elementwise physical arithmetic of equal-length buffers; affine point rules and registered derived dimensions determine the result type. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.argmax

```text
Array.argmax(self: Array<Int8>) -> Int64
Array.argmax(self: Array<UInt8>) -> Int64
Array.argmax(self: Array<Int16>) -> Int64
Array.argmax(self: Array<UInt16>) -> Int64
Array.argmax(self: Array<Int32>) -> Int64
Array.argmax(self: Array<UInt32>) -> Int64
Array.argmax(self: Array<Int64>) -> Int64
Array.argmax(self: Array<UInt64>) -> Int64
```

Return the first index of the largest element; empty arrays raise R3001. Time O(n); auxiliary space O(1).

```text
Array.argmax(self: Array<Float32>) -> Int64
```

Return the first index of the largest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
Array.argmax(self: Array<Float64>) -> Int64
```

Return the first index of the largest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001.

```text
Array.argmax(self: Array<Decimal>) -> Int64
```

Return the first index of the largest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
Array.argmax(self: Array<Quantity<"1">>) -> Int64
Array.argmax(self: Array<Quantity<m>>) -> Int64
Array.argmax(self: Array<Quantity<cm>>) -> Int64
Array.argmax(self: Array<Quantity<mm>>) -> Int64
Array.argmax(self: Array<Quantity<km>>) -> Int64
Array.argmax(self: Array<Quantity<s>>) -> Int64
Array.argmax(self: Array<Quantity<h>>) -> Int64
Array.argmax(self: Array<Quantity<"m/s">>) -> Int64
Array.argmax(self: Array<Quantity<"km/h">>) -> Int64
Array.argmax(self: Array<Quantity<N>>) -> Int64
Array.argmax(self: Array<Quantity<"N/m">>) -> Int64
Array.argmax(self: Array<Point<degC>>) -> Int64
Array.argmax(self: Array<Point<K>>) -> Int64
Array.argmax(self: Array<Point<degF>>) -> Int64
Array.argmax(self: Array<Quantity<delta_degC>>) -> Int64
Array.argmax(self: Array<Quantity<delta_K>>) -> Int64
Array.argmax(self: Array<Quantity<delta_degF>>) -> Int64
Array.argmax(self: Array<Quantity<kg>>) -> Int64
Array.argmax(self: Array<Quantity<J>>) -> Int64
Array.argmax(self: Array<Quantity<kWh>>) -> Int64
Array.argmax(self: Array<Quantity<W>>) -> Int64
Array.argmax(self: Array<Quantity<kW>>) -> Int64
Array.argmax(self: Array<Quantity<Pa>>) -> Int64
```

Return the first index of the maximum; empty arrays fail. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.argmin

```text
Array.argmin(self: Array<Int8>) -> Int64
Array.argmin(self: Array<UInt8>) -> Int64
Array.argmin(self: Array<Int16>) -> Int64
Array.argmin(self: Array<UInt16>) -> Int64
Array.argmin(self: Array<Int32>) -> Int64
Array.argmin(self: Array<UInt32>) -> Int64
Array.argmin(self: Array<Int64>) -> Int64
Array.argmin(self: Array<UInt64>) -> Int64
```

Return the first index of the smallest element; empty arrays raise R3001. Time O(n); auxiliary space O(1).

```text
Array.argmin(self: Array<Float32>) -> Int64
```

Return the first index of the smallest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
Array.argmin(self: Array<Float64>) -> Int64
```

Return the first index of the smallest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001.

```text
Array.argmin(self: Array<Decimal>) -> Int64
```

Return the first index of the smallest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
Array.argmin(self: Array<Quantity<"1">>) -> Int64
Array.argmin(self: Array<Quantity<m>>) -> Int64
Array.argmin(self: Array<Quantity<cm>>) -> Int64
Array.argmin(self: Array<Quantity<mm>>) -> Int64
Array.argmin(self: Array<Quantity<km>>) -> Int64
Array.argmin(self: Array<Quantity<s>>) -> Int64
Array.argmin(self: Array<Quantity<h>>) -> Int64
Array.argmin(self: Array<Quantity<"m/s">>) -> Int64
Array.argmin(self: Array<Quantity<"km/h">>) -> Int64
Array.argmin(self: Array<Quantity<N>>) -> Int64
Array.argmin(self: Array<Quantity<"N/m">>) -> Int64
Array.argmin(self: Array<Point<degC>>) -> Int64
Array.argmin(self: Array<Point<K>>) -> Int64
Array.argmin(self: Array<Point<degF>>) -> Int64
Array.argmin(self: Array<Quantity<delta_degC>>) -> Int64
Array.argmin(self: Array<Quantity<delta_K>>) -> Int64
Array.argmin(self: Array<Quantity<delta_degF>>) -> Int64
Array.argmin(self: Array<Quantity<kg>>) -> Int64
Array.argmin(self: Array<Quantity<J>>) -> Int64
Array.argmin(self: Array<Quantity<kWh>>) -> Int64
Array.argmin(self: Array<Quantity<W>>) -> Int64
Array.argmin(self: Array<Quantity<kW>>) -> Int64
Array.argmin(self: Array<Quantity<Pa>>) -> Int64
```

Return the first index of the minimum; empty arrays fail. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.astype

```text
Array.astype(self: Array<Int8>, dtype: String) -> Array<dtype>
Array.astype(self: Array<UInt8>, dtype: String) -> Array<dtype>
Array.astype(self: Array<Int16>, dtype: String) -> Array<dtype>
Array.astype(self: Array<UInt16>, dtype: String) -> Array<dtype>
Array.astype(self: Array<Int32>, dtype: String) -> Array<dtype>
Array.astype(self: Array<UInt32>, dtype: String) -> Array<dtype>
Array.astype(self: Array<Int64>, dtype: String) -> Array<dtype>
Array.astype(self: Array<UInt64>, dtype: String) -> Array<dtype>
Array.astype(self: Array<Float32>, dtype: String) -> Array<dtype>
Array.astype(self: Array<Float64>, dtype: String) -> Array<dtype>
```

Explicitly copy to literal Float32/Float64, or from concrete integer elements to Decimal exactly. Binary float to Decimal is unsupported. Rounding and underflow are permitted; nonfinite or out-of-range buffer values fail before publication. Time O(n); result space O(n).

```text
Array.astype(self: Array<Decimal>, dtype: String) -> Array<dtype>
```

Explicitly copy to literal Decimal or Float64 dtype. Decimal copies preserve exact values; Float32 conversion is unsupported. Rounding and underflow are permitted; nonfinite or out-of-range buffer values fail before publication. Time O(n); result space O(n).

## Array.capacity

```text
Array.capacity(self: Array<Int8>) -> Int64
Array.capacity(self: Array<UInt8>) -> Int64
Array.capacity(self: Array<Int16>) -> Int64
Array.capacity(self: Array<UInt16>) -> Int64
Array.capacity(self: Array<Int32>) -> Int64
Array.capacity(self: Array<UInt32>) -> Int64
Array.capacity(self: Array<Int64>) -> Int64
Array.capacity(self: Array<UInt64>) -> Int64
Array.capacity(self: Array<Float32>) -> Int64
Array.capacity(self: Array<Float64>) -> Int64
Array.capacity(self: Array<Decimal>) -> Int64
Array.capacity(self: Array<Bool>) -> Int64
```

Return reserved element capacity; fixed arrays have capacity equal to length. Time O(1); auxiliary space O(1).

```text
Array.capacity(self: Array<String>) -> Int64
```

Return reserved element capacity; fixed arrays have capacity equal to length. Time O(1); auxiliary space O(1). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
Array.capacity(self: Array<Quantity<"1">>) -> Int64
Array.capacity(self: Array<Quantity<m>>) -> Int64
Array.capacity(self: Array<Quantity<cm>>) -> Int64
Array.capacity(self: Array<Quantity<mm>>) -> Int64
Array.capacity(self: Array<Quantity<km>>) -> Int64
Array.capacity(self: Array<Quantity<s>>) -> Int64
Array.capacity(self: Array<Quantity<h>>) -> Int64
Array.capacity(self: Array<Quantity<"m/s">>) -> Int64
Array.capacity(self: Array<Quantity<"km/h">>) -> Int64
Array.capacity(self: Array<Quantity<N>>) -> Int64
Array.capacity(self: Array<Quantity<"N/m">>) -> Int64
Array.capacity(self: Array<Point<degC>>) -> Int64
Array.capacity(self: Array<Point<K>>) -> Int64
Array.capacity(self: Array<Point<degF>>) -> Int64
Array.capacity(self: Array<Quantity<delta_degC>>) -> Int64
Array.capacity(self: Array<Quantity<delta_K>>) -> Int64
Array.capacity(self: Array<Quantity<delta_degF>>) -> Int64
Array.capacity(self: Array<Quantity<kg>>) -> Int64
Array.capacity(self: Array<Quantity<J>>) -> Int64
Array.capacity(self: Array<Quantity<kWh>>) -> Int64
Array.capacity(self: Array<Quantity<W>>) -> Int64
Array.capacity(self: Array<Quantity<kW>>) -> Int64
Array.capacity(self: Array<Quantity<Pa>>) -> Int64
```

Return reserved element capacity; fixed arrays have capacity equal to length. Time O(1); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.contains

```text
Array.contains(self: Array<Int8>, value: Int8) -> Bool
Array.contains(self: Array<UInt8>, value: UInt8) -> Bool
Array.contains(self: Array<Int16>, value: Int16) -> Bool
Array.contains(self: Array<UInt16>, value: UInt16) -> Bool
Array.contains(self: Array<Int32>, value: Int32) -> Bool
Array.contains(self: Array<UInt32>, value: UInt32) -> Bool
Array.contains(self: Array<Int64>, value: Int64) -> Bool
Array.contains(self: Array<UInt64>, value: UInt64) -> Bool
Array.contains(self: Array<Float32>, value: Float32) -> Bool
Array.contains(self: Array<Float64>, value: Float64) -> Bool
Array.contains(self: Array<Decimal>, value: Decimal) -> Bool
Array.contains(self: Array<Bool>, value: Bool) -> Bool
```

Test membership using binary search when sorted, otherwise a linear scan. Time O(log n) comparisons when sorted, O(n) when unsorted; auxiliary space O(1).

```text
Array.contains(self: Array<String>, value: String) -> Bool
```

Test membership using binary search when sorted, otherwise a linear scan. Time O(log n) comparisons when sorted, O(n) when unsorted; auxiliary space O(1). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
Array.contains(self: Array<Quantity<"1">>, value: Quantity<"1">) -> Bool
Array.contains(self: Array<Quantity<m>>, value: Quantity<m>) -> Bool
Array.contains(self: Array<Quantity<cm>>, value: Quantity<cm>) -> Bool
Array.contains(self: Array<Quantity<mm>>, value: Quantity<mm>) -> Bool
Array.contains(self: Array<Quantity<km>>, value: Quantity<km>) -> Bool
Array.contains(self: Array<Quantity<s>>, value: Quantity<s>) -> Bool
Array.contains(self: Array<Quantity<h>>, value: Quantity<h>) -> Bool
Array.contains(self: Array<Quantity<"m/s">>, value: Quantity<"m/s">) -> Bool
Array.contains(self: Array<Quantity<"km/h">>, value: Quantity<"km/h">) -> Bool
Array.contains(self: Array<Quantity<N>>, value: Quantity<N>) -> Bool
Array.contains(self: Array<Quantity<"N/m">>, value: Quantity<"N/m">) -> Bool
Array.contains(self: Array<Point<degC>>, value: Point<degC>) -> Bool
Array.contains(self: Array<Point<K>>, value: Point<K>) -> Bool
Array.contains(self: Array<Point<degF>>, value: Point<degF>) -> Bool
Array.contains(self: Array<Quantity<delta_degC>>, value: Quantity<delta_degC>) -> Bool
Array.contains(self: Array<Quantity<delta_K>>, value: Quantity<delta_K>) -> Bool
Array.contains(self: Array<Quantity<delta_degF>>, value: Quantity<delta_degF>) -> Bool
Array.contains(self: Array<Quantity<kg>>, value: Quantity<kg>) -> Bool
Array.contains(self: Array<Quantity<J>>, value: Quantity<J>) -> Bool
Array.contains(self: Array<Quantity<kWh>>, value: Quantity<kWh>) -> Bool
Array.contains(self: Array<Quantity<W>>, value: Quantity<W>) -> Bool
Array.contains(self: Array<Quantity<kW>>, value: Quantity<kW>) -> Bool
Array.contains(self: Array<Quantity<Pa>>, value: Quantity<Pa>) -> Bool
```

Test membership using binary search when sorted, otherwise a linear scan. Time O(log n) comparisons when sorted, O(n) when unsorted; auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.copy

```text
Array.copy(self: Array<Int8>) -> Array<Int8>
Array.copy(self: Array<UInt8>) -> Array<UInt8>
Array.copy(self: Array<Int16>) -> Array<Int16>
Array.copy(self: Array<UInt16>) -> Array<UInt16>
Array.copy(self: Array<Int32>) -> Array<Int32>
Array.copy(self: Array<UInt32>) -> Array<UInt32>
Array.copy(self: Array<Int64>) -> Array<Int64>
Array.copy(self: Array<UInt64>) -> Array<UInt64>
Array.copy(self: Array<Float32>) -> Array<Float32>
Array.copy(self: Array<Float64>) -> Array<Float64>
Array.copy(self: Array<Decimal>) -> Array<Decimal>
Array.copy(self: Array<Bool>) -> Array<Bool>
```

Return an independent same-kind, same-dtype copy retaining capacity c. Time O(c); allocated output space O(c).

```text
Array.copy(self: Array<String>) -> Array<String>
```

Return an independent same-kind, same-dtype copy retaining capacity c. Time O(c); allocated output space O(c). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
Array.copy(self: Array<Quantity<"1">>) -> Array<Quantity<"1">>
Array.copy(self: Array<Quantity<m>>) -> Array<Quantity<m>>
Array.copy(self: Array<Quantity<cm>>) -> Array<Quantity<cm>>
Array.copy(self: Array<Quantity<mm>>) -> Array<Quantity<mm>>
Array.copy(self: Array<Quantity<km>>) -> Array<Quantity<km>>
Array.copy(self: Array<Quantity<s>>) -> Array<Quantity<s>>
Array.copy(self: Array<Quantity<h>>) -> Array<Quantity<h>>
Array.copy(self: Array<Quantity<"m/s">>) -> Array<Quantity<"m/s">>
Array.copy(self: Array<Quantity<"km/h">>) -> Array<Quantity<"km/h">>
Array.copy(self: Array<Quantity<N>>) -> Array<Quantity<N>>
Array.copy(self: Array<Quantity<"N/m">>) -> Array<Quantity<"N/m">>
Array.copy(self: Array<Point<degC>>) -> Array<Point<degC>>
Array.copy(self: Array<Point<K>>) -> Array<Point<K>>
Array.copy(self: Array<Point<degF>>) -> Array<Point<degF>>
Array.copy(self: Array<Quantity<delta_degC>>) -> Array<Quantity<delta_degC>>
Array.copy(self: Array<Quantity<delta_K>>) -> Array<Quantity<delta_K>>
Array.copy(self: Array<Quantity<delta_degF>>) -> Array<Quantity<delta_degF>>
Array.copy(self: Array<Quantity<kg>>) -> Array<Quantity<kg>>
Array.copy(self: Array<Quantity<J>>) -> Array<Quantity<J>>
Array.copy(self: Array<Quantity<kWh>>) -> Array<Quantity<kWh>>
Array.copy(self: Array<Quantity<W>>) -> Array<Quantity<W>>
Array.copy(self: Array<Quantity<kW>>) -> Array<Quantity<kW>>
Array.copy(self: Array<Quantity<Pa>>) -> Array<Quantity<Pa>>
```

Return an independent same-kind, same-dtype copy retaining capacity c. Time O(c); allocated output space O(c). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.cumsum

```text
Array.cumsum(self: Array<Int8>) -> Array<Int8>
Array.cumsum(self: Array<UInt8>) -> Array<UInt8>
Array.cumsum(self: Array<Int16>) -> Array<Int16>
Array.cumsum(self: Array<UInt16>) -> Array<UInt16>
Array.cumsum(self: Array<Int32>) -> Array<Int32>
Array.cumsum(self: Array<UInt32>) -> Array<UInt32>
Array.cumsum(self: Array<Int64>) -> Array<Int64>
Array.cumsum(self: Array<UInt64>) -> Array<UInt64>
```

Return a new typed array of inclusive cumulative sums. The receiver is unchanged; empty arrays succeed. Time O(n); allocated output space O(n). Integer arithmetic overflow raises R3001.

```text
Array.cumsum(self: Array<Float32>) -> Array<Float32>
```

Return a new typed array of inclusive cumulative sums. The receiver is unchanged; empty arrays succeed. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
Array.cumsum(self: Array<Float64>) -> Array<Float64>
```

Return a new typed array of inclusive cumulative sums. The receiver is unchanged; empty arrays succeed. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001.

```text
Array.cumsum(self: Array<Decimal>) -> Array<Decimal>
```

Return a new typed array of inclusive cumulative sums. The receiver is unchanged; empty arrays succeed. Time O(n); allocated output space O(n). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
Array.cumsum(self: Array<Quantity<"1">>) -> Array<Quantity<"1">>
Array.cumsum(self: Array<Quantity<m>>) -> Array<Quantity<m>>
Array.cumsum(self: Array<Quantity<cm>>) -> Array<Quantity<cm>>
Array.cumsum(self: Array<Quantity<mm>>) -> Array<Quantity<mm>>
Array.cumsum(self: Array<Quantity<km>>) -> Array<Quantity<km>>
Array.cumsum(self: Array<Quantity<s>>) -> Array<Quantity<s>>
Array.cumsum(self: Array<Quantity<h>>) -> Array<Quantity<h>>
Array.cumsum(self: Array<Quantity<"m/s">>) -> Array<Quantity<"m/s">>
Array.cumsum(self: Array<Quantity<"km/h">>) -> Array<Quantity<"km/h">>
Array.cumsum(self: Array<Quantity<N>>) -> Array<Quantity<N>>
Array.cumsum(self: Array<Quantity<"N/m">>) -> Array<Quantity<"N/m">>
Array.cumsum(self: Array<Quantity<delta_degC>>) -> Array<Quantity<delta_degC>>
Array.cumsum(self: Array<Quantity<delta_K>>) -> Array<Quantity<delta_K>>
Array.cumsum(self: Array<Quantity<delta_degF>>) -> Array<Quantity<delta_degF>>
Array.cumsum(self: Array<Quantity<kg>>) -> Array<Quantity<kg>>
Array.cumsum(self: Array<Quantity<J>>) -> Array<Quantity<J>>
Array.cumsum(self: Array<Quantity<kWh>>) -> Array<Quantity<kWh>>
Array.cumsum(self: Array<Quantity<W>>) -> Array<Quantity<W>>
Array.cumsum(self: Array<Quantity<kW>>) -> Array<Quantity<kW>>
Array.cumsum(self: Array<Quantity<Pa>>) -> Array<Quantity<Pa>>
```

Return an independent same-unit cumulative quantity sum. Point and NDArray cumulative sums are unavailable. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.div

```text
Array.div(self: Array<Float32>, other: Array<Float32>) -> Array<Float32>
```

Return a new array of elementwise quotients; zero divisors fail. Inputs are unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
Array.div(self: Array<Float64>, other: Array<Float64>) -> Array<Float64>
```

Return a new array of elementwise quotients; zero divisors fail. Inputs are unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001.

```text
Array.div(self: Array<Decimal>, other: Array<Decimal>) -> Array<Decimal>
```

Return a new array of elementwise quotients; zero divisors fail. Inputs are unchanged. Time O(n); allocated output space O(n). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
Array.div(self: Array<Quantity<"1">>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.div(self: Array<Quantity<m>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.div(self: Array<Quantity<cm>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.div(self: Array<Quantity<mm>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.div(self: Array<Quantity<km>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.div(self: Array<Quantity<s>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.div(self: Array<Quantity<h>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.div(self: Array<Quantity<"m/s">>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.div(self: Array<Quantity<"km/h">>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.div(self: Array<Quantity<N>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.div(self: Array<Quantity<"N/m">>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.div(self: Array<Quantity<delta_degC>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.div(self: Array<Quantity<delta_K>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.div(self: Array<Quantity<delta_degF>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.div(self: Array<Quantity<kg>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.div(self: Array<Quantity<J>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.div(self: Array<Quantity<kWh>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.div(self: Array<Quantity<W>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.div(self: Array<Quantity<kW>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.div(self: Array<Quantity<Pa>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
```

Return fresh elementwise physical arithmetic of equal-length buffers; affine point rules and registered derived dimensions determine the result type. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.dot

```text
Array.dot(self: Array<Int8>, other: Array<Int8>) -> Int8
Array.dot(self: Array<UInt8>, other: Array<UInt8>) -> UInt8
Array.dot(self: Array<Int16>, other: Array<Int16>) -> Int16
Array.dot(self: Array<UInt16>, other: Array<UInt16>) -> UInt16
Array.dot(self: Array<Int32>, other: Array<Int32>) -> Int32
Array.dot(self: Array<UInt32>, other: Array<UInt32>) -> UInt32
Array.dot(self: Array<Int64>, other: Array<Int64>) -> Int64
Array.dot(self: Array<UInt64>, other: Array<UInt64>) -> UInt64
```

Return the scalar dot product of matching arrays; empty arrays return zero. Time O(n); auxiliary space O(1). Integer arithmetic overflow raises R3001.

```text
Array.dot(self: Array<Float32>, other: Array<Float32>) -> Float32
```

Return the scalar dot product of matching arrays; empty arrays return zero. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
Array.dot(self: Array<Float64>, other: Array<Float64>) -> Float64
```

Return the scalar dot product of matching arrays; empty arrays return zero. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001.

```text
Array.dot(self: Array<Decimal>, other: Array<Decimal>) -> Decimal
```

Return the scalar dot product of matching arrays; empty arrays return zero. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
Array.dot(self: Array<Quantity<"1">>, other: Array<Quantity<unit>>) -> Quantity<product>
Array.dot(self: Array<Quantity<m>>, other: Array<Quantity<unit>>) -> Quantity<product>
Array.dot(self: Array<Quantity<cm>>, other: Array<Quantity<unit>>) -> Quantity<product>
Array.dot(self: Array<Quantity<mm>>, other: Array<Quantity<unit>>) -> Quantity<product>
Array.dot(self: Array<Quantity<km>>, other: Array<Quantity<unit>>) -> Quantity<product>
Array.dot(self: Array<Quantity<s>>, other: Array<Quantity<unit>>) -> Quantity<product>
Array.dot(self: Array<Quantity<h>>, other: Array<Quantity<unit>>) -> Quantity<product>
Array.dot(self: Array<Quantity<"m/s">>, other: Array<Quantity<unit>>) -> Quantity<product>
Array.dot(self: Array<Quantity<"km/h">>, other: Array<Quantity<unit>>) -> Quantity<product>
Array.dot(self: Array<Quantity<N>>, other: Array<Quantity<unit>>) -> Quantity<product>
Array.dot(self: Array<Quantity<"N/m">>, other: Array<Quantity<unit>>) -> Quantity<product>
Array.dot(self: Array<Quantity<delta_degC>>, other: Array<Quantity<unit>>) -> Quantity<product>
Array.dot(self: Array<Quantity<delta_K>>, other: Array<Quantity<unit>>) -> Quantity<product>
Array.dot(self: Array<Quantity<delta_degF>>, other: Array<Quantity<unit>>) -> Quantity<product>
Array.dot(self: Array<Quantity<kg>>, other: Array<Quantity<unit>>) -> Quantity<product>
Array.dot(self: Array<Quantity<J>>, other: Array<Quantity<unit>>) -> Quantity<product>
Array.dot(self: Array<Quantity<kWh>>, other: Array<Quantity<unit>>) -> Quantity<product>
Array.dot(self: Array<Quantity<W>>, other: Array<Quantity<unit>>) -> Quantity<product>
Array.dot(self: Array<Quantity<kW>>, other: Array<Quantity<unit>>) -> Quantity<product>
Array.dot(self: Array<Quantity<Pa>>, other: Array<Quantity<unit>>) -> Quantity<product>
```

Return a dot product of equal-length quantity buffers in a registered canonical product unit. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.fill

```text
Array.fill(self: Array<Int8>, value: Int8) -> Unit
Array.fill(self: Array<UInt8>, value: UInt8) -> Unit
Array.fill(self: Array<Int16>, value: Int16) -> Unit
Array.fill(self: Array<UInt16>, value: UInt16) -> Unit
Array.fill(self: Array<Int32>, value: Int32) -> Unit
Array.fill(self: Array<UInt32>, value: UInt32) -> Unit
Array.fill(self: Array<Int64>, value: Int64) -> Unit
Array.fill(self: Array<UInt64>, value: UInt64) -> Unit
Array.fill(self: Array<Float32>, value: Float32) -> Unit
Array.fill(self: Array<Float64>, value: Float64) -> Unit
Array.fill(self: Array<Decimal>, value: Decimal) -> Unit
Array.fill(self: Array<Bool>, value: Bool) -> Unit
```

Replace every existing element without changing length/capacity. The result is sorted. Time O(n); auxiliary space O(1).

```text
Array.fill(self: Array<String>, value: String) -> Unit
```

Replace every existing element without changing length/capacity. Prepare a complete replacement buffer atomically; the result is sorted. Time O(c + B); auxiliary space O(c + B), where c is capacity and B is the total copied String bytes. Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
Array.fill(self: Array<Quantity<"1">>, value: Quantity<"1">) -> Unit
Array.fill(self: Array<Quantity<m>>, value: Quantity<m>) -> Unit
Array.fill(self: Array<Quantity<cm>>, value: Quantity<cm>) -> Unit
Array.fill(self: Array<Quantity<mm>>, value: Quantity<mm>) -> Unit
Array.fill(self: Array<Quantity<km>>, value: Quantity<km>) -> Unit
Array.fill(self: Array<Quantity<s>>, value: Quantity<s>) -> Unit
Array.fill(self: Array<Quantity<h>>, value: Quantity<h>) -> Unit
Array.fill(self: Array<Quantity<"m/s">>, value: Quantity<"m/s">) -> Unit
Array.fill(self: Array<Quantity<"km/h">>, value: Quantity<"km/h">) -> Unit
Array.fill(self: Array<Quantity<N>>, value: Quantity<N>) -> Unit
Array.fill(self: Array<Quantity<"N/m">>, value: Quantity<"N/m">) -> Unit
Array.fill(self: Array<Point<degC>>, value: Point<degC>) -> Unit
Array.fill(self: Array<Point<K>>, value: Point<K>) -> Unit
Array.fill(self: Array<Point<degF>>, value: Point<degF>) -> Unit
Array.fill(self: Array<Quantity<delta_degC>>, value: Quantity<delta_degC>) -> Unit
Array.fill(self: Array<Quantity<delta_K>>, value: Quantity<delta_K>) -> Unit
Array.fill(self: Array<Quantity<delta_degF>>, value: Quantity<delta_degF>) -> Unit
Array.fill(self: Array<Quantity<kg>>, value: Quantity<kg>) -> Unit
Array.fill(self: Array<Quantity<J>>, value: Quantity<J>) -> Unit
Array.fill(self: Array<Quantity<kWh>>, value: Quantity<kWh>) -> Unit
Array.fill(self: Array<Quantity<W>>, value: Quantity<W>) -> Unit
Array.fill(self: Array<Quantity<kW>>, value: Quantity<kW>) -> Unit
Array.fill(self: Array<Quantity<Pa>>, value: Quantity<Pa>) -> Unit
```

Replace every existing element without changing length/capacity. The result is sorted. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.find

```text
Array.find(self: Array<Int8>, value: Int8) -> Int64
Array.find(self: Array<UInt8>, value: UInt8) -> Int64
Array.find(self: Array<Int16>, value: Int16) -> Int64
Array.find(self: Array<UInt16>, value: UInt16) -> Int64
Array.find(self: Array<Int32>, value: Int32) -> Int64
Array.find(self: Array<UInt32>, value: UInt32) -> Int64
Array.find(self: Array<Int64>, value: Int64) -> Int64
Array.find(self: Array<UInt64>, value: UInt64) -> Int64
Array.find(self: Array<Float32>, value: Float32) -> Int64
Array.find(self: Array<Float64>, value: Float64) -> Int64
Array.find(self: Array<Decimal>, value: Decimal) -> Int64
Array.find(self: Array<Bool>, value: Bool) -> Int64
```

Return the first matching zero-based index, or -1 if absent. Exact sorted metadata selects lower-bound binary search for sorted arrays and linear search otherwise; no tree is allocated. Time O(log n) comparisons when sorted, O(n) when unsorted; auxiliary space O(1).

```text
Array.find(self: Array<String>, value: String) -> Int64
```

Return the first matching zero-based index, or -1 if absent. Exact sorted metadata selects lower-bound binary search for sorted arrays and linear search otherwise; no tree is allocated. Time O(log n) comparisons when sorted, O(n) when unsorted; auxiliary space O(1). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
Array.find(self: Array<Quantity<"1">>, value: Quantity<"1">) -> Int64
Array.find(self: Array<Quantity<m>>, value: Quantity<m>) -> Int64
Array.find(self: Array<Quantity<cm>>, value: Quantity<cm>) -> Int64
Array.find(self: Array<Quantity<mm>>, value: Quantity<mm>) -> Int64
Array.find(self: Array<Quantity<km>>, value: Quantity<km>) -> Int64
Array.find(self: Array<Quantity<s>>, value: Quantity<s>) -> Int64
Array.find(self: Array<Quantity<h>>, value: Quantity<h>) -> Int64
Array.find(self: Array<Quantity<"m/s">>, value: Quantity<"m/s">) -> Int64
Array.find(self: Array<Quantity<"km/h">>, value: Quantity<"km/h">) -> Int64
Array.find(self: Array<Quantity<N>>, value: Quantity<N>) -> Int64
Array.find(self: Array<Quantity<"N/m">>, value: Quantity<"N/m">) -> Int64
Array.find(self: Array<Point<degC>>, value: Point<degC>) -> Int64
Array.find(self: Array<Point<K>>, value: Point<K>) -> Int64
Array.find(self: Array<Point<degF>>, value: Point<degF>) -> Int64
Array.find(self: Array<Quantity<delta_degC>>, value: Quantity<delta_degC>) -> Int64
Array.find(self: Array<Quantity<delta_K>>, value: Quantity<delta_K>) -> Int64
Array.find(self: Array<Quantity<delta_degF>>, value: Quantity<delta_degF>) -> Int64
Array.find(self: Array<Quantity<kg>>, value: Quantity<kg>) -> Int64
Array.find(self: Array<Quantity<J>>, value: Quantity<J>) -> Int64
Array.find(self: Array<Quantity<kWh>>, value: Quantity<kWh>) -> Int64
Array.find(self: Array<Quantity<W>>, value: Quantity<W>) -> Int64
Array.find(self: Array<Quantity<kW>>, value: Quantity<kW>) -> Int64
Array.find(self: Array<Quantity<Pa>>, value: Quantity<Pa>) -> Int64
```

Return the first matching zero-based index, or -1 if absent. Exact sorted metadata selects lower-bound binary search for sorted arrays and linear search otherwise; no tree is allocated. Time O(log n) comparisons when sorted, O(n) when unsorted; auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.from_tensor<Float32>

```text
Array.from_tensor<Float32>(tensor: Tensor) -> Array<Float32>
```

Copy a Tensor with exactly matching Float32 dtype into independent detached Array storage. Convert tensor precision explicitly with astype first. Flattens logical elements in row-major order. Time O(n); result space O(n).

## Array.from_tensor<Float64>

```text
Array.from_tensor<Float64>(tensor: Tensor) -> Array<Float64>
```

Copy a Tensor with exactly matching Float64 dtype into independent detached Array storage. Convert tensor precision explicitly with astype first. Flattens logical elements in row-major order. Time O(n); result space O(n).

## Array.get

```text
Array.get(self: Array<Int8>, index: Int64) -> Int8
Array.get(self: Array<UInt8>, index: Int64) -> UInt8
Array.get(self: Array<Int16>, index: Int64) -> Int16
Array.get(self: Array<UInt16>, index: Int64) -> UInt16
Array.get(self: Array<Int32>, index: Int64) -> Int32
Array.get(self: Array<UInt32>, index: Int64) -> UInt32
Array.get(self: Array<Int64>, index: Int64) -> Int64
Array.get(self: Array<UInt64>, index: Int64) -> UInt64
Array.get(self: Array<Float32>, index: Int64) -> Float32
Array.get(self: Array<Float64>, index: Int64) -> Float64
Array.get(self: Array<Decimal>, index: Int64) -> Decimal
Array.get(self: Array<Bool>, index: Int64) -> Bool
```

Return the indexed element; an invalid index raises R3001. Time O(1); auxiliary space O(1).

```text
Array.get(self: Array<String>, index: Int64) -> String
```

Return the indexed element; an invalid index raises R3001. Time O(1); auxiliary space O(1). Returned/copied String payloads add their byte space. Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
Array.get(self: Array<Quantity<"1">>, index: Int64) -> Quantity<"1">
Array.get(self: Array<Quantity<m>>, index: Int64) -> Quantity<m>
Array.get(self: Array<Quantity<cm>>, index: Int64) -> Quantity<cm>
Array.get(self: Array<Quantity<mm>>, index: Int64) -> Quantity<mm>
Array.get(self: Array<Quantity<km>>, index: Int64) -> Quantity<km>
Array.get(self: Array<Quantity<s>>, index: Int64) -> Quantity<s>
Array.get(self: Array<Quantity<h>>, index: Int64) -> Quantity<h>
Array.get(self: Array<Quantity<"m/s">>, index: Int64) -> Quantity<"m/s">
Array.get(self: Array<Quantity<"km/h">>, index: Int64) -> Quantity<"km/h">
Array.get(self: Array<Quantity<N>>, index: Int64) -> Quantity<N>
Array.get(self: Array<Quantity<"N/m">>, index: Int64) -> Quantity<"N/m">
Array.get(self: Array<Point<degC>>, index: Int64) -> Point<degC>
Array.get(self: Array<Point<K>>, index: Int64) -> Point<K>
Array.get(self: Array<Point<degF>>, index: Int64) -> Point<degF>
Array.get(self: Array<Quantity<delta_degC>>, index: Int64) -> Quantity<delta_degC>
Array.get(self: Array<Quantity<delta_K>>, index: Int64) -> Quantity<delta_K>
Array.get(self: Array<Quantity<delta_degF>>, index: Int64) -> Quantity<delta_degF>
Array.get(self: Array<Quantity<kg>>, index: Int64) -> Quantity<kg>
Array.get(self: Array<Quantity<J>>, index: Int64) -> Quantity<J>
Array.get(self: Array<Quantity<kWh>>, index: Int64) -> Quantity<kWh>
Array.get(self: Array<Quantity<W>>, index: Int64) -> Quantity<W>
Array.get(self: Array<Quantity<kW>>, index: Int64) -> Quantity<kW>
Array.get(self: Array<Quantity<Pa>>, index: Int64) -> Quantity<Pa>
```

Return the indexed element; an invalid index raises R3001. Time O(1); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.is_empty

```text
Array.is_empty(self: Array<Int8>) -> Bool
Array.is_empty(self: Array<UInt8>) -> Bool
Array.is_empty(self: Array<Int16>) -> Bool
Array.is_empty(self: Array<UInt16>) -> Bool
Array.is_empty(self: Array<Int32>) -> Bool
Array.is_empty(self: Array<UInt32>) -> Bool
Array.is_empty(self: Array<Int64>) -> Bool
Array.is_empty(self: Array<UInt64>) -> Bool
Array.is_empty(self: Array<Float32>) -> Bool
Array.is_empty(self: Array<Float64>) -> Bool
Array.is_empty(self: Array<Decimal>) -> Bool
Array.is_empty(self: Array<Bool>) -> Bool
```

Return whether length is zero. Time O(1); auxiliary space O(1).

```text
Array.is_empty(self: Array<String>) -> Bool
```

Return whether length is zero. Time O(1); auxiliary space O(1). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
Array.is_empty(self: Array<Quantity<"1">>) -> Bool
Array.is_empty(self: Array<Quantity<m>>) -> Bool
Array.is_empty(self: Array<Quantity<cm>>) -> Bool
Array.is_empty(self: Array<Quantity<mm>>) -> Bool
Array.is_empty(self: Array<Quantity<km>>) -> Bool
Array.is_empty(self: Array<Quantity<s>>) -> Bool
Array.is_empty(self: Array<Quantity<h>>) -> Bool
Array.is_empty(self: Array<Quantity<"m/s">>) -> Bool
Array.is_empty(self: Array<Quantity<"km/h">>) -> Bool
Array.is_empty(self: Array<Quantity<N>>) -> Bool
Array.is_empty(self: Array<Quantity<"N/m">>) -> Bool
Array.is_empty(self: Array<Point<degC>>) -> Bool
Array.is_empty(self: Array<Point<K>>) -> Bool
Array.is_empty(self: Array<Point<degF>>) -> Bool
Array.is_empty(self: Array<Quantity<delta_degC>>) -> Bool
Array.is_empty(self: Array<Quantity<delta_K>>) -> Bool
Array.is_empty(self: Array<Quantity<delta_degF>>) -> Bool
Array.is_empty(self: Array<Quantity<kg>>) -> Bool
Array.is_empty(self: Array<Quantity<J>>) -> Bool
Array.is_empty(self: Array<Quantity<kWh>>) -> Bool
Array.is_empty(self: Array<Quantity<W>>) -> Bool
Array.is_empty(self: Array<Quantity<kW>>) -> Bool
Array.is_empty(self: Array<Quantity<Pa>>) -> Bool
```

Return whether length is zero. Time O(1); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.is_sorted

```text
Array.is_sorted(self: Array<Int8>) -> Bool
Array.is_sorted(self: Array<UInt8>) -> Bool
Array.is_sorted(self: Array<Int16>) -> Bool
Array.is_sorted(self: Array<UInt16>) -> Bool
Array.is_sorted(self: Array<Int32>) -> Bool
Array.is_sorted(self: Array<UInt32>) -> Bool
Array.is_sorted(self: Array<Int64>) -> Bool
Array.is_sorted(self: Array<UInt64>) -> Bool
Array.is_sorted(self: Array<Float32>) -> Bool
Array.is_sorted(self: Array<Float64>) -> Bool
Array.is_sorted(self: Array<Decimal>) -> Bool
Array.is_sorted(self: Array<Bool>) -> Bool
```

Return whether elements are in nondecreasing order; exact adjacent-inversion metadata is maintained during mutation. Empty/singleton arrays are sorted. Time O(1); auxiliary space O(1).

```text
Array.is_sorted(self: Array<String>) -> Bool
```

Return whether elements are in nondecreasing order; exact adjacent-inversion metadata is maintained during mutation. Empty/singleton arrays are sorted. Time O(1); auxiliary space O(1). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
Array.is_sorted(self: Array<Quantity<"1">>) -> Bool
Array.is_sorted(self: Array<Quantity<m>>) -> Bool
Array.is_sorted(self: Array<Quantity<cm>>) -> Bool
Array.is_sorted(self: Array<Quantity<mm>>) -> Bool
Array.is_sorted(self: Array<Quantity<km>>) -> Bool
Array.is_sorted(self: Array<Quantity<s>>) -> Bool
Array.is_sorted(self: Array<Quantity<h>>) -> Bool
Array.is_sorted(self: Array<Quantity<"m/s">>) -> Bool
Array.is_sorted(self: Array<Quantity<"km/h">>) -> Bool
Array.is_sorted(self: Array<Quantity<N>>) -> Bool
Array.is_sorted(self: Array<Quantity<"N/m">>) -> Bool
Array.is_sorted(self: Array<Point<degC>>) -> Bool
Array.is_sorted(self: Array<Point<K>>) -> Bool
Array.is_sorted(self: Array<Point<degF>>) -> Bool
Array.is_sorted(self: Array<Quantity<delta_degC>>) -> Bool
Array.is_sorted(self: Array<Quantity<delta_K>>) -> Bool
Array.is_sorted(self: Array<Quantity<delta_degF>>) -> Bool
Array.is_sorted(self: Array<Quantity<kg>>) -> Bool
Array.is_sorted(self: Array<Quantity<J>>) -> Bool
Array.is_sorted(self: Array<Quantity<kWh>>) -> Bool
Array.is_sorted(self: Array<Quantity<W>>) -> Bool
Array.is_sorted(self: Array<Quantity<kW>>) -> Bool
Array.is_sorted(self: Array<Quantity<Pa>>) -> Bool
```

Return whether elements are in nondecreasing order; exact adjacent-inversion metadata is maintained during mutation. Empty/singleton arrays are sorted. Time O(1); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.len

```text
Array.len(self: Array<Int8>) -> Int64
Array.len(self: Array<UInt8>) -> Int64
Array.len(self: Array<Int16>) -> Int64
Array.len(self: Array<UInt16>) -> Int64
Array.len(self: Array<Int32>) -> Int64
Array.len(self: Array<UInt32>) -> Int64
Array.len(self: Array<Int64>) -> Int64
Array.len(self: Array<UInt64>) -> Int64
Array.len(self: Array<Float32>) -> Int64
Array.len(self: Array<Float64>) -> Int64
Array.len(self: Array<Decimal>) -> Int64
Array.len(self: Array<Bool>) -> Int64
```

Return the element count. Time O(1); auxiliary space O(1).

```text
Array.len(self: Array<String>) -> Int64
```

Return the element count. Time O(1); auxiliary space O(1). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
Array.len(self: Array<Quantity<"1">>) -> Int64
Array.len(self: Array<Quantity<m>>) -> Int64
Array.len(self: Array<Quantity<cm>>) -> Int64
Array.len(self: Array<Quantity<mm>>) -> Int64
Array.len(self: Array<Quantity<km>>) -> Int64
Array.len(self: Array<Quantity<s>>) -> Int64
Array.len(self: Array<Quantity<h>>) -> Int64
Array.len(self: Array<Quantity<"m/s">>) -> Int64
Array.len(self: Array<Quantity<"km/h">>) -> Int64
Array.len(self: Array<Quantity<N>>) -> Int64
Array.len(self: Array<Quantity<"N/m">>) -> Int64
Array.len(self: Array<Point<degC>>) -> Int64
Array.len(self: Array<Point<K>>) -> Int64
Array.len(self: Array<Point<degF>>) -> Int64
Array.len(self: Array<Quantity<delta_degC>>) -> Int64
Array.len(self: Array<Quantity<delta_K>>) -> Int64
Array.len(self: Array<Quantity<delta_degF>>) -> Int64
Array.len(self: Array<Quantity<kg>>) -> Int64
Array.len(self: Array<Quantity<J>>) -> Int64
Array.len(self: Array<Quantity<kWh>>) -> Int64
Array.len(self: Array<Quantity<W>>) -> Int64
Array.len(self: Array<Quantity<kW>>) -> Int64
Array.len(self: Array<Quantity<Pa>>) -> Int64
```

Return the element count. Time O(1); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.max

```text
Array.max(self: Array<Int8>) -> Int8
Array.max(self: Array<UInt8>) -> UInt8
Array.max(self: Array<Int16>) -> Int16
Array.max(self: Array<UInt16>) -> UInt16
Array.max(self: Array<Int32>) -> Int32
Array.max(self: Array<UInt32>) -> UInt32
Array.max(self: Array<Int64>) -> Int64
Array.max(self: Array<UInt64>) -> UInt64
```

Return the largest element; empty arrays raise R3001. Time O(n); auxiliary space O(1).

```text
Array.max(self: Array<Float32>) -> Float32
```

Return the largest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
Array.max(self: Array<Float64>) -> Float64
```

Return the largest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001.

```text
Array.max(self: Array<Decimal>) -> Decimal
```

Return the largest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
Array.max(self: Array<Quantity<"1">>) -> Quantity<"1">
Array.max(self: Array<Quantity<m>>) -> Quantity<m>
Array.max(self: Array<Quantity<cm>>) -> Quantity<cm>
Array.max(self: Array<Quantity<mm>>) -> Quantity<mm>
Array.max(self: Array<Quantity<km>>) -> Quantity<km>
Array.max(self: Array<Quantity<s>>) -> Quantity<s>
Array.max(self: Array<Quantity<h>>) -> Quantity<h>
Array.max(self: Array<Quantity<"m/s">>) -> Quantity<"m/s">
Array.max(self: Array<Quantity<"km/h">>) -> Quantity<"km/h">
Array.max(self: Array<Quantity<N>>) -> Quantity<N>
Array.max(self: Array<Quantity<"N/m">>) -> Quantity<"N/m">
Array.max(self: Array<Point<degC>>) -> Point<degC>
Array.max(self: Array<Point<K>>) -> Point<K>
Array.max(self: Array<Point<degF>>) -> Point<degF>
Array.max(self: Array<Quantity<delta_degC>>) -> Quantity<delta_degC>
Array.max(self: Array<Quantity<delta_K>>) -> Quantity<delta_K>
Array.max(self: Array<Quantity<delta_degF>>) -> Quantity<delta_degF>
Array.max(self: Array<Quantity<kg>>) -> Quantity<kg>
Array.max(self: Array<Quantity<J>>) -> Quantity<J>
Array.max(self: Array<Quantity<kWh>>) -> Quantity<kWh>
Array.max(self: Array<Quantity<W>>) -> Quantity<W>
Array.max(self: Array<Quantity<kW>>) -> Quantity<kW>
Array.max(self: Array<Quantity<Pa>>) -> Quantity<Pa>
```

Return the max in the original declared unit/kind; empty arrays fail. A Point mean remains a Point. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.mean

```text
Array.mean(self: Array<Int8>) -> Float64
Array.mean(self: Array<UInt8>) -> Float64
Array.mean(self: Array<Int16>) -> Float64
Array.mean(self: Array<UInt16>) -> Float64
Array.mean(self: Array<Int32>) -> Float64
Array.mean(self: Array<UInt32>) -> Float64
Array.mean(self: Array<Int64>) -> Float64
Array.mean(self: Array<UInt64>) -> Float64
```

Return the arithmetic mean as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Integer values are converted to Float64 and may round beyond 2^53; nonfinite results raise R3001.

```text
Array.mean(self: Array<Float32>) -> Float64
```

Return the arithmetic mean as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
Array.mean(self: Array<Float64>) -> Float64
```

Return the arithmetic mean as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001.

```text
Array.mean(self: Array<Decimal>) -> Decimal
```

Return the arithmetic mean as Decimal; empty arrays raise R3001. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
Array.mean(self: Array<Quantity<"1">>) -> Quantity<"1">
Array.mean(self: Array<Quantity<m>>) -> Quantity<m>
Array.mean(self: Array<Quantity<cm>>) -> Quantity<cm>
Array.mean(self: Array<Quantity<mm>>) -> Quantity<mm>
Array.mean(self: Array<Quantity<km>>) -> Quantity<km>
Array.mean(self: Array<Quantity<s>>) -> Quantity<s>
Array.mean(self: Array<Quantity<h>>) -> Quantity<h>
Array.mean(self: Array<Quantity<"m/s">>) -> Quantity<"m/s">
Array.mean(self: Array<Quantity<"km/h">>) -> Quantity<"km/h">
Array.mean(self: Array<Quantity<N>>) -> Quantity<N>
Array.mean(self: Array<Quantity<"N/m">>) -> Quantity<"N/m">
Array.mean(self: Array<Point<degC>>) -> Point<degC>
Array.mean(self: Array<Point<K>>) -> Point<K>
Array.mean(self: Array<Point<degF>>) -> Point<degF>
Array.mean(self: Array<Quantity<delta_degC>>) -> Quantity<delta_degC>
Array.mean(self: Array<Quantity<delta_K>>) -> Quantity<delta_K>
Array.mean(self: Array<Quantity<delta_degF>>) -> Quantity<delta_degF>
Array.mean(self: Array<Quantity<kg>>) -> Quantity<kg>
Array.mean(self: Array<Quantity<J>>) -> Quantity<J>
Array.mean(self: Array<Quantity<kWh>>) -> Quantity<kWh>
Array.mean(self: Array<Quantity<W>>) -> Quantity<W>
Array.mean(self: Array<Quantity<kW>>) -> Quantity<kW>
Array.mean(self: Array<Quantity<Pa>>) -> Quantity<Pa>
```

Return the mean in the original declared unit/kind; empty arrays fail. A Point mean remains a Point. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.min

```text
Array.min(self: Array<Int8>) -> Int8
Array.min(self: Array<UInt8>) -> UInt8
Array.min(self: Array<Int16>) -> Int16
Array.min(self: Array<UInt16>) -> UInt16
Array.min(self: Array<Int32>) -> Int32
Array.min(self: Array<UInt32>) -> UInt32
Array.min(self: Array<Int64>) -> Int64
Array.min(self: Array<UInt64>) -> UInt64
```

Return the smallest element; empty arrays raise R3001. Time O(n); auxiliary space O(1).

```text
Array.min(self: Array<Float32>) -> Float32
```

Return the smallest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
Array.min(self: Array<Float64>) -> Float64
```

Return the smallest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001.

```text
Array.min(self: Array<Decimal>) -> Decimal
```

Return the smallest element; empty arrays raise R3001. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
Array.min(self: Array<Quantity<"1">>) -> Quantity<"1">
Array.min(self: Array<Quantity<m>>) -> Quantity<m>
Array.min(self: Array<Quantity<cm>>) -> Quantity<cm>
Array.min(self: Array<Quantity<mm>>) -> Quantity<mm>
Array.min(self: Array<Quantity<km>>) -> Quantity<km>
Array.min(self: Array<Quantity<s>>) -> Quantity<s>
Array.min(self: Array<Quantity<h>>) -> Quantity<h>
Array.min(self: Array<Quantity<"m/s">>) -> Quantity<"m/s">
Array.min(self: Array<Quantity<"km/h">>) -> Quantity<"km/h">
Array.min(self: Array<Quantity<N>>) -> Quantity<N>
Array.min(self: Array<Quantity<"N/m">>) -> Quantity<"N/m">
Array.min(self: Array<Point<degC>>) -> Point<degC>
Array.min(self: Array<Point<K>>) -> Point<K>
Array.min(self: Array<Point<degF>>) -> Point<degF>
Array.min(self: Array<Quantity<delta_degC>>) -> Quantity<delta_degC>
Array.min(self: Array<Quantity<delta_K>>) -> Quantity<delta_K>
Array.min(self: Array<Quantity<delta_degF>>) -> Quantity<delta_degF>
Array.min(self: Array<Quantity<kg>>) -> Quantity<kg>
Array.min(self: Array<Quantity<J>>) -> Quantity<J>
Array.min(self: Array<Quantity<kWh>>) -> Quantity<kWh>
Array.min(self: Array<Quantity<W>>) -> Quantity<W>
Array.min(self: Array<Quantity<kW>>) -> Quantity<kW>
Array.min(self: Array<Quantity<Pa>>) -> Quantity<Pa>
```

Return the min in the original declared unit/kind; empty arrays fail. A Point mean remains a Point. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.mul

```text
Array.mul(self: Array<Int8>, other: Array<Int8>) -> Array<Int8>
Array.mul(self: Array<UInt8>, other: Array<UInt8>) -> Array<UInt8>
Array.mul(self: Array<Int16>, other: Array<Int16>) -> Array<Int16>
Array.mul(self: Array<UInt16>, other: Array<UInt16>) -> Array<UInt16>
Array.mul(self: Array<Int32>, other: Array<Int32>) -> Array<Int32>
Array.mul(self: Array<UInt32>, other: Array<UInt32>) -> Array<UInt32>
Array.mul(self: Array<Int64>, other: Array<Int64>) -> Array<Int64>
Array.mul(self: Array<UInt64>, other: Array<UInt64>) -> Array<UInt64>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Integer arithmetic overflow raises R3001.

```text
Array.mul(self: Array<Float32>, other: Array<Float32>) -> Array<Float32>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
Array.mul(self: Array<Float64>, other: Array<Float64>) -> Array<Float64>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001.

```text
Array.mul(self: Array<Decimal>, other: Array<Decimal>) -> Array<Decimal>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
Array.mul(self: Array<Quantity<"1">>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.mul(self: Array<Quantity<m>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.mul(self: Array<Quantity<cm>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.mul(self: Array<Quantity<mm>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.mul(self: Array<Quantity<km>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.mul(self: Array<Quantity<s>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.mul(self: Array<Quantity<h>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.mul(self: Array<Quantity<"m/s">>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.mul(self: Array<Quantity<"km/h">>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.mul(self: Array<Quantity<N>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.mul(self: Array<Quantity<"N/m">>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.mul(self: Array<Quantity<delta_degC>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.mul(self: Array<Quantity<delta_K>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.mul(self: Array<Quantity<delta_degF>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.mul(self: Array<Quantity<kg>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.mul(self: Array<Quantity<J>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.mul(self: Array<Quantity<kWh>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.mul(self: Array<Quantity<W>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.mul(self: Array<Quantity<kW>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.mul(self: Array<Quantity<Pa>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
```

Return fresh elementwise physical arithmetic of equal-length buffers; affine point rules and registered derived dimensions determine the result type. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.reshape

```text
Array.reshape(self: Array<Int8>, shape: List) -> NDArray<Int8>
Array.reshape(self: Array<UInt8>, shape: List) -> NDArray<UInt8>
Array.reshape(self: Array<Int16>, shape: List) -> NDArray<Int16>
Array.reshape(self: Array<UInt16>, shape: List) -> NDArray<UInt16>
Array.reshape(self: Array<Int32>, shape: List) -> NDArray<Int32>
Array.reshape(self: Array<UInt32>, shape: List) -> NDArray<UInt32>
Array.reshape(self: Array<Int64>, shape: List) -> NDArray<Int64>
Array.reshape(self: Array<UInt64>, shape: List) -> NDArray<UInt64>
Array.reshape(self: Array<Float32>, shape: List) -> NDArray<Float32>
Array.reshape(self: Array<Float64>, shape: List) -> NDArray<Float64>
Array.reshape(self: Array<Decimal>, shape: List) -> NDArray<Decimal>
Array.reshape(self: Array<Bool>, shape: List) -> NDArray<Bool>
```

Return a new row-major NDArray descriptor sharing this fixed buffer. The shape product must equal length; writes through either alias remain visible to both and preserve fixed-array sorted metadata. Time O(r); allocated metadata space O(r), with no element copy, for r axes.

```text
Array.reshape(self: Array<String>, shape: List) -> NDArray<String>
```

Return a new row-major NDArray descriptor sharing this fixed buffer. The shape product must equal length; writes through either alias remain visible to both and preserve fixed-array sorted metadata. Time O(r); allocated metadata space O(r), with no element copy, for r axes. Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
Array.reshape(self: Array<Quantity<"1">>, shape: List) -> NDArray<Quantity<"1">>
Array.reshape(self: Array<Quantity<m>>, shape: List) -> NDArray<Quantity<m>>
Array.reshape(self: Array<Quantity<cm>>, shape: List) -> NDArray<Quantity<cm>>
Array.reshape(self: Array<Quantity<mm>>, shape: List) -> NDArray<Quantity<mm>>
Array.reshape(self: Array<Quantity<km>>, shape: List) -> NDArray<Quantity<km>>
Array.reshape(self: Array<Quantity<s>>, shape: List) -> NDArray<Quantity<s>>
Array.reshape(self: Array<Quantity<h>>, shape: List) -> NDArray<Quantity<h>>
Array.reshape(self: Array<Quantity<"m/s">>, shape: List) -> NDArray<Quantity<"m/s">>
Array.reshape(self: Array<Quantity<"km/h">>, shape: List) -> NDArray<Quantity<"km/h">>
Array.reshape(self: Array<Quantity<N>>, shape: List) -> NDArray<Quantity<N>>
Array.reshape(self: Array<Quantity<"N/m">>, shape: List) -> NDArray<Quantity<"N/m">>
Array.reshape(self: Array<Point<degC>>, shape: List) -> NDArray<Point<degC>>
Array.reshape(self: Array<Point<K>>, shape: List) -> NDArray<Point<K>>
Array.reshape(self: Array<Point<degF>>, shape: List) -> NDArray<Point<degF>>
Array.reshape(self: Array<Quantity<delta_degC>>, shape: List) -> NDArray<Quantity<delta_degC>>
Array.reshape(self: Array<Quantity<delta_K>>, shape: List) -> NDArray<Quantity<delta_K>>
Array.reshape(self: Array<Quantity<delta_degF>>, shape: List) -> NDArray<Quantity<delta_degF>>
Array.reshape(self: Array<Quantity<kg>>, shape: List) -> NDArray<Quantity<kg>>
Array.reshape(self: Array<Quantity<J>>, shape: List) -> NDArray<Quantity<J>>
Array.reshape(self: Array<Quantity<kWh>>, shape: List) -> NDArray<Quantity<kWh>>
Array.reshape(self: Array<Quantity<W>>, shape: List) -> NDArray<Quantity<W>>
Array.reshape(self: Array<Quantity<kW>>, shape: List) -> NDArray<Quantity<kW>>
Array.reshape(self: Array<Quantity<Pa>>, shape: List) -> NDArray<Quantity<Pa>>
```

Return a new row-major NDArray descriptor sharing this fixed buffer. The shape product must equal length; writes through either alias remain visible to both and preserve fixed-array sorted metadata. Time O(r); allocated metadata space O(r), with no element copy, for r axes. Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.reverse

```text
Array.reverse(self: Array<Int8>) -> Unit
Array.reverse(self: Array<UInt8>) -> Unit
Array.reverse(self: Array<Int16>) -> Unit
Array.reverse(self: Array<UInt16>) -> Unit
Array.reverse(self: Array<Int32>) -> Unit
Array.reverse(self: Array<UInt32>) -> Unit
Array.reverse(self: Array<Int64>) -> Unit
Array.reverse(self: Array<UInt64>) -> Unit
Array.reverse(self: Array<Float32>) -> Unit
Array.reverse(self: Array<Float64>) -> Unit
Array.reverse(self: Array<Decimal>) -> Unit
Array.reverse(self: Array<Bool>) -> Unit
```

Reverse elements in place and update sorted metadata. Length/capacity stay unchanged. Time O(n); auxiliary space O(1).

```text
Array.reverse(self: Array<String>) -> Unit
```

Reverse elements in place and update sorted metadata. Length/capacity stay unchanged. Time O(n); auxiliary space O(1). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
Array.reverse(self: Array<Quantity<"1">>) -> Unit
Array.reverse(self: Array<Quantity<m>>) -> Unit
Array.reverse(self: Array<Quantity<cm>>) -> Unit
Array.reverse(self: Array<Quantity<mm>>) -> Unit
Array.reverse(self: Array<Quantity<km>>) -> Unit
Array.reverse(self: Array<Quantity<s>>) -> Unit
Array.reverse(self: Array<Quantity<h>>) -> Unit
Array.reverse(self: Array<Quantity<"m/s">>) -> Unit
Array.reverse(self: Array<Quantity<"km/h">>) -> Unit
Array.reverse(self: Array<Quantity<N>>) -> Unit
Array.reverse(self: Array<Quantity<"N/m">>) -> Unit
Array.reverse(self: Array<Point<degC>>) -> Unit
Array.reverse(self: Array<Point<K>>) -> Unit
Array.reverse(self: Array<Point<degF>>) -> Unit
Array.reverse(self: Array<Quantity<delta_degC>>) -> Unit
Array.reverse(self: Array<Quantity<delta_K>>) -> Unit
Array.reverse(self: Array<Quantity<delta_degF>>) -> Unit
Array.reverse(self: Array<Quantity<kg>>) -> Unit
Array.reverse(self: Array<Quantity<J>>) -> Unit
Array.reverse(self: Array<Quantity<kWh>>) -> Unit
Array.reverse(self: Array<Quantity<W>>) -> Unit
Array.reverse(self: Array<Quantity<kW>>) -> Unit
Array.reverse(self: Array<Quantity<Pa>>) -> Unit
```

Reverse elements in place and update sorted metadata. Length/capacity stay unchanged. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.scale

```text
Array.scale(self: Array<Int8>, factor: Int8) -> Array<Int8>
Array.scale(self: Array<UInt8>, factor: UInt8) -> Array<UInt8>
Array.scale(self: Array<Int16>, factor: Int16) -> Array<Int16>
Array.scale(self: Array<UInt16>, factor: UInt16) -> Array<UInt16>
Array.scale(self: Array<Int32>, factor: Int32) -> Array<Int32>
Array.scale(self: Array<UInt32>, factor: UInt32) -> Array<UInt32>
Array.scale(self: Array<Int64>, factor: Int64) -> Array<Int64>
Array.scale(self: Array<UInt64>, factor: UInt64) -> Array<UInt64>
```

Return a new typed array multiplied by the scalar factor. The receiver is unchanged. Time O(n); allocated output space O(n). Integer arithmetic overflow raises R3001.

```text
Array.scale(self: Array<Float32>, factor: Float32) -> Array<Float32>
```

Return a new typed array multiplied by the scalar factor. The receiver is unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
Array.scale(self: Array<Float64>, factor: Float64) -> Array<Float64>
```

Return a new typed array multiplied by the scalar factor. The receiver is unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001.

```text
Array.scale(self: Array<Decimal>, factor: Decimal) -> Array<Decimal>
```

Return a new typed array multiplied by the scalar factor. The receiver is unchanged. Time O(n); allocated output space O(n). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
Array.scale(self: Array<Quantity<"1">>, factor: Float64) -> Array<Quantity<"1">>
Array.scale(self: Array<Quantity<m>>, factor: Float64) -> Array<Quantity<m>>
Array.scale(self: Array<Quantity<cm>>, factor: Float64) -> Array<Quantity<cm>>
Array.scale(self: Array<Quantity<mm>>, factor: Float64) -> Array<Quantity<mm>>
Array.scale(self: Array<Quantity<km>>, factor: Float64) -> Array<Quantity<km>>
Array.scale(self: Array<Quantity<s>>, factor: Float64) -> Array<Quantity<s>>
Array.scale(self: Array<Quantity<h>>, factor: Float64) -> Array<Quantity<h>>
Array.scale(self: Array<Quantity<"m/s">>, factor: Float64) -> Array<Quantity<"m/s">>
Array.scale(self: Array<Quantity<"km/h">>, factor: Float64) -> Array<Quantity<"km/h">>
Array.scale(self: Array<Quantity<N>>, factor: Float64) -> Array<Quantity<N>>
Array.scale(self: Array<Quantity<"N/m">>, factor: Float64) -> Array<Quantity<"N/m">>
Array.scale(self: Array<Quantity<delta_degC>>, factor: Float64) -> Array<Quantity<delta_degC>>
Array.scale(self: Array<Quantity<delta_K>>, factor: Float64) -> Array<Quantity<delta_K>>
Array.scale(self: Array<Quantity<delta_degF>>, factor: Float64) -> Array<Quantity<delta_degF>>
Array.scale(self: Array<Quantity<kg>>, factor: Float64) -> Array<Quantity<kg>>
Array.scale(self: Array<Quantity<J>>, factor: Float64) -> Array<Quantity<J>>
Array.scale(self: Array<Quantity<kWh>>, factor: Float64) -> Array<Quantity<kWh>>
Array.scale(self: Array<Quantity<W>>, factor: Float64) -> Array<Quantity<W>>
Array.scale(self: Array<Quantity<kW>>, factor: Float64) -> Array<Quantity<kW>>
Array.scale(self: Array<Quantity<Pa>>, factor: Float64) -> Array<Quantity<Pa>>
```

Return a fresh same-unit buffer scaled by a finite Float64; point scaling is unavailable. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.set

```text
Array.set(self: Array<Int8>, index: Int64, value: Int8) -> Unit
Array.set(self: Array<UInt8>, index: Int64, value: UInt8) -> Unit
Array.set(self: Array<Int16>, index: Int64, value: Int16) -> Unit
Array.set(self: Array<UInt16>, index: Int64, value: UInt16) -> Unit
Array.set(self: Array<Int32>, index: Int64, value: Int32) -> Unit
Array.set(self: Array<UInt32>, index: Int64, value: UInt32) -> Unit
Array.set(self: Array<Int64>, index: Int64, value: Int64) -> Unit
Array.set(self: Array<UInt64>, index: Int64, value: UInt64) -> Unit
Array.set(self: Array<Float32>, index: Int64, value: Float32) -> Unit
Array.set(self: Array<Float64>, index: Int64, value: Float64) -> Unit
Array.set(self: Array<Decimal>, index: Int64, value: Decimal) -> Unit
Array.set(self: Array<Bool>, index: Int64, value: Bool) -> Unit
```

Replace an existing element, updating exact sorted metadata from adjacent comparisons. Invalid indices, dtype mismatches, or nonfinite Float64 values fail before mutation. Time O(1); auxiliary space O(1).

```text
Array.set(self: Array<String>, index: Int64, value: String) -> Unit
```

Replace an existing element, updating exact sorted metadata from adjacent comparisons. Invalid indices, dtype mismatches, or nonfinite Float64 values fail before mutation. Time O(1); auxiliary space O(1). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
Array.set(self: Array<Quantity<"1">>, index: Int64, value: Quantity<"1">) -> Unit
Array.set(self: Array<Quantity<m>>, index: Int64, value: Quantity<m>) -> Unit
Array.set(self: Array<Quantity<cm>>, index: Int64, value: Quantity<cm>) -> Unit
Array.set(self: Array<Quantity<mm>>, index: Int64, value: Quantity<mm>) -> Unit
Array.set(self: Array<Quantity<km>>, index: Int64, value: Quantity<km>) -> Unit
Array.set(self: Array<Quantity<s>>, index: Int64, value: Quantity<s>) -> Unit
Array.set(self: Array<Quantity<h>>, index: Int64, value: Quantity<h>) -> Unit
Array.set(self: Array<Quantity<"m/s">>, index: Int64, value: Quantity<"m/s">) -> Unit
Array.set(self: Array<Quantity<"km/h">>, index: Int64, value: Quantity<"km/h">) -> Unit
Array.set(self: Array<Quantity<N>>, index: Int64, value: Quantity<N>) -> Unit
Array.set(self: Array<Quantity<"N/m">>, index: Int64, value: Quantity<"N/m">) -> Unit
Array.set(self: Array<Point<degC>>, index: Int64, value: Point<degC>) -> Unit
Array.set(self: Array<Point<K>>, index: Int64, value: Point<K>) -> Unit
Array.set(self: Array<Point<degF>>, index: Int64, value: Point<degF>) -> Unit
Array.set(self: Array<Quantity<delta_degC>>, index: Int64, value: Quantity<delta_degC>) -> Unit
Array.set(self: Array<Quantity<delta_K>>, index: Int64, value: Quantity<delta_K>) -> Unit
Array.set(self: Array<Quantity<delta_degF>>, index: Int64, value: Quantity<delta_degF>) -> Unit
Array.set(self: Array<Quantity<kg>>, index: Int64, value: Quantity<kg>) -> Unit
Array.set(self: Array<Quantity<J>>, index: Int64, value: Quantity<J>) -> Unit
Array.set(self: Array<Quantity<kWh>>, index: Int64, value: Quantity<kWh>) -> Unit
Array.set(self: Array<Quantity<W>>, index: Int64, value: Quantity<W>) -> Unit
Array.set(self: Array<Quantity<kW>>, index: Int64, value: Quantity<kW>) -> Unit
Array.set(self: Array<Quantity<Pa>>, index: Int64, value: Quantity<Pa>) -> Unit
```

Replace an existing element, updating exact sorted metadata from adjacent comparisons. Invalid indices, dtype mismatches, or nonfinite Float64 values fail before mutation. Time O(1); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.slice

```text
Array.slice(self: Array<Int8>, start: Int64, stop: Int64) -> Array<Int8>
Array.slice(self: Array<UInt8>, start: Int64, stop: Int64) -> Array<UInt8>
Array.slice(self: Array<Int16>, start: Int64, stop: Int64) -> Array<Int16>
Array.slice(self: Array<UInt16>, start: Int64, stop: Int64) -> Array<UInt16>
Array.slice(self: Array<Int32>, start: Int64, stop: Int64) -> Array<Int32>
Array.slice(self: Array<UInt32>, start: Int64, stop: Int64) -> Array<UInt32>
Array.slice(self: Array<Int64>, start: Int64, stop: Int64) -> Array<Int64>
Array.slice(self: Array<UInt64>, start: Int64, stop: Int64) -> Array<UInt64>
Array.slice(self: Array<Float32>, start: Int64, stop: Int64) -> Array<Float32>
Array.slice(self: Array<Float64>, start: Int64, stop: Int64) -> Array<Float64>
Array.slice(self: Array<Decimal>, start: Int64, stop: Int64) -> Array<Decimal>
Array.slice(self: Array<Bool>, start: Int64, stop: Int64) -> Array<Bool>
```

Copy the half-open range [start, stop) into an independent same-kind, same-dtype array of length/capacity k. Time O(k); allocated output space O(k).

```text
Array.slice(self: Array<String>, start: Int64, stop: Int64) -> Array<String>
```

Copy the half-open range [start, stop) into an independent same-kind, same-dtype array of length/capacity k. Time O(k); allocated output space O(k). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
Array.slice(self: Array<Quantity<"1">>, start: Int64, stop: Int64) -> Array<Quantity<"1">>
Array.slice(self: Array<Quantity<m>>, start: Int64, stop: Int64) -> Array<Quantity<m>>
Array.slice(self: Array<Quantity<cm>>, start: Int64, stop: Int64) -> Array<Quantity<cm>>
Array.slice(self: Array<Quantity<mm>>, start: Int64, stop: Int64) -> Array<Quantity<mm>>
Array.slice(self: Array<Quantity<km>>, start: Int64, stop: Int64) -> Array<Quantity<km>>
Array.slice(self: Array<Quantity<s>>, start: Int64, stop: Int64) -> Array<Quantity<s>>
Array.slice(self: Array<Quantity<h>>, start: Int64, stop: Int64) -> Array<Quantity<h>>
Array.slice(self: Array<Quantity<"m/s">>, start: Int64, stop: Int64) -> Array<Quantity<"m/s">>
Array.slice(self: Array<Quantity<"km/h">>, start: Int64, stop: Int64) -> Array<Quantity<"km/h">>
Array.slice(self: Array<Quantity<N>>, start: Int64, stop: Int64) -> Array<Quantity<N>>
Array.slice(self: Array<Quantity<"N/m">>, start: Int64, stop: Int64) -> Array<Quantity<"N/m">>
Array.slice(self: Array<Point<degC>>, start: Int64, stop: Int64) -> Array<Point<degC>>
Array.slice(self: Array<Point<K>>, start: Int64, stop: Int64) -> Array<Point<K>>
Array.slice(self: Array<Point<degF>>, start: Int64, stop: Int64) -> Array<Point<degF>>
Array.slice(self: Array<Quantity<delta_degC>>, start: Int64, stop: Int64) -> Array<Quantity<delta_degC>>
Array.slice(self: Array<Quantity<delta_K>>, start: Int64, stop: Int64) -> Array<Quantity<delta_K>>
Array.slice(self: Array<Quantity<delta_degF>>, start: Int64, stop: Int64) -> Array<Quantity<delta_degF>>
Array.slice(self: Array<Quantity<kg>>, start: Int64, stop: Int64) -> Array<Quantity<kg>>
Array.slice(self: Array<Quantity<J>>, start: Int64, stop: Int64) -> Array<Quantity<J>>
Array.slice(self: Array<Quantity<kWh>>, start: Int64, stop: Int64) -> Array<Quantity<kWh>>
Array.slice(self: Array<Quantity<W>>, start: Int64, stop: Int64) -> Array<Quantity<W>>
Array.slice(self: Array<Quantity<kW>>, start: Int64, stop: Int64) -> Array<Quantity<kW>>
Array.slice(self: Array<Quantity<Pa>>, start: Int64, stop: Int64) -> Array<Quantity<Pa>>
```

Copy the half-open range [start, stop) into an independent same-kind, same-dtype array of length/capacity k. Time O(k); allocated output space O(k). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.snapshot

```text
Array.snapshot(self: Array<Int8>) -> FrozenArray<Int8>
```

Copy live elements once into an immutable FrozenArray<Int8>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
Array.snapshot(self: Array<UInt8>) -> FrozenArray<UInt8>
```

Copy live elements once into an immutable FrozenArray<UInt8>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
Array.snapshot(self: Array<Int16>) -> FrozenArray<Int16>
```

Copy live elements once into an immutable FrozenArray<Int16>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
Array.snapshot(self: Array<UInt16>) -> FrozenArray<UInt16>
```

Copy live elements once into an immutable FrozenArray<UInt16>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
Array.snapshot(self: Array<Int32>) -> FrozenArray<Int32>
```

Copy live elements once into an immutable FrozenArray<Int32>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
Array.snapshot(self: Array<UInt32>) -> FrozenArray<UInt32>
```

Copy live elements once into an immutable FrozenArray<UInt32>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
Array.snapshot(self: Array<Int64>) -> FrozenArray<Int64>
```

Copy live elements once into an immutable FrozenArray<Int64>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
Array.snapshot(self: Array<UInt64>) -> FrozenArray<UInt64>
```

Copy live elements once into an immutable FrozenArray<UInt64>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
Array.snapshot(self: Array<Float32>) -> FrozenArray<Float32>
```

Copy live elements once into an immutable FrozenArray<Float32>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
Array.snapshot(self: Array<Float64>) -> FrozenArray<Float64>
```

Copy live elements once into an immutable FrozenArray<Float64>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Checked CPU cluster repetitions register immutable numerical inputs once per compatible host and share native read-only mappings among its workers; unsupported platforms or isolated namespaces use bounded private transport/imports. Later calls can reuse the bounded immutable input cache. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

```text
Array.snapshot(self: Array<Decimal>) -> FrozenArray<Decimal>
```

Copy live elements once into an immutable FrozenArray<Decimal>; later source/reshape-alias writes cannot change it. Preserve NDArray shape; vectors have shape List(len()). DynamicArray spare capacity is excluded. Local parallel.repeat tasks share the frozen payload, including nested parameter aliases. Decimal transport preserves scale and signed zero in canonical 24-byte slots. Receiving frozen Decimal storage uses owned immutable handles, with no shared-page import claim. Snapshot allocation uses the shared 64 MiB array-heap budget. Time O(n + r); allocated output space O(n + r), for n live elements and r axes.

## Array.sort

```text
Array.sort(self: Array<Int8>) -> Unit
Array.sort(self: Array<UInt8>) -> Unit
Array.sort(self: Array<Int16>) -> Unit
Array.sort(self: Array<UInt16>) -> Unit
Array.sort(self: Array<Int32>) -> Unit
Array.sort(self: Array<UInt32>) -> Unit
Array.sort(self: Array<Int64>) -> Unit
Array.sort(self: Array<UInt64>) -> Unit
Array.sort(self: Array<Float32>) -> Unit
Array.sort(self: Array<Float64>) -> Unit
Array.sort(self: Array<Decimal>) -> Unit
Array.sort(self: Array<Bool>) -> Unit
```

Sort in place ascending with heapsort; unstable for equal values. Numeric arrays use their declared dtype, Strings compare case sensitively, and Bools order false before true. Time O(n log n) comparisons; auxiliary space O(1).

```text
Array.sort(self: Array<String>) -> Unit
```

Sort in place ascending with heapsort; unstable for equal values. Numeric arrays use their declared dtype, Strings compare case sensitively, and Bools order false before true. Time O(n log n) comparisons; auxiliary space O(1). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
Array.sort(self: Array<Quantity<"1">>) -> Unit
Array.sort(self: Array<Quantity<m>>) -> Unit
Array.sort(self: Array<Quantity<cm>>) -> Unit
Array.sort(self: Array<Quantity<mm>>) -> Unit
Array.sort(self: Array<Quantity<km>>) -> Unit
Array.sort(self: Array<Quantity<s>>) -> Unit
Array.sort(self: Array<Quantity<h>>) -> Unit
Array.sort(self: Array<Quantity<"m/s">>) -> Unit
Array.sort(self: Array<Quantity<"km/h">>) -> Unit
Array.sort(self: Array<Quantity<N>>) -> Unit
Array.sort(self: Array<Quantity<"N/m">>) -> Unit
Array.sort(self: Array<Point<degC>>) -> Unit
Array.sort(self: Array<Point<K>>) -> Unit
Array.sort(self: Array<Point<degF>>) -> Unit
Array.sort(self: Array<Quantity<delta_degC>>) -> Unit
Array.sort(self: Array<Quantity<delta_K>>) -> Unit
Array.sort(self: Array<Quantity<delta_degF>>) -> Unit
Array.sort(self: Array<Quantity<kg>>) -> Unit
Array.sort(self: Array<Quantity<J>>) -> Unit
Array.sort(self: Array<Quantity<kWh>>) -> Unit
Array.sort(self: Array<Quantity<W>>) -> Unit
Array.sort(self: Array<Quantity<kW>>) -> Unit
Array.sort(self: Array<Quantity<Pa>>) -> Unit
```

Sort in place ascending with heapsort; unstable for equal values. Numeric arrays use their declared dtype, Strings compare case sensitively, and Bools order false before true. Time O(n log n) comparisons; auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.std

```text
Array.std(self: Array<Int8>) -> Float64
Array.std(self: Array<UInt8>) -> Float64
Array.std(self: Array<Int16>) -> Float64
Array.std(self: Array<UInt16>) -> Float64
Array.std(self: Array<Int32>) -> Float64
Array.std(self: Array<UInt32>) -> Float64
Array.std(self: Array<Int64>) -> Float64
Array.std(self: Array<UInt64>) -> Float64
```

Return population standard deviation (ddof=0) as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Integer values are converted to Float64 and may round beyond 2^53; nonfinite results raise R3001.

```text
Array.std(self: Array<Float32>) -> Float64
```

Return population standard deviation (ddof=0) as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
Array.std(self: Array<Float64>) -> Float64
```

Return population standard deviation (ddof=0) as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001.

```text
Array.std(self: Array<Quantity<"1">>) -> Quantity<"1">
Array.std(self: Array<Quantity<m>>) -> Quantity<m>
Array.std(self: Array<Quantity<cm>>) -> Quantity<cm>
Array.std(self: Array<Quantity<mm>>) -> Quantity<mm>
Array.std(self: Array<Quantity<km>>) -> Quantity<km>
Array.std(self: Array<Quantity<s>>) -> Quantity<s>
Array.std(self: Array<Quantity<h>>) -> Quantity<h>
Array.std(self: Array<Quantity<"m/s">>) -> Quantity<"m/s">
Array.std(self: Array<Quantity<"km/h">>) -> Quantity<"km/h">
Array.std(self: Array<Quantity<N>>) -> Quantity<N>
Array.std(self: Array<Quantity<"N/m">>) -> Quantity<"N/m">
Array.std(self: Array<Point<degC>>) -> Quantity<delta_degC>
Array.std(self: Array<Point<K>>) -> Quantity<delta_K>
Array.std(self: Array<Point<degF>>) -> Quantity<delta_degF>
Array.std(self: Array<Quantity<delta_degC>>) -> Quantity<delta_degC>
Array.std(self: Array<Quantity<delta_K>>) -> Quantity<delta_K>
Array.std(self: Array<Quantity<delta_degF>>) -> Quantity<delta_degF>
Array.std(self: Array<Quantity<kg>>) -> Quantity<kg>
Array.std(self: Array<Quantity<J>>) -> Quantity<J>
Array.std(self: Array<Quantity<kWh>>) -> Quantity<kWh>
Array.std(self: Array<Quantity<W>>) -> Quantity<W>
Array.std(self: Array<Quantity<kW>>) -> Quantity<kW>
Array.std(self: Array<Quantity<Pa>>) -> Quantity<Pa>
```

Return population standard deviation in the original quantity unit or the Point difference unit; empty arrays fail. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.sub

```text
Array.sub(self: Array<Int8>, other: Array<Int8>) -> Array<Int8>
Array.sub(self: Array<UInt8>, other: Array<UInt8>) -> Array<UInt8>
Array.sub(self: Array<Int16>, other: Array<Int16>) -> Array<Int16>
Array.sub(self: Array<UInt16>, other: Array<UInt16>) -> Array<UInt16>
Array.sub(self: Array<Int32>, other: Array<Int32>) -> Array<Int32>
Array.sub(self: Array<UInt32>, other: Array<UInt32>) -> Array<UInt32>
Array.sub(self: Array<Int64>, other: Array<Int64>) -> Array<Int64>
Array.sub(self: Array<UInt64>, other: Array<UInt64>) -> Array<UInt64>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Integer arithmetic overflow raises R3001.

```text
Array.sub(self: Array<Float32>, other: Array<Float32>) -> Array<Float32>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
Array.sub(self: Array<Float64>, other: Array<Float64>) -> Array<Float64>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Nonfinite arithmetic results raise R3001.

```text
Array.sub(self: Array<Decimal>, other: Array<Decimal>) -> Array<Decimal>
```

Return a new typed array using elementwise arithmetic on equal-length arrays; inputs are unchanged. Time O(n); allocated output space O(n). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
Array.sub(self: Array<Quantity<"1">>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Quantity<m>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Quantity<cm>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Quantity<mm>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Quantity<km>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Quantity<s>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Quantity<h>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Quantity<"m/s">>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Quantity<"km/h">>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Quantity<N>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Quantity<"N/m">>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Point<degC>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Point<K>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Point<degF>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Quantity<delta_degC>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Quantity<delta_K>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Quantity<delta_degF>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Quantity<kg>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Quantity<J>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Quantity<kWh>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Quantity<W>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Quantity<kW>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
Array.sub(self: Array<Quantity<Pa>>, other: Array<QuantityOrPoint<unit>>) -> Array<physical_result>
```

Return fresh elementwise physical arithmetic of equal-length buffers; affine point rules and registered derived dimensions determine the result type. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.sum

```text
Array.sum(self: Array<Int8>) -> Int8
Array.sum(self: Array<UInt8>) -> UInt8
Array.sum(self: Array<Int16>) -> Int16
Array.sum(self: Array<UInt16>) -> UInt16
Array.sum(self: Array<Int32>) -> Int32
Array.sum(self: Array<UInt32>) -> UInt32
Array.sum(self: Array<Int64>) -> Int64
Array.sum(self: Array<UInt64>) -> UInt64
```

Return the element sum in the declared dtype; an empty sum is zero. Time O(n); auxiliary space O(1). Integer arithmetic overflow raises R3001.

```text
Array.sum(self: Array<Float32>) -> Float32
```

Return the element sum in the declared dtype; an empty sum is zero. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
Array.sum(self: Array<Float64>) -> Float64
```

Return the element sum in the declared dtype; an empty sum is zero. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001.

```text
Array.sum(self: Array<Decimal>) -> Decimal
```

Return the element sum in the declared dtype; an empty sum is zero. Time O(n); auxiliary space O(1). Each operation uses the fixed 34-digit half-even Decimal policy; no binary conversion occurs. Decimal arithmetic failures raise R3001.

```text
Array.sum(self: Array<Quantity<"1">>) -> Quantity<"1">
Array.sum(self: Array<Quantity<m>>) -> Quantity<m>
Array.sum(self: Array<Quantity<cm>>) -> Quantity<cm>
Array.sum(self: Array<Quantity<mm>>) -> Quantity<mm>
Array.sum(self: Array<Quantity<km>>) -> Quantity<km>
Array.sum(self: Array<Quantity<s>>) -> Quantity<s>
Array.sum(self: Array<Quantity<h>>) -> Quantity<h>
Array.sum(self: Array<Quantity<"m/s">>) -> Quantity<"m/s">
Array.sum(self: Array<Quantity<"km/h">>) -> Quantity<"km/h">
Array.sum(self: Array<Quantity<N>>) -> Quantity<N>
Array.sum(self: Array<Quantity<"N/m">>) -> Quantity<"N/m">
Array.sum(self: Array<Quantity<delta_degC>>) -> Quantity<delta_degC>
Array.sum(self: Array<Quantity<delta_K>>) -> Quantity<delta_K>
Array.sum(self: Array<Quantity<delta_degF>>) -> Quantity<delta_degF>
Array.sum(self: Array<Quantity<kg>>) -> Quantity<kg>
Array.sum(self: Array<Quantity<J>>) -> Quantity<J>
Array.sum(self: Array<Quantity<kWh>>) -> Quantity<kWh>
Array.sum(self: Array<Quantity<W>>) -> Quantity<W>
Array.sum(self: Array<Quantity<kW>>) -> Quantity<kW>
Array.sum(self: Array<Quantity<Pa>>) -> Quantity<Pa>
```

Return the sum in the declared quantity unit; an empty sum is zero in that unit. Point sums are unavailable. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.to

```text
Array.to(self: Array<Quantity<"1">>, target_unit: String) -> Array<Quantity<target_unit>>
Array.to(self: Array<Quantity<m>>, target_unit: String) -> Array<Quantity<target_unit>>
Array.to(self: Array<Quantity<cm>>, target_unit: String) -> Array<Quantity<target_unit>>
Array.to(self: Array<Quantity<mm>>, target_unit: String) -> Array<Quantity<target_unit>>
Array.to(self: Array<Quantity<km>>, target_unit: String) -> Array<Quantity<target_unit>>
Array.to(self: Array<Quantity<s>>, target_unit: String) -> Array<Quantity<target_unit>>
Array.to(self: Array<Quantity<h>>, target_unit: String) -> Array<Quantity<target_unit>>
Array.to(self: Array<Quantity<"m/s">>, target_unit: String) -> Array<Quantity<target_unit>>
Array.to(self: Array<Quantity<"km/h">>, target_unit: String) -> Array<Quantity<target_unit>>
Array.to(self: Array<Quantity<N>>, target_unit: String) -> Array<Quantity<target_unit>>
Array.to(self: Array<Quantity<"N/m">>, target_unit: String) -> Array<Quantity<target_unit>>
Array.to(self: Array<Point<degC>>, target_unit: String) -> Array<Point<target_unit>>
Array.to(self: Array<Point<K>>, target_unit: String) -> Array<Point<target_unit>>
Array.to(self: Array<Point<degF>>, target_unit: String) -> Array<Point<target_unit>>
Array.to(self: Array<Quantity<delta_degC>>, target_unit: String) -> Array<Quantity<target_unit>>
Array.to(self: Array<Quantity<delta_K>>, target_unit: String) -> Array<Quantity<target_unit>>
Array.to(self: Array<Quantity<delta_degF>>, target_unit: String) -> Array<Quantity<target_unit>>
Array.to(self: Array<Quantity<kg>>, target_unit: String) -> Array<Quantity<target_unit>>
Array.to(self: Array<Quantity<J>>, target_unit: String) -> Array<Quantity<target_unit>>
Array.to(self: Array<Quantity<kWh>>, target_unit: String) -> Array<Quantity<target_unit>>
Array.to(self: Array<Quantity<W>>, target_unit: String) -> Array<Quantity<target_unit>>
Array.to(self: Array<Quantity<kW>>, target_unit: String) -> Array<Quantity<target_unit>>
Array.to(self: Array<Quantity<Pa>>, target_unit: String) -> Array<Quantity<target_unit>>
```

Convert to a literal compatible target unit in a fresh buffer, including a same-unit request. The receiver and its aliases remain unchanged. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.to_float

```text
Array.to_float(self: Array<Int8>) -> Array<Float64>
Array.to_float(self: Array<UInt8>) -> Array<Float64>
Array.to_float(self: Array<Int16>) -> Array<Float64>
Array.to_float(self: Array<UInt16>) -> Array<Float64>
Array.to_float(self: Array<Int32>) -> Array<Float64>
Array.to_float(self: Array<UInt32>) -> Array<Float64>
Array.to_float(self: Array<Int64>) -> Array<Float64>
Array.to_float(self: Array<UInt64>) -> Array<Float64>
Array.to_float(self: Array<Float32>) -> Array<Float64>
Array.to_float(self: Array<Float64>) -> Array<Float64>
Array.to_float(self: Array<Decimal>) -> Array<Float64>
```

Return an independent same-kind Float64 array. Conversion is explicit and permits binary rounding, including Decimal underflow to zero; finite overflow fails. Time O(n); allocated output space O(n).

## Array.to_list

```text
Array.to_list(self: Array<Int8>) -> List
Array.to_list(self: Array<UInt8>) -> List
Array.to_list(self: Array<Int16>) -> List
Array.to_list(self: Array<UInt16>) -> List
Array.to_list(self: Array<Int32>) -> List
Array.to_list(self: Array<UInt32>) -> List
Array.to_list(self: Array<Int64>) -> List
Array.to_list(self: Array<UInt64>) -> List
Array.to_list(self: Array<Float32>) -> List
Array.to_list(self: Array<Float64>) -> List
Array.to_list(self: Array<Decimal>) -> List
Array.to_list(self: Array<Bool>) -> List
```

Copy typed elements into a new mixed-value List. The array is unchanged. Time O(n); allocated output space O(n).

```text
Array.to_list(self: Array<String>) -> List
```

Copy typed elements into a new mixed-value List. The array is unchanged. Time O(n); allocated output space O(n). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected.

```text
Array.to_list(self: Array<Quantity<"1">>) -> List
Array.to_list(self: Array<Quantity<m>>) -> List
Array.to_list(self: Array<Quantity<cm>>) -> List
Array.to_list(self: Array<Quantity<mm>>) -> List
Array.to_list(self: Array<Quantity<km>>) -> List
Array.to_list(self: Array<Quantity<s>>) -> List
Array.to_list(self: Array<Quantity<h>>) -> List
Array.to_list(self: Array<Quantity<"m/s">>) -> List
Array.to_list(self: Array<Quantity<"km/h">>) -> List
Array.to_list(self: Array<Quantity<N>>) -> List
Array.to_list(self: Array<Quantity<"N/m">>) -> List
Array.to_list(self: Array<Point<degC>>) -> List
Array.to_list(self: Array<Point<K>>) -> List
Array.to_list(self: Array<Point<degF>>) -> List
Array.to_list(self: Array<Quantity<delta_degC>>) -> List
Array.to_list(self: Array<Quantity<delta_K>>) -> List
Array.to_list(self: Array<Quantity<delta_degF>>) -> List
Array.to_list(self: Array<Quantity<kg>>) -> List
Array.to_list(self: Array<Quantity<J>>) -> List
Array.to_list(self: Array<Quantity<kWh>>) -> List
Array.to_list(self: Array<Quantity<W>>) -> List
Array.to_list(self: Array<Quantity<kW>>) -> List
Array.to_list(self: Array<Quantity<Pa>>) -> List
```

Copy typed elements into a new mixed-value List. The array is unchanged. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.to_tensor

```text
Array.to_tensor(self: Array<Float32>, rows: Int64, cols: Int64) -> Tensor
Array.to_tensor(self: Array<Float64>, rows: Int64, cols: Int64) -> Tensor
```

Copy numeric elements in row-major order to a detached Tensor preserving its Float32 or Float64 dtype. Positive rows × cols must equal length. Integer arrays must first call to_float() explicitly. This bridge needs no import; Tensor operations require aner.tensor or another numerical module. Time O(n); allocated output space O(n).

## Array.unit

```text
Array.unit(self: Array<Quantity<"1">>) -> String
Array.unit(self: Array<Quantity<m>>) -> String
Array.unit(self: Array<Quantity<cm>>) -> String
Array.unit(self: Array<Quantity<mm>>) -> String
Array.unit(self: Array<Quantity<km>>) -> String
Array.unit(self: Array<Quantity<s>>) -> String
Array.unit(self: Array<Quantity<h>>) -> String
Array.unit(self: Array<Quantity<"m/s">>) -> String
Array.unit(self: Array<Quantity<"km/h">>) -> String
Array.unit(self: Array<Quantity<N>>) -> String
Array.unit(self: Array<Quantity<"N/m">>) -> String
Array.unit(self: Array<Point<degC>>) -> String
Array.unit(self: Array<Point<K>>) -> String
Array.unit(self: Array<Point<degF>>) -> String
Array.unit(self: Array<Quantity<delta_degC>>) -> String
Array.unit(self: Array<Quantity<delta_K>>) -> String
Array.unit(self: Array<Quantity<delta_degF>>) -> String
Array.unit(self: Array<Quantity<kg>>) -> String
Array.unit(self: Array<Quantity<J>>) -> String
Array.unit(self: Array<Quantity<kWh>>) -> String
Array.unit(self: Array<Quantity<W>>) -> String
Array.unit(self: Array<Quantity<kW>>) -> String
Array.unit(self: Array<Quantity<Pa>>) -> String
```

Return the exact declared unit code. Time O(1); bounded output space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.values

```text
Array.values(self: Array<Quantity<"1">>) -> Array<Float64>
Array.values(self: Array<Quantity<m>>) -> Array<Float64>
Array.values(self: Array<Quantity<cm>>) -> Array<Float64>
Array.values(self: Array<Quantity<mm>>) -> Array<Float64>
Array.values(self: Array<Quantity<km>>) -> Array<Float64>
Array.values(self: Array<Quantity<s>>) -> Array<Float64>
Array.values(self: Array<Quantity<h>>) -> Array<Float64>
Array.values(self: Array<Quantity<"m/s">>) -> Array<Float64>
Array.values(self: Array<Quantity<"km/h">>) -> Array<Float64>
Array.values(self: Array<Quantity<N>>) -> Array<Float64>
Array.values(self: Array<Quantity<"N/m">>) -> Array<Float64>
Array.values(self: Array<Point<degC>>) -> Array<Float64>
Array.values(self: Array<Point<K>>) -> Array<Float64>
Array.values(self: Array<Point<degF>>) -> Array<Float64>
Array.values(self: Array<Quantity<delta_degC>>) -> Array<Float64>
Array.values(self: Array<Quantity<delta_K>>) -> Array<Float64>
Array.values(self: Array<Quantity<delta_degF>>) -> Array<Float64>
Array.values(self: Array<Quantity<kg>>) -> Array<Float64>
Array.values(self: Array<Quantity<J>>) -> Array<Float64>
Array.values(self: Array<Quantity<kWh>>) -> Array<Float64>
Array.values(self: Array<Quantity<W>>) -> Array<Float64>
Array.values(self: Array<Quantity<kW>>) -> Array<Float64>
Array.values(self: Array<Quantity<Pa>>) -> Array<Float64>
```

Explicitly project detached Float64 magnitudes in the current unit. This returned buffer has no physical unit; retain unit() separately for exported data. Time O(n); allocated output space O(n). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array.variance

```text
Array.variance(self: Array<Int8>) -> Float64
Array.variance(self: Array<UInt8>) -> Float64
Array.variance(self: Array<Int16>) -> Float64
Array.variance(self: Array<UInt16>) -> Float64
Array.variance(self: Array<Int32>) -> Float64
Array.variance(self: Array<UInt32>) -> Float64
Array.variance(self: Array<Int64>) -> Float64
Array.variance(self: Array<UInt64>) -> Float64
```

Return population variance (divide by n, ddof=0) as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Integer values are converted to Float64 and may round beyond 2^53; nonfinite results raise R3001.

```text
Array.variance(self: Array<Float32>) -> Float64
```

Return population variance (divide by n, ddof=0) as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001. Sum and dot accumulate in Float64 and round the final result to Float32; other arithmetic retains Float32 rounding.

```text
Array.variance(self: Array<Float64>) -> Float64
```

Return population variance (divide by n, ddof=0) as Float64; empty arrays raise R3001. Time O(n); auxiliary space O(1). Nonfinite arithmetic results raise R3001.

```text
Array.variance(self: Array<Quantity<"1">>) -> Quantity<"1">
```

Return population variance only when squared dimensions have a registered canonical linear unit; empty arrays fail. Time O(n); auxiliary space O(1). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Bool>

```text
Array<Bool>(size: Int64, fill: Bool) -> Array<Bool>
```

Create a fixed-length typed contiguous Array<Bool> without an import, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Bool slots use 1 byte each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## Array<Decimal>

```text
Array<Decimal>(size: Int64, fill: Decimal) -> Array<Decimal>
```

Create a fixed-length typed contiguous Array<Decimal> without an import, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Contiguous slots retain immutable Decimal values; slot and bounded coefficient storage count toward the array-heap budget. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## Array<Float32>

```text
Array<Float32>(size: Int64, fill: Float32) -> Array<Float32>
```

Create a fixed-length typed contiguous Array<Float32> without an import, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float32 slots use 4 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## Array<Float64>

```text
Array<Float64>(size: Int64, fill: Float64) -> Array<Float64>
```

Create a fixed-length typed contiguous Array<Float64> without an import, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## Array<Int16>

```text
Array<Int16>(size: Int64, fill: Int16) -> Array<Int16>
```

Create a fixed-length typed contiguous Array<Int16> without an import, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Int16 slots use 2 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## Array<Int32>

```text
Array<Int32>(size: Int64, fill: Int32) -> Array<Int32>
```

Create a fixed-length typed contiguous Array<Int32> without an import, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Int32 slots use 4 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## Array<Int64>

```text
Array<Int64>(size: Int64, fill: Int64) -> Array<Int64>
```

Create a fixed-length typed contiguous Array<Int64> without an import, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Int64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## Array<Int8>

```text
Array<Int8>(size: Int64, fill: Int8) -> Array<Int8>
```

Create a fixed-length typed contiguous Array<Int8> without an import, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Int8 slots use 1 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## Array<Point<K>>

```text
Array<Point<K>>(size: Int64, fill: Point<K>) -> Array<Point<K>>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Point<degC>>

```text
Array<Point<degC>>(size: Int64, fill: Point<degC>) -> Array<Point<degC>>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Point<degF>>

```text
Array<Point<degF>>(size: Int64, fill: Point<degF>) -> Array<Point<degF>>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<"1">>

```text
Array<Quantity<"1">>(size: Int64, fill: Quantity<"1">) -> Array<Quantity<"1">>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<"N/m">>

```text
Array<Quantity<"N/m">>(size: Int64, fill: Quantity<"N/m">) -> Array<Quantity<"N/m">>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<"km/h">>

```text
Array<Quantity<"km/h">>(size: Int64, fill: Quantity<"km/h">) -> Array<Quantity<"km/h">>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<"m/s">>

```text
Array<Quantity<"m/s">>(size: Int64, fill: Quantity<"m/s">) -> Array<Quantity<"m/s">>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<J>>

```text
Array<Quantity<J>>(size: Int64, fill: Quantity<J>) -> Array<Quantity<J>>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<N>>

```text
Array<Quantity<N>>(size: Int64, fill: Quantity<N>) -> Array<Quantity<N>>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<Pa>>

```text
Array<Quantity<Pa>>(size: Int64, fill: Quantity<Pa>) -> Array<Quantity<Pa>>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<W>>

```text
Array<Quantity<W>>(size: Int64, fill: Quantity<W>) -> Array<Quantity<W>>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<cm>>

```text
Array<Quantity<cm>>(size: Int64, fill: Quantity<cm>) -> Array<Quantity<cm>>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<delta_K>>

```text
Array<Quantity<delta_K>>(size: Int64, fill: Quantity<delta_K>) -> Array<Quantity<delta_K>>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<delta_degC>>

```text
Array<Quantity<delta_degC>>(size: Int64, fill: Quantity<delta_degC>) -> Array<Quantity<delta_degC>>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<delta_degF>>

```text
Array<Quantity<delta_degF>>(size: Int64, fill: Quantity<delta_degF>) -> Array<Quantity<delta_degF>>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<h>>

```text
Array<Quantity<h>>(size: Int64, fill: Quantity<h>) -> Array<Quantity<h>>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<kW>>

```text
Array<Quantity<kW>>(size: Int64, fill: Quantity<kW>) -> Array<Quantity<kW>>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<kWh>>

```text
Array<Quantity<kWh>>(size: Int64, fill: Quantity<kWh>) -> Array<Quantity<kWh>>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<kg>>

```text
Array<Quantity<kg>>(size: Int64, fill: Quantity<kg>) -> Array<Quantity<kg>>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<km>>

```text
Array<Quantity<km>>(size: Int64, fill: Quantity<km>) -> Array<Quantity<km>>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<m>>

```text
Array<Quantity<m>>(size: Int64, fill: Quantity<m>) -> Array<Quantity<m>>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<mm>>

```text
Array<Quantity<mm>>(size: Int64, fill: Quantity<mm>) -> Array<Quantity<mm>>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<Quantity<s>>

```text
Array<Quantity<s>>(size: Int64, fill: Quantity<s>) -> Array<Quantity<s>>
```

Create a fixed-length typed contiguous Array<Float64> with aner.units, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed Float64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit). Requires import aner.units. One packed Float64 buffer carries immutable unit metadata; exact unit/kind is required for fills, writes and searches. No per-element objects or implicit conversion.

## Array<String>

```text
Array<String>(size: Int64, fill: String) -> Array<String>
```

Create a fixed-length typed contiguous Array<String> without an import, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Copying String payloads adds their byte time and space; growing/reserving storage also copies retained String bytes. Comparisons add the bytes inspected. Contiguous String slots own their UTF-8 text; String payload bytes add storage. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## Array<UInt16>

```text
Array<UInt16>(size: Int64, fill: UInt16) -> Array<UInt16>
```

Create a fixed-length typed contiguous Array<UInt16> without an import, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed UInt16 slots use 2 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## Array<UInt32>

```text
Array<UInt32>(size: Int64, fill: UInt32) -> Array<UInt32>
```

Create a fixed-length typed contiguous Array<UInt32> without an import, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed UInt32 slots use 4 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## Array<UInt64>

```text
Array<UInt64>(size: Int64, fill: UInt64) -> Array<UInt64>
```

Create a fixed-length typed contiguous Array<UInt64> without an import, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed UInt64 slots use 8 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).

## Array<UInt8>

```text
Array<UInt8>(size: Int64, fill: UInt8) -> Array<UInt8>
```

Create a fixed-length typed contiguous Array<UInt8> without an import, containing size copies of fill. Length and capacity stay fixed; resizing methods are unavailable. Time O(n); allocated space O(n). Native unboxed UInt8 slots use 1 bytes each. Array buffers and String payloads share a 64 MiB array-heap budget; element width and retained buffers can lower the usable count (10,000,000 Float64 elements do not fit).
