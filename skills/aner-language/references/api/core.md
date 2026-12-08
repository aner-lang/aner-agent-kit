# core in Aner 0.1.3

See the requirements of the selected operation.

## Bytes

```text
Bytes() -> Bytes
```

Create empty immutable unsigned-byte storage. Copies share read-only storage. Time O(1); additional space O(1).

## D

```text
D(value: decimal literal) -> Decimal
```

Construct an immutable finite Decimal with up to 34 significant decimal digits. Exact inputs that exceed the supported precision or range fail; no binary floating conversion is implicit. No import is required. This literal form accepts D(0.1); it does not accept a Float64 variable or binary arithmetic expression.

```text
D(value: String) -> Decimal
```

Construct an immutable finite Decimal with up to 34 significant decimal digits. Exact inputs that exceed the supported precision or range fail; no binary floating conversion is implicit. No import is required. Prefer this form for runtime decimal text.

```text
D(value: Int8) -> Decimal
D(value: UInt8) -> Decimal
D(value: Int16) -> Decimal
D(value: UInt16) -> Decimal
D(value: Int32) -> Decimal
D(value: UInt32) -> Decimal
D(value: Int64) -> Decimal
D(value: UInt64) -> Decimal
D(value: Decimal) -> Decimal
```

Construct an immutable finite Decimal with up to 34 significant decimal digits. Exact inputs that exceed the supported precision or range fail; no binary floating conversion is implicit. No import is required.

```text
D(value: Number) -> Decimal
```

Construct an immutable finite Decimal with up to 34 significant decimal digits. Exact inputs that exceed the supported precision or range fail; no binary floating conversion is implicit. No import is required. A Number is accepted only when its retained value is an integer; binary-floating Number values fail.

## Date

```text
Date(year: Int64, month: Int64, day: Int64) -> Date
```

Construct an immutable Gregorian calendar date in years 1 through 9999; validate leap years and month/day bounds. Time O(1); additional space O(1).

## DateTime

```text
DateTime(date: Date, time: Time) -> DateTime
DateTime(date: Date, time: Time, offset_minutes: Int64) -> DateTime
```

Construct an immutable instant from civil Date/Time at a fixed offset; omitted offset means UTC. Offset magnitude is at most 14:00. Time O(1); additional space O(1).

## Decimal

```text
Decimal(value: decimal literal) -> Decimal
```

Construct an immutable finite Decimal with up to 34 significant decimal digits. Exact inputs that exceed the supported precision or range fail; no binary floating conversion is implicit. No import is required. This literal form accepts D(0.1); it does not accept a Float64 variable or binary arithmetic expression.

```text
Decimal(value: String) -> Decimal
```

Construct an immutable finite Decimal with up to 34 significant decimal digits. Exact inputs that exceed the supported precision or range fail; no binary floating conversion is implicit. No import is required. Prefer this form for runtime decimal text.

```text
Decimal(value: Int8) -> Decimal
Decimal(value: UInt8) -> Decimal
Decimal(value: Int16) -> Decimal
Decimal(value: UInt16) -> Decimal
Decimal(value: Int32) -> Decimal
Decimal(value: UInt32) -> Decimal
Decimal(value: Int64) -> Decimal
Decimal(value: UInt64) -> Decimal
Decimal(value: Decimal) -> Decimal
```

Construct an immutable finite Decimal with up to 34 significant decimal digits. Exact inputs that exceed the supported precision or range fail; no binary floating conversion is implicit. No import is required.

```text
Decimal(value: Number) -> Decimal
```

Construct an immutable finite Decimal with up to 34 significant decimal digits. Exact inputs that exceed the supported precision or range fail; no binary floating conversion is implicit. No import is required. A Number is accepted only when its retained value is an integer; binary-floating Number values fail.

## Dictionary

```text
Dictionary() -> Dictionary
```

Create an empty mutable Dictionary without an import. Values may mix types; keys use strict scalar equality. Traversal preserves insertion order. Time O(1); allocated space O(1).

## Duration

```text
Duration(nanoseconds: Int64) -> Duration
```

Construct an exact signed Int64 nanosecond quantity. No implicit floating-point rounding. Time O(1); additional space O(1).

## Float32

```text
Float32(value: Number) -> Float32
```

