# String in Aner 0.1.3

See the requirements of the selected operation.

## String.byte_len

```text
String.byte_len(self: String) -> Int64
```

Count UTF-8 bytes after strict validation. Time O(n); auxiliary space O(1).

## String.casefold

```text
String.casefold(self: String) -> String
```

Apply full default Unicode case folding for caseless comparison. Uses bundled Unicode 17.0.0 full default mappings; no locale tailoring or normalization. Mappings can change scalar count. Time O(n + r); result space O(r), auxiliary space O(1).

## String.compare

```text
String.compare(self: String, other: String) -> Int64
```

Return -1, 0, or 1 using case-sensitive ordinal scalar order, also valid UTF-8 byte order. No locale collation. Time O(n + m), including validation; auxiliary space O(1).

## String.concat

```text
String.concat(self: String, other: String) -> String
```

Return concatenated text; + accepts the same two String types. Inputs are unchanged. Time O(n + m); result space O(n + m).

## String.contains

```text
String.contains(self: String, needle: String) -> Bool
```

Find literal text with a prefix-table scan; an empty needle is present. Time O(n + m); auxiliary space O(m).

## String.count

```text
String.count(self: String, needle: String) -> Int64
```

Count nonoverlapping literal matches; an empty needle raises R3201. Time O(n + m); auxiliary space O(m).

## String.ends_with

```text
String.ends_with(self: String, suffix: String) -> Bool
```

Test a literal suffix; an empty needle returns true. Time O(n + m), including UTF-8 validation; auxiliary space O(1).

## String.find

```text
String.find(self: String, needle: String) -> Int64
```

Return the first Unicode scalar index, or -1 when absent; an empty needle returns 0. Time O(n + m); auxiliary space O(m).

## String.get

```text
String.get(self: String, index: Int64) -> String
```

Return one Unicode scalar as a String. Invalid or negative indices raise R3201. Time O(n), including validation; result and auxiliary space O(1).

## String.is_empty

```text
String.is_empty(self: String) -> Bool
```

Return whether validated text is empty. Time O(n) for UTF-8 validation; auxiliary space O(1).

## String.join

```text
String.join(self: String, parts: List) -> String
```

Join only String List elements using this receiver as separator. An empty List produces empty text; every element is checked before output. Time O(n + p + k + r); result space O(r), plus interpreter borrowed-view metadata space O(k); part text is not copied.

## String.len

```text
String.len(self: String) -> Int64
```

Count Unicode scalar values. Combining marks and multi-scalar emoji remain separate; no grapheme segmentation. Time O(n); auxiliary space O(1).

## String.lower

```text
String.lower(self: String) -> String
```

Apply full default lowercase mapping, including contextual final sigma. Uses bundled Unicode 17.0.0 full default mappings; no locale tailoring or normalization. Mappings can change scalar count. Time O(n + r); result space O(r), auxiliary space O(1).

## String.normalize

```text
String.normalize(self: String, form: String) -> String
```

Normalize explicitly using bundled Unicode 17.0.0 canonical decomposition/reordering/composition, with compatibility decomposition only for NFKC/NFKD. Original String is unchanged. Subject to native text and normalization-work budgets. Time O(n + r log r) worst case for r decomposed scalars; space O(n + r).

## String.repeat

```text
String.repeat(self: String, count: Int64) -> String
```

Repeat text count times; zero yields empty text. Negative counts or results above 16 MiB raise R3201. Time O(n + r); result space O(r), auxiliary space O(1).

## String.replace

```text
String.replace(self: String, old: String, new: String) -> String
```

Replace every nonoverlapping literal old match. Empty old is rejected; replacement text is not searched again. Time O(n + m + r), with m counting pattern and replacement input bytes; result space O(r), search auxiliary space O(pattern bytes).

## String.slice

```text
String.slice(self: String, start: Int64, end: Int64) -> String
```

Copy the half-open Unicode scalar interval [start, end); requires 0 <= start <= end <= len(). Time O(n + r); result space O(r), auxiliary space O(1).

## String.split

```text
String.split(self: String, separator: String) -> List
```

Split on nonempty literal text, preserving leading/trailing empty fields. Empty receiver yields List(""). At most 262144 fields and existing heap limits. Time O(n + m + k); owned result space O(n + k), auxiliary search space O(m).

## String.starts_with

```text
String.starts_with(self: String, prefix: String) -> Bool
```

Test a literal prefix; an empty needle returns true. Time O(n + m), including UTF-8 validation; auxiliary space O(1).

## String.trim

```text
String.trim(self: String) -> String
```

Remove Unicode 17.0.0 White_Space from both ends; retain internal whitespace. Time O(n + r); result space O(r), auxiliary space O(1).

## String.trim_end

```text
String.trim_end(self: String) -> String
```

Remove Unicode 17.0.0 White_Space only from the end. Time O(n + r); result space O(r), auxiliary space O(1).

## String.trim_start

```text
String.trim_start(self: String) -> String
```

Remove Unicode 17.0.0 White_Space only from the start. Time O(n + r); result space O(r), auxiliary space O(1).

## String.upper

```text
String.upper(self: String) -> String
```

Apply full default uppercase mapping, including expansions such as sharp s to SS. Uses bundled Unicode 17.0.0 full default mappings; no locale tailoring or normalization. Mappings can change scalar count. Time O(n + r); result space O(r), auxiliary space O(1).
