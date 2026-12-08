# Date in Aner 0.1.3

See the requirements of the selected operation.

## Date.add_days

```text
Date.add_days(self: Date, count: Int64) -> Date
```

Return a new date with an exact signed day offset; overflow or years outside 1..9999 fail. Time O(1); output space O(1).

## Date.day

```text
Date.day(self: Date) -> Int64
```

Return the immutable native value component. Time O(1); output and auxiliary space O(1).

## Date.days_until

```text
Date.days_until(self: Date, other: Date) -> Int64
```

Return other minus this calendar date in exact days. Time O(1); additional space O(1).

## Date.epoch_days

```text
Date.epoch_days(self: Date) -> Int64
```

Return the immutable native value component. Time O(1); output and auxiliary space O(1).

## Date.from_epoch_days

```text
Date.from_epoch_days(days: Int64) -> Date
```

Construct a checked calendar date from signed days since 1970-01-01. Time O(1); output space O(1).

## Date.month

```text
Date.month(self: Date) -> Int64
```

Return the immutable native value component. Time O(1); output and auxiliary space O(1).

## Date.parse

```text
Date.parse(text: String) -> Date
```

Parse exactly YYYY-MM-DD, ASCII digits, Gregorian year 0001 through 9999. Invalid dates fail. Time O(1) for bounded text; output space O(1).

## Date.str

```text
Date.str(self: Date) -> String
```

Return a bounded canonical representation; UTC uses Z and fractions omit trailing zeros. Time O(1); output and auxiliary space O(1).

## Date.try_parse

```text
Date.try_parse(text: String) -> Result<Date,String>
```

Return Result<Date,String> for exact YYYY-MM-DD Gregorian parsing, including leap years and years 0001 through 9999. Invalid calendar text is a recoverable String error. Time O(1) for the bounded grammar; output space O(1), plus owned input String copy costs.

## Date.weekday

```text
Date.weekday(self: Date) -> Int64
```

Return Monday=1 through Sunday=7. Time O(1); additional space O(1).

## Date.year

```text
Date.year(self: Date) -> Int64
```

Return the immutable native value component. Time O(1); output and auxiliary space O(1).