Explicitly convert a numeric value to Float32, permitting rounding and underflow. Finite overflow is rejected; implicit conversions require exact representation. Time O(1); space O(1).

## Float64

```text
Float64(value: Number) -> Float64
```

Explicitly convert a numeric value to Float64, permitting integer rounding. Implicit conversions require exact representability instead. Time O(1); space O(1).

```text
Float64(value: Decimal) -> Float64
```

Explicitly convert Decimal to binary64, permitting rounding and underflow to zero; finite overflow fails with R1003. No import is required.

## Int16

```text
Int16(value: Number) -> Int16
```

Explicit checked integer conversion. Integer values must fit; finite floats truncate toward zero and must fit. Negative values cannot convert to unsigned types. Time O(1); space O(1).

```text
Int16(value: Decimal) -> Int16
```

Explicitly convert Decimal to Int16, truncating toward zero and checking the destination range. Out-of-range values fail with R1003. No import is required.

## Int32

```text
Int32(value: Number) -> Int32
```

Explicit checked integer conversion. Integer values must fit; finite floats truncate toward zero and must fit. Negative values cannot convert to unsigned types. Time O(1); space O(1).

```text
Int32(value: Decimal) -> Int32
```

Explicitly convert Decimal to Int32, truncating toward zero and checking the destination range. Out-of-range values fail with R1003. No import is required.

## Int64

```text
Int64(value: Number) -> Int64
```

Explicitly convert a numeric value to Int64. Finite in-range floats truncate toward zero; invalid bounds or non-finite values fail. Time O(1); space O(1).

```text
Int64(value: Decimal) -> Int64
```

Explicitly convert Decimal to Int64, truncating toward zero and checking the destination range. Out-of-range values fail with R1003. No import is required.

## Int8

```text
Int8(value: Number) -> Int8
```

Explicit checked integer conversion. Integer values must fit; finite floats truncate toward zero and must fit. Negative values cannot convert to unsigned types. Time O(1); space O(1).

```text
Int8(value: Decimal) -> Int8
```

Explicitly convert Decimal to Int8, truncating toward zero and checking the destination range. Out-of-range values fail with R1003. No import is required.

## List

```text
List(...value: Any) -> List
```

Create a mutable, ordered mixed-value List without an import. Duplicates and null are allowed. Time O(k); allocated space O(k) for k inputs. Copying an owned String or native value adds its copy time and space; nested collections and objects share references.

## Number

```text
Number(value: Number) -> Number
```

Accept an integer or floating-point value without changing its concrete representation. Time O(1); space O(1).

## Optional

```text
Optional(value: T) -> Optional<T>
```

Construct an immutable typed wrapper. Optional.some can infer T; absent Optional and both Result alternatives require explicit type arguments. Copies retain wrapper identity; referenced payloads remain shared and traced. Time O(1) wrapper work; wrapper space O(1), plus O(g) generic descriptor construction/copy and receiver validation, owned payload copy costs and normal heap collection.

## Range

```text
Range(stop: Int64) -> Range
Range(start: Int64, stop: Int64) -> Range
Range(start: Int64, stop: Int64, step: Int64) -> Range
```

Construct a lazy half-open Int64 progression. Default start is zero and step is one; step must be nonzero. Wide ranges retain an exact unsigned count; len/find fail if the requested count/index does not fit Int64. Time O(1); additional space O(1).

## Set

```text
Set(...value: Any) -> Set
```

Create a mutable Set without an import; retain the first insertion of each distinct scalar value. Time expected O(k), worst O(k²) under hash collisions; allocated space O(k) for k inputs. Hash costs O(b) for a b-byte String or Bytes key; equal-key comparisons add their byte cost. Temporal and Range hash/compare are O(1). String storage also adds copied bytes.

## String

```text
String(value: Int64) -> String
```

Explicitly convert an Int64 to exact decimal text, without an import. Time O(1); bounded result space O(1).

```text
String(value: Float64) -> String
```

Convert a finite Float64 to locale-independent shortest round-trip text; whole values may omit a decimal point. Non-finite values raise R3201. Time O(1); bounded result space O(1).

```text
String(value: Number) -> String
```

Format the concrete integer or finite floating-point value. Non-finite floats raise R3201. Time O(1); bounded result space O(1).

