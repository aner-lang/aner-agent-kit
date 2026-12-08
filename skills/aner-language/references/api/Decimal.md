# Decimal in Aner 0.1.3

See the requirements of the selected operation.

## Decimal.round

```text
Decimal.round(value: Decimal, places: Int64, mode: String = "half_even") -> Decimal
```

Round once to the requested decimal places with an explicit per-call rounding mode. The default resolves exact halfway cases toward the even retained digit. The result remains within the fixed 34-digit Decimal format. No ambient rounding state is read or changed. No import is required.
