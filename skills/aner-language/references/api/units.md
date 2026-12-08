# units in Aner 0.1.3

See the requirements of the selected operation.

`import aner.units`

## units.convert

```text
units.convert(value: Quantity<unit>, target_unit: String) -> Quantity<target_unit>
units.convert(value: Point<unit>, target_unit: String) -> Point<target_unit>
```

Convert a scalar to a compatible declared unit; temperature point offsets apply only to Point. Requires import aner.units. Time O(1); auxiliary space O(1).

## units.point

```text
units.point(value: Float64, unit: String) -> Point<unit>
```

Construct an immutable Point with Float64 storage. Requires import aner.units; the unit must be a literal String and fixes the result type. Time O(1); auxiliary space O(1).

## units.quantity

```text
units.quantity(value: Float64, unit: String) -> Quantity<unit>
```

Construct an immutable Quantity with Float64 storage. Requires import aner.units; the unit must be a literal String and fixes the result type. Time O(1); auxiliary space O(1).

## units.unit

```text
units.unit(value: Quantity<unit>) -> String
units.unit(value: Point<unit>) -> String
```

Return the current declared registry unit code. Requires import aner.units. Time O(1); auxiliary space O(1).

## units.value

```text
units.value(value: Quantity<unit>) -> Float64
units.value(value: Point<unit>) -> Float64
```

Explicitly extract the raw Float64 magnitude in its current unit; no unit conversion occurs. Requires import aner.units. Time O(1); auxiliary space O(1).