```text
String(value: Bool) -> String
```

Explicitly convert Bool to true or false text. Time O(1); bounded result space O(1).

```text
String(value: String) -> String
```

Validate and copy immutable UTF-8 text, at most 16 MiB. Time O(n); owned result space O(n).

```text
String(value: Float32) -> String
```

Format a Float32 value using its shortest round-trip representation. Time O(1); space O(1).

```text
String(value: Int8) -> String
String(value: UInt8) -> String
String(value: Int16) -> String
String(value: UInt16) -> String
String(value: Int32) -> String
String(value: UInt32) -> String
String(value: UInt64) -> String
```

Format the exact integer as decimal text. Time O(1); space O(1).

```text
String(value: Quantity<unit>) -> String
String(value: Point<unit>) -> String
```

Format the finite scalar magnitude with its declared unit code. Requires import aner.units. Time O(1); bounded output space O(1).

```text
String(value: RandomGenerator) -> String
```

Requires import aner.random and an updated native runtime. Format a bounded generator summary containing engine, seed and position without advancing state. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

```text
String(value: Decimal) -> String
```

Format Decimal as locale-independent decimal text, preserving the represented value. No import is required.

## Time

```text
Time(hour: Int64, minute: Int64, second: Int64) -> Time
Time(hour: Int64, minute: Int64, second: Int64, nanosecond: Int64) -> Time
```

Construct an immutable wall-clock position, with optional nanoseconds defaulting to zero. Reject 24:00 and leap seconds. Time O(1); additional space O(1).

## UInt16

```text
UInt16(value: Number) -> UInt16
```

Explicit checked integer conversion. Integer values must fit; finite floats truncate toward zero and must fit. Negative values cannot convert to unsigned types. Time O(1); space O(1).

```text
UInt16(value: Decimal) -> UInt16
```

Explicitly convert Decimal to UInt16, truncating toward zero and checking the destination range. Out-of-range values fail with R1003. No import is required.

## UInt32

```text
UInt32(value: Number) -> UInt32
```

Explicit checked integer conversion. Integer values must fit; finite floats truncate toward zero and must fit. Negative values cannot convert to unsigned types. Time O(1); space O(1).

```text
UInt32(value: Decimal) -> UInt32
```

Explicitly convert Decimal to UInt32, truncating toward zero and checking the destination range. Out-of-range values fail with R1003. No import is required.

## UInt64

```text
UInt64(value: Number) -> UInt64
```

Explicit checked integer conversion. Integer values must fit; finite floats truncate toward zero and must fit. Negative values cannot convert to unsigned types. Time O(1); space O(1).

```text
UInt64(value: Decimal) -> UInt64
```

Explicitly convert Decimal to UInt64, truncating toward zero and checking the destination range. Out-of-range values fail with R1003. No import is required.

## UInt8

```text
UInt8(value: Number) -> UInt8
```

Explicit checked integer conversion. Integer values must fit; finite floats truncate toward zero and must fit. Negative values cannot convert to unsigned types. Time O(1); space O(1).

```text
UInt8(value: Decimal) -> UInt8
```

Explicitly convert Decimal to UInt8, truncating toward zero and checking the destination range. Out-of-range values fail with R1003. No import is required.

## dtype

```text
dtype(value: Any) -> String
```

Inspect scalar or homogeneous Array/DynamicArray/NDArray/FrozenArray/Tensor storage datatype; Bytes reports UInt8 and Range reports Int64. List/Dictionary/Set always return Any, independent of contents. Null, objects, temporal values, Optional/Result and opaque native handles raise R3202. No transfer or element scan. Time O(1); result space O(1), excluding argument evaluation copies.

## integer_div

```text
integer_div(left: Int64, right: Int64) -> Int64
```

Divide exact integers and truncate toward zero. Division by zero and Int64 overflow fail. The / operator returns Float64. Time O(1); space O(1).

