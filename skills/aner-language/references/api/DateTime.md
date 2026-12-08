# DateTime in Aner 0.1.3

See the requirements of the selected operation.

## DateTime.add

```text
DateTime.add(self: DateTime, duration: Duration) -> DateTime
```

Add an exact duration while retaining the fixed offset; overflow and civil bounds fail. Time O(1); output space O(1).

## DateTime.date

```text
DateTime.date(self: DateTime) -> Date
```

Return the immutable native value component. Time O(1); output and auxiliary space O(1).

## DateTime.from_unix

```text
DateTime.from_unix(seconds: Int64) -> DateTime
DateTime.from_unix(seconds: Int64, nanosecond: Int64) -> DateTime
```

Construct a UTC instant from signed epoch seconds and optional normalized fractional nanoseconds. Check civil bounds. Time O(1); output space O(1).

## DateTime.nanosecond

```text
DateTime.nanosecond(self: DateTime) -> Int64
```

Return the immutable native value component. Time O(1); output and auxiliary space O(1).

## DateTime.now

```text
DateTime.now() -> DateTime
```

Read the system wall clock in UTC; clock corrections make this unsuitable for elapsed timing. Time O(1) clock read; output space O(1).

## DateTime.offset_minutes

```text
DateTime.offset_minutes(self: DateTime) -> Int64
```

Return the immutable native value component. Time O(1); output and auxiliary space O(1).

## DateTime.parse

```text
DateTime.parse(text: String) -> DateTime
```

Parse an explicit Z or ±HH:MM timestamp with at most nine fractional digits; offsets are bounded to ±14:00. No named timezone/DST inference. Time O(1) for bounded text; output space O(1).

## DateTime.str

```text
DateTime.str(self: DateTime) -> String
```

Return a bounded canonical representation; UTC uses Z and fractions omit trailing zeros. Time O(1); output and auxiliary space O(1).

## DateTime.time

```text
DateTime.time(self: DateTime) -> Time
```

Return the immutable native value component. Time O(1); output and auxiliary space O(1).

## DateTime.try_parse

```text
DateTime.try_parse(text: String) -> Result<DateTime,String>
```

Return Result<DateTime,String> for strict timestamps with explicit Z or fixed ±HH:MM offset, bounded to ±14:00 and at most nine fractional digits. No timezone inference. Time O(1) for the bounded grammar; output space O(1), plus owned input String copy costs.

## DateTime.unix_seconds

```text
DateTime.unix_seconds(self: DateTime) -> Int64
```

Return the immutable native value component. Time O(1); output and auxiliary space O(1).

## DateTime.until

```text
DateTime.until(self: DateTime, other: DateTime) -> Duration
```

Return other minus this instant in exact nanoseconds; fail when the difference does not fit Duration. Time O(1); output space O(1).

## DateTime.with_offset

```text
DateTime.with_offset(self: DateTime, offset_minutes: Int64) -> DateTime
```

Preserve the instant and change its fixed-offset presentation; check ±14:00 and civil bounds. Time O(1); output space O(1).
