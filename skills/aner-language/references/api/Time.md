# Time in Aner 0.1.3

See the requirements of the selected operation.

## Time.day_nanoseconds

```text
Time.day_nanoseconds(self: Time) -> Int64
```

Return the immutable native value component. Time O(1); output and auxiliary space O(1).

## Time.hour

```text
Time.hour(self: Time) -> Int64
```

Return the immutable native value component. Time O(1); output and auxiliary space O(1).

## Time.minute

```text
Time.minute(self: Time) -> Int64
```

Return the immutable native value component. Time O(1); output and auxiliary space O(1).

## Time.nanosecond

```text
Time.nanosecond(self: Time) -> Int64
```

Return the immutable native value component. Time O(1); output and auxiliary space O(1).

## Time.parse

```text
Time.parse(text: String) -> Time
```

Parse HH:MM:SS with optional 1 through 9 decimal fractional digits, no zone or leap second. Time O(1) for bounded text; output space O(1).

## Time.second

```text
Time.second(self: Time) -> Int64
```

Return the immutable native value component. Time O(1); output and auxiliary space O(1).

## Time.str

```text
Time.str(self: Time) -> String
```

Return a bounded canonical representation; UTC uses Z and fractions omit trailing zeros. Time O(1); output and auxiliary space O(1).

## Time.try_parse

```text
Time.try_parse(text: String) -> Result<Time,String>
```

Return Result<Time,String> for strict HH:MM:SS with at most nine fractional digits. Reject 24:00 and leap seconds as recoverable String errors. Time O(1) for the bounded grammar; output space O(1), plus owned input String copy costs.