```text
integer_div(left: Int8, right: Int8) -> Int8
integer_div(left: Int8, right: UInt8) -> Int16
integer_div(left: Int8, right: Int16) -> Int16
integer_div(left: Int8, right: UInt16) -> Int32
integer_div(left: Int8, right: Int32) -> Int32
integer_div(left: Int8, right: UInt32) -> Int64
integer_div(left: Int8, right: Int64) -> Int64
integer_div(left: Int8, right: Number) -> Number
integer_div(left: UInt8, right: Int8) -> Int16
integer_div(left: UInt8, right: UInt8) -> UInt8
integer_div(left: UInt8, right: Int16) -> Int16
integer_div(left: UInt8, right: UInt16) -> UInt16
integer_div(left: UInt8, right: Int32) -> Int32
integer_div(left: UInt8, right: UInt32) -> UInt32
integer_div(left: UInt8, right: Int64) -> Int64
integer_div(left: UInt8, right: UInt64) -> UInt64
integer_div(left: UInt8, right: Number) -> Number
integer_div(left: Int16, right: Int8) -> Int16
integer_div(left: Int16, right: UInt8) -> Int16
integer_div(left: Int16, right: Int16) -> Int16
integer_div(left: Int16, right: UInt16) -> Int32
integer_div(left: Int16, right: Int32) -> Int32
integer_div(left: Int16, right: UInt32) -> Int64
integer_div(left: Int16, right: Int64) -> Int64
integer_div(left: Int16, right: Number) -> Number
integer_div(left: UInt16, right: Int8) -> Int32
integer_div(left: UInt16, right: UInt8) -> UInt16
integer_div(left: UInt16, right: Int16) -> Int32
integer_div(left: UInt16, right: UInt16) -> UInt16
integer_div(left: UInt16, right: Int32) -> Int32
integer_div(left: UInt16, right: UInt32) -> UInt32
integer_div(left: UInt16, right: Int64) -> Int64
integer_div(left: UInt16, right: UInt64) -> UInt64
integer_div(left: UInt16, right: Number) -> Number
integer_div(left: Int32, right: Int8) -> Int32
integer_div(left: Int32, right: UInt8) -> Int32
integer_div(left: Int32, right: Int16) -> Int32
integer_div(left: Int32, right: UInt16) -> Int32
integer_div(left: Int32, right: Int32) -> Int32
integer_div(left: Int32, right: UInt32) -> Int64
integer_div(left: Int32, right: Int64) -> Int64
integer_div(left: Int32, right: Number) -> Number
integer_div(left: UInt32, right: Int8) -> Int64
integer_div(left: UInt32, right: UInt8) -> UInt32
integer_div(left: UInt32, right: Int16) -> Int64
integer_div(left: UInt32, right: UInt16) -> UInt32
integer_div(left: UInt32, right: Int32) -> Int64
integer_div(left: UInt32, right: UInt32) -> UInt32
integer_div(left: UInt32, right: Int64) -> Int64
integer_div(left: UInt32, right: UInt64) -> UInt64
integer_div(left: UInt32, right: Number) -> Number
integer_div(left: Int64, right: Int8) -> Int64
integer_div(left: Int64, right: UInt8) -> Int64
integer_div(left: Int64, right: Int16) -> Int64
integer_div(left: Int64, right: UInt16) -> Int64
integer_div(left: Int64, right: Int32) -> Int64
integer_div(left: Int64, right: UInt32) -> Int64
integer_div(left: Int64, right: Number) -> Number
integer_div(left: UInt64, right: UInt8) -> UInt64
integer_div(left: UInt64, right: UInt16) -> UInt64
integer_div(left: UInt64, right: UInt32) -> UInt64
integer_div(left: UInt64, right: UInt64) -> UInt64
integer_div(left: UInt64, right: Number) -> Number
integer_div(left: Number, right: Int8) -> Number
integer_div(left: Number, right: UInt8) -> Number
integer_div(left: Number, right: Int16) -> Number
integer_div(left: Number, right: UInt16) -> Number
integer_div(left: Number, right: Int32) -> Number
integer_div(left: Number, right: UInt32) -> Number
integer_div(left: Number, right: Int64) -> Number
integer_div(left: Number, right: UInt64) -> Number
integer_div(left: Number, right: Number) -> Number
```

Checked integer division truncating toward zero. Mixed widths use a lossless common integer type; zero divisors, overflow and incompatible Number representations fail. Time O(1); space O(1).

## print

```text
print(value: Int64) -> Unit
print(value: Float64) -> Unit
print(value: Bool) -> Unit
print(value: String) -> Unit
```

