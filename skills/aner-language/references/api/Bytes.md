# Bytes in Aner 0.1.3

See the requirements of the selected operation.

## Bytes.compare

```text
Bytes.compare(self: Bytes, other: Bytes) -> Int64
```

Return -1, 0 or 1 in unsigned-byte lexicographic order. Time O(min(n, m)) worst case; auxiliary space O(1).

## Bytes.concat

```text
Bytes.concat(self: Bytes, other: Bytes) -> Bytes
```

Concatenate immutable buffers into independent storage, checking the 16 MiB output bound. Time O(n + m); output space O(n + m).

## Bytes.contains

```text
Bytes.contains(self: Bytes, needle: Bytes) -> Bool
```

Test literal byte-pattern membership; empty needle is present. Time O(n + m); auxiliary space O(m).

## Bytes.decode_utf8

```text
Bytes.decode_utf8(self: Bytes) -> String
```

Validate every byte as strict UTF-8 and return a String without replacing invalid sequences. Time O(n); output space O(n), where n is encoded bytes.

## Bytes.encode_utf8

```text
Bytes.encode_utf8(text: String) -> Bytes
```

Validate Unicode text and copy its existing UTF-8 encoding into immutable Bytes; no normalization or implicit encoding choice. Reject invalid UTF-8 or the 16 MiB byte limit. Time O(n); output space O(n), where n is encoded bytes.

## Bytes.find

```text
Bytes.find(self: Bytes, needle: Bytes) -> Int64
```

Return first byte index or -1 using a prefix-table search; empty needle returns zero. Time O(n + m); auxiliary space O(m).

## Bytes.from_hex

```text
Bytes.from_hex(text: String) -> Bytes
```

Parse even-length ASCII hex, either letter case, no whitespace, separators or 0x prefix; at most 16 MiB output. Time O(n); output space O(n).

## Bytes.from_i64

```text
Bytes.from_i64(value: Int64, byte_order: String) -> Bytes
```

Convert exactly eight two's-complement bytes using an explicit little or big byte order. Wrong size/order fails. Time O(1); additional space O(1).

## Bytes.from_values

```text
Bytes.from_values(values: List) -> Bytes
```

Validate all List elements as Int64 0..255 and copy into contiguous immutable storage, at most 16 MiB. Time O(n); output space O(n), with O(1) validation state and no intermediate Int64 buffer.

## Bytes.get

```text
Bytes.get(self: Bytes, index: Int64) -> Int64
```

Return the indexed unsigned byte as Int64 0..255; index must satisfy 0 <= index < len. Time O(1); additional space O(1).

## Bytes.hex

```text
Bytes.hex(self: Bytes) -> String
```

Return lowercase two-digit hex per byte; fail above 8 MiB input because String output is limited to 16 MiB. Time O(n); output space O(n).

## Bytes.is_empty

```text
Bytes.is_empty(self: Bytes) -> Bool
```

Test buffer length. Time O(1); additional space O(1).

## Bytes.len

```text
Bytes.len(self: Bytes) -> Int64
```

Return encoded byte count without text validation or scalar traversal. Time O(1); additional space O(1).

## Bytes.slice

```text
Bytes.slice(self: Bytes, start: Int64, end: Int64) -> Bytes
```

Copy a checked nonnegative half-open byte interval into independent immutable storage. Time O(k); output space O(k), where k is copied bytes.

## Bytes.to_i64

```text
Bytes.to_i64(self: Bytes, byte_order: String) -> Int64
```

Convert exactly eight two's-complement bytes using an explicit little or big byte order. Wrong size/order fails. Time O(1); additional space O(1).

## Bytes.try_decode_utf8

```text
Bytes.try_decode_utf8(self: Bytes) -> Result<String,String>
```

Validate strict UTF-8 and return Result<String,String>: a decoded String or a recoverable validation message. Invalid bytes are never replaced. Time O(n); output space O(n), plus O(1) managed wrapper space.

## Bytes.try_from_hex

```text
Bytes.try_from_hex(text: String) -> Result<Bytes,String>
```

Return Result<Bytes,String> for strict even-length ASCII hexadecimal, without whitespace, separators or a 0x prefix. Invalid text and the 16 MiB output limit return a recoverable String error. Time O(n); output space O(n), plus O(1) managed wrapper space.
