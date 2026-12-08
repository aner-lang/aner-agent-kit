# Duration in Aner 0.1.3

See the requirements of the selected operation.

## Duration.add

```text
Duration.add(self: Duration, other: Duration) -> Duration
```

Return an exact checked nanosecond sum; overflow fails. Time O(1); output space O(1).

## Duration.from_milliseconds

```text
Duration.from_milliseconds(milliseconds: Int64) -> Duration
```

Convert integral milliseconds by checked exact scaling. Time O(1); output space O(1).

## Duration.from_seconds

```text
Duration.from_seconds(seconds: Int64) -> Duration
```

Convert integral seconds by checked exact scaling; no Float64 conversion. Time O(1); output space O(1).

## Duration.monotonic

```text
Duration.monotonic() -> Duration
```

Read a process-local steady clock; only same-process differences have meaning. Do not serialize as a civil timestamp or compare across hosts. Time O(1) clock read; output space O(1).

## Duration.multiply

```text
Duration.multiply(self: Duration, factor: Int64) -> Duration
```

Return an exact checked integral multiple; overflow fails. Time O(1); output space O(1).

## Duration.nanoseconds

```text
Duration.nanoseconds(self: Duration) -> Int64
```

Return the immutable native value component. Time O(1); output and auxiliary space O(1).

## Duration.negate

```text
Duration.negate(self: Duration) -> Duration
```

Return the checked opposite duration; minimum Int64 cannot be negated. Time O(1); output space O(1).

## Duration.parse

```text
Duration.parse(text: String) -> Duration
```

Parse [-]PTseconds[.fraction]S with at most nine fractional digits into exact Int64 nanoseconds; reject overflow and other units. Time O(1) for bounded text; output space O(1).

## Duration.str

```text
Duration.str(self: Duration) -> String
```

Return a bounded canonical representation; UTC uses Z and fractions omit trailing zeros. Time O(1); output and auxiliary space O(1).

## Duration.subtract

```text
Duration.subtract(self: Duration, other: Duration) -> Duration
```

Return an exact checked nanosecond difference; overflow fails. Time O(1); output space O(1).

## Duration.total_seconds

```text
Duration.total_seconds(self: Duration) -> Float64
```

Return Float64 seconds for presentation; rounding can occur while exact stored nanoseconds remain unchanged. Time O(1); additional space O(1).

## Duration.try_parse

```text
Duration.try_parse(text: String) -> Result<Duration,String>
```

Return Result<Duration,String> for [-]PTseconds[.fraction]S with at most nine fractional digits and checked exact Int64 nanoseconds. Other duration units and overflow return a recoverable String error. Time O(1) for the bounded grammar; output space O(1), plus owned input String copy costs.