Print a scalar Int64, Float64, Bool, or String value.

```text
print(value: Number) -> Unit
```

Print a Number using its concrete integer, Float32, or Float64 representation.

```text
print(value: Date) -> Unit
```

Print a bounded native Date representation. Time and output space follow the bounded native display contract; no user getter executes.

```text
print(value: Time) -> Unit
```

Print a bounded native Time representation. Time and output space follow the bounded native display contract; no user getter executes.

```text
print(value: DateTime) -> Unit
```

Print a bounded native DateTime representation. Time and output space follow the bounded native display contract; no user getter executes.

```text
print(value: Duration) -> Unit
```

Print a bounded native Duration representation. Time and output space follow the bounded native display contract; no user getter executes.

```text
print(value: Bytes) -> Unit
```

Print a bounded native Bytes representation. Time and output space follow the bounded native display contract; no user getter executes.

```text
print(value: Range) -> Unit
```

Print a bounded native Range representation. Time and output space follow the bounded native display contract; no user getter executes.

```text
print(value: Float32) -> Unit
```

Print a Float32 value using its shortest round-trip representation. Time O(1); space O(1).

```text
print(value: Any) -> Unit
```

Print the stored scalar or null, or recursively format a collection; user objects and other native values display a type label.

```text
print(value: List) -> Unit
```

Print ordered List contents, recursively formatting nested collections with cycle and depth protection. Formatting costs O(visited values + emitted bytes).

```text
print(value: Dictionary) -> Unit
```

Print Dictionary entries in insertion order, recursively formatting nested collections with cycle and depth protection. Formatting costs O(visited values + emitted bytes).

```text
print(value: Set) -> Unit
```

Print Set elements in insertion order with their runtime types preserved. Formatting costs O(visited values + emitted bytes).

```text
print(value: Int8) -> Unit
print(value: UInt8) -> Unit
print(value: Int16) -> Unit
print(value: UInt16) -> Unit
print(value: Int32) -> Unit
print(value: UInt32) -> Unit
print(value: UInt64) -> Unit
```

Print the exact fixed-width integer value. Time O(1); space O(1).

```text
print(value: Quantity<unit>) -> Unit
print(value: Point<unit>) -> Unit
```

Print the scalar magnitude and declared unit without discarding scientific meaning. Requires import aner.units. Time O(1); bounded output space O(1).

```text
print(value: SecretRef) -> Unit
print(value: LLMClient) -> Unit
print(value: LLMMessage) -> Unit
print(value: LLMResponse) -> Unit
print(value: LLMModel) -> Unit
```

Print an opaque native handle with its type and no content or credential value. Time and auxiliary space O(1). Explicitly extracted Strings follow ordinary printing behavior.

```text
print(value: TrainingPlan) -> Unit
print(value: TrainingJob) -> Unit
print(value: TrainingResult) -> Unit
```

Print an opaque native training handle without dataset content or model parameters.

```text
print(value: PretrainedPlan) -> Unit
print(value: PretrainedJob) -> Unit
print(value: PretrainedResult) -> Unit
print(value: PretrainedModel) -> Unit
print(value: TrainingData) -> Unit
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

```text
print(value: DBConnection) -> Unit
print(value: DBResult) -> Unit
```

Print an opaque native database handle without connection settings, SQL, result data or credentials. Explicitly extracted Strings have normal print visibility.

```text
print(value: APIApp) -> Unit
```

Print an opaque APIApp handle without route configuration, model values, credential references or TLS paths. Time and auxiliary space O(1).

```text
print(value: GeoPosition) -> Unit
print(value: GeoExtent) -> Unit
```

Requires import aner.geo. Print the checked geographic value with named longitude/latitude coordinates or bounds.

```text
print(value: Decimal) -> Unit
```

Print Decimal directly as exact decimal text. No import is required.

## type

```text
type(value: Any) -> String
```

Return the exact runtime type name; an alias of type_of. Any retains its concrete type, null reports null, and Unit is unsupported. Time O(t) and result space O(t) for type-name bytes; no element traversal.

## type_of

```text
type_of(value: Any) -> String
```

Return the concrete runtime type name, including generic/typed array specializations or null. Identical to type; no automatic static narrowing. Time O(t) and result space O(t) for type-name bytes; no element traversal.
