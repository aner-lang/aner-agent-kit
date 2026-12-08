# data in Aner 0.1.3

CSV operations run locally. SQLite enables group_by and join. Parquet needs Arrow/Parquet support; check data.parquet_available().

`import aner.data`

[Research workflow contracts and current limits](../research-methods.md)

## data.batch

```text
data.batch(self: AdaptiveFrame, max_output_bytes: Int64) -> ContextBatch
data.batch(self: AdaptiveFrame, max_output_bytes: Int64, copy: String) -> ContextBatch
```

Pack explicit numeric features, optional observed target and row identity into a contextual CPU Float64 batch. Missing required values fail; copy=forbid rejects separate-column packing before allocation. Time expected O(n p) with indexed columns and field lookup, plus metadata validation; output payload space O(n p + n).

```text
data.batch(self: DataTable, start: Int64, count: Int64, memory_bytes: Int64) -> DataTable
```

See the research methods reference for input, output and backend requirements.

## data.between

```text
data.between(self: DataColumn, low: Any, high: Any) -> DataCondition
```

Build an inclusive low <= column <= high condition. Endpoints must have compatible types and units; Bool ordering is rejected. Missing cells yield unknown. Time O(1); condition space O(1), plus owned literal bytes. Requires import aner.data.

## data.boolean

```text
data.boolean(table: DataTable, row: Int64, column: String) -> Bool
```

Read a Bool table cell.

## data.bounded

```text
data.bounded(scan: DataScan, max_scanned_rows: Int64, max_read_bytes: Int64, timeout_ms: Int64) -> DataScan
```

Return a lazy scan plan with replaced source-work, read-byte and time limits. These limits are separate from output rows and managed max_bytes; each zero means unlimited and bounded(0,0,0) explicitly removes scan bounds. No source is read while constructing the plan. Requires import aner.data. Time O(c + p); plan space O(c + p).

## data.cancel

```text
data.cancel(execution: DataExecution) -> Unit
```

Request sticky cancellation of this shared controller. Aliases observe the same request; supported CSV loops poll cooperatively. A cancelled controller cannot be reset by sequential reuse. Requires import aner.data. Time O(1); auxiliary space O(1).

## data.category_count

```text
data.category_count(report: DataReport, column: String) -> Int64
```

Return retained distinct/category entries. Inspect distinct_complete() before claiming a complete category population. Requires import aner.data. Time O(c); auxiliary space O(1) apart from returned text.

## data.category_frequency

```text
data.category_frequency(report: DataReport, column: String, index: Int64) -> Int64
```

Read the observed frequency of a retained category. Category saturation and full-source completeness remain separate facts; inspect distinct_complete, complete and origin_complete before interpreting totals. Requires import aner.data. Time O(c); auxiliary space O(1) apart from returned text.

## data.category_value

```text
data.category_value(report: DataReport, column: String, index: Int64) -> String
```

Read a retained category as exact text. Category saturation and full-source completeness remain separate facts; inspect distinct_complete, complete and origin_complete before interpreting totals. Requires import aner.data. Time O(c); auxiliary space O(1) apart from returned text.

## data.col

```text
data.col(name: String) -> DataColumn
```

Create an immutable reusable column reference. Compare it to a scalar or another column with ==, !=, <, <=, > or >= to build a DataCondition. Combine conditions with &&, || and !; condition composition is eager and executes natively in bounded batches, without a per-row interpreter callback. Time O(name bytes); reference space O(name bytes). Requires import aner.data.

## data.collect

```text
data.collect(scan: DataScan, max_rows: Int64 = 0, max_bytes: Int64 = 8388608, batch_rows: Int64 = 256) -> DataTable
```

Aner 0.0.6 accepts data.collect(scan) or scan.collect(), with max_rows=0, max_bytes=8388608 (8 MiB) and batch_rows=256. Older runtimes require all budget arguments. Named overrides may skip other defaulted parameters. Execute a lazy scan within the managed working byte budget, automatically spilling retained table output to temporary disk when it outgrows RAM. max_rows=0 removes the selected-row cap; a positive value rejects excess rows instead of truncating. Positive batch_rows controls streaming batch size. Parser and batch workspace must still fit the byte budget. with_spill configures the directory and disk quota; without_spill requires retained output to fit RAM. Inspect storage(), spilled() and spill_bytes(); write_csv creates a durable export.

## data.cols

```text
data.cols(table: DataTable) -> Int64
```

Return the materialized table column count.

```text
data.cols(self: AdaptiveFrame) -> Int64
```

Inspect the stated native value without granting a new scientific or fitting contract. Bounds and stored type are checked. Time O(1), plus scalar device synchronization when applicable; output and auxiliary space O(1).

```text
data.cols(table: DataSchema) -> Int64
```

Return the schema column count. This inspects the recommendation without loading a table. Requires import aner.data and a native runtime with modern data support. Time O(1); output space O(1) apart from returned text.

```text
data.cols(table: DataReport) -> Int64
```

Return the report projection width. Requires import aner.data. Time O(1); auxiliary space O(1) apart from returned text.

## data.column

```text
data.column(schema: DataSchema, name: String, type: String, nullable: Bool) -> DataSchema
```

Return a schema with an added named column. type must be "String", "Int64", "Float64", "Decimal", "Bool", or "DateTime". DateTime requires an explicit ISO8601 offset and stores UTC nanoseconds.

## data.column_name

```text
data.column_name(table: DataTable, index: Int64) -> String
```

Return a materialized column name by zero-based index.

```text
data.column_name(self: AdaptiveFrame, column: Int64) -> String
```

Inspect the stated native value without granting a new scientific or fitting contract. Bounds and stored type are checked. Time O(1), plus scalar device synchronization when applicable; output and auxiliary space O(1).

```text
data.column_name(table: DataSchema, index: Int64) -> String
```

Return a schema column name. This inspects the recommendation without loading a table. Requires import aner.data and a native runtime with modern data support. Time O(1); output space O(1) apart from returned text.

```text
data.column_name(table: DataReport, index: Int64) -> String
```

Return a projected column name. Requires import aner.data. Time O(1); auxiliary space O(1) apart from returned text.

## data.column_nullable

```text
data.column_nullable(self: DataTable, column: Int64) -> Bool
```

Inspect the stated native value without granting a new scientific or fitting contract. Bounds and stored type are checked. Time O(1), plus scalar device synchronization when applicable; output and auxiliary space O(1).

```text
data.column_nullable(table: DataSchema, index: Int64) -> Bool
```

Return whether the schema permits missing observations. This inspects the recommendation without loading a table. Requires import aner.data and a native runtime with modern data support. Time O(1); output space O(1) apart from returned text.

```text
data.column_nullable(table: DataReport, index: Int64) -> Bool
```

Return the declared missing-value policy. Requires import aner.data. Time O(1); auxiliary space O(1) apart from returned text.

## data.column_type

```text
data.column_type(self: DataTable, column: Int64) -> String
```

Inspect the stated native value without granting a new scientific or fitting contract. Bounds and stored type are checked. Time O(1), plus scalar device synchronization when applicable; output and auxiliary space O(1).

```text
data.column_type(table: DataSchema, index: Int64) -> String
```

Return the declared or inferred Aner column type. This inspects the recommendation without loading a table. Requires import aner.data and a native runtime with modern data support. Time O(1); output space O(1) apart from returned text.

```text
data.column_type(table: DataReport, index: Int64) -> String
```

Return a projected column type. Requires import aner.data. Time O(1); auxiliary space O(1) apart from returned text.

## data.column_unit

```text
data.column_unit(self: AdaptiveFrame, column: Int64) -> String
```

Inspect the stated native value without granting a new scientific or fitting contract. Bounds and stored type are checked. Time O(1), plus scalar device synchronization when applicable; output and auxiliary space O(1).

```text
data.column_unit(table: DataTable, index: Int64) -> String
```

Return the declared unit code of a materialized table column, or an empty String for a primitive column. Requires import aner.data. Time O(1); bounded output space O(1).

```text
data.column_unit(table: DataSchema, index: Int64) -> String
```

Return the registered column unit code, or an empty String for a primitive column. This inspects the recommendation without loading a table. Requires import aner.data and a native runtime with modern data support. Time O(1); output space O(1) apart from returned text.

```text
data.column_unit(table: DataReport, index: Int64) -> String
```

Return the physical unit code, or an empty String for a primitive column. Requires import aner.data. Time O(1); auxiliary space O(1) apart from returned text.

## data.complete

```text
data.complete(value: DataExecution) -> Bool
```

Inspect completeness of the current operation. CSV scans are complete only at validated source EOF; a preview stopped at a prefix is incomplete. Fully traversing a table snapshot completes that traversal, including when the snapshot is a preview; inspect origin_complete() for ancestor/source coverage. Native table adapters record their own complete native-cell validation. Only an admitted run replaces this receipt; pre-admission errors retain the idle or previous receipt. Requires import aner.data. Time O(1); auxiliary space O(1).

```text
data.complete(value: DataTable) -> Bool
data.complete(value: DataReport) -> Bool
```

Inspect completeness of the current operation. CSV scans are complete only at validated source EOF; a preview stopped at a prefix is incomplete. Fully traversing a table snapshot completes that traversal, including when the snapshot is a preview; inspect origin_complete() for ancestor/source coverage. Native table adapters record their own complete native-cell validation. Requires import aner.data. Time O(1); auxiliary space O(1).

## data.convert_unit

```text
data.convert_unit(scan: DataScan, column: String, target_unit: String) -> DataScan
```

Return a lazy scan plan that normalizes the named unit column before every predicate, preserving quantity/point kind; affine temperature offsets apply to Point. Repeated calls retain source units and replace the final target. Primitive columns cannot be relabeled as physical data. Requires import aner.data and import aner.units. Planning time O(c + p); plan output space O(c + p), where c is schema columns and p is retained plan metadata.

## data.datetime_ns

```text
data.datetime_ns(table: DataTable, row: Int64, column: String) -> Int64
```

Read the exact UTC Unix timestamp in signed Int64 nanoseconds. Equivalent timezone offsets identify the same instant; parsing rejects invalid or ambiguous datetime text rather than silently using the host timezone. Requires import aner.data and a native runtime with modern data support. Time O(c); auxiliary space O(1).

## data.decimal

```text
data.decimal(table: DataTable, row: Int64, column: String) -> Decimal
```

Read an exact Decimal table cell; wrong types and missing cells fail. Time O(c); auxiliary space O(1).

## data.decimal_values

```text
data.decimal_values(table: DataTable, column: String) -> Array<Decimal>
```

Copy a Decimal column into an independent Array<Decimal> without binary conversion. Missing values fail; filter or fill them explicitly first. Output uses the array-heap budget. Time O(n + c); result space O(n).

## data.distinct_complete

```text
data.distinct_complete(report: DataReport, column: String) -> Bool
```

Return whether distinct/category tracking remained exact for the observed population. This does not assert current or ancestral source EOF; inspect complete() and origin_complete() separately. Requires import aner.data. Time O(c); auxiliary space O(1) apart from returned text.

## data.distinct_count

```text
data.distinct_count(report: DataReport, column: String) -> Int64
```

Return exact distinct cardinality while tracking fits. On saturation return max_categories + 1 as a proven lower bound, not an estimate of full cardinality. Requires import aner.data. Time O(c); auxiliary space O(1) apart from returned text.

## data.drop_missing

```text
data.drop_missing(scan: DataScan) -> DataScan
```

Return an immutable lazy cleaning plan that removes rows containing missing observations in the current projection. Source records still undergo full validation, including unprojected columns. Requires import aner.data and a native runtime with modern data support. Planning time O(c + p); plan output space O(c + p).

## data.elapsed_ms

```text
data.elapsed_ms(value: DataExecution) -> Int64
```

Return measured operation wall-clock milliseconds; this is an observation, not a completion estimate. Only an admitted run replaces this receipt; pre-admission errors retain the idle or previous receipt. Requires import aner.data. Time O(1); auxiliary space O(1).

```text
data.elapsed_ms(value: DataTable) -> Int64
data.elapsed_ms(value: DataReport) -> Int64
```

Return measured operation wall-clock milliseconds; this is an observation, not a completion estimate. Requires import aner.data. Time O(1); auxiliary space O(1).

## data.empty_count

```text
data.empty_count(report: DataReport, column: String) -> Int64
```

Return the exact count of present empty strings, separate from missing observations. Only String columns are accepted; lengths count UTF-8 bytes, not Unicode characters. Requires import aner.data. Time O(c); auxiliary space O(1) apart from returned text.

## data.execution

```text
data.execution(timeout_ms: Int64) -> DataExecution
```

Create a native execution controller without opening a source. Cancellation is sticky, only one terminal may use it at a time, and uncancelled controllers can be reused sequentially. Requires import aner.data. Time O(1); descriptor space O(1).

## data.explain

```text
data.explain(scan: DataScan) -> String
```

Describe the scan plan without collecting its rows.

```text
data.explain(self: AdaptiveFrame) -> String
data.explain(self: FramePartition) -> String
data.explain(self: ContextBatch) -> String
```

Describe retained native contracts, actual supported storage/backend, roles or source accounting without running a model or reconstructing lost context. Time O(n + p + h) worst case for descriptor traversal; output space O(n + p + h) bounded by native limits.

## data.false_count

```text
data.false_count(report: DataReport, column: String) -> Int64
```

Return the exact count of false values in a Bool column. Missing observations remain excluded. Requires import aner.data. Time O(c); auxiliary space O(1) apart from returned text.

## data.features

```text
data.features(self: AdaptiveFrame) -> AdaptiveFrame
```

Select numerical input fields while excluding identity, group and target roles. Time O(c + h); output descriptor space O(c + h), sharing immutable row selection.

## data.fill_missing

```text
data.fill_missing(scan: DataScan, column: String, value: String) -> DataScan
```

Return an immutable lazy cleaning plan that replaces missing observations in the named column. Retain the returned plan for reproducible cleaning and inspect provenance to record the recipe. Requires import aner.data and a native runtime with modern data support. Planning time O(c + p); plan output space O(c + p).

## data.filter

```text
data.filter(self: AdaptiveFrame, condition: DataCondition) -> AdaptiveFrame
```

Select observations by a reusable native condition, preserving order, exact row identity, fitted influences, role and scientific context. Source values remain unchanged; filtering transformed frames uses current visible values. Time O(n (c + p)); selection space O(n + c + p), sharing source storage. Requires import aner.data.

```text
data.filter(self: DataScan, condition: DataCondition) -> DataScan
data.filter(self: DataTable, condition: DataCondition) -> DataScan
```

Return a lazy filtered plan sharing its immutable source. Repeated filter calls combine with AND. Every consumed source field is validated before selection; output preserves source order. Ordinary comparisons with missing cells yield unknown; NOT preserves unknown and filter keeps only true. AND false dominates unknown and OR true dominates unknown. Use column.is_missing() or .is_present() for explicit presence policy. Integer/float comparisons remain exact; Decimal compares exactly with Decimal/Int64 and rejects binary-float mixing; physical scalars require compatible units and DateTime compares UTC instants. Time O(c + p); plan space O(c + p), where c is source columns and p condition metadata. Requires import aner.data.

## data.frame

```text
data.frame(table: DataTable, row_id: String, group: String, target: String, units: List) -> AdaptiveFrame
data.frame(table: DataTable, row_id: String, group: String, target: String) -> AdaptiveFrame
```

Adopt an immutable typed table, validate unique Int64 row identity and declared String groups, retain target/feature roles and ordered units; an empty target declares unlabeled observations. Time O(N c); additional descriptor space O(N + c), sharing source columns.

## data.gather_rows

```text
data.gather_rows(self: AdaptiveFrame, indices: List) -> AdaptiveFrame
```

Gather selected observation positions with aligned fields, original IDs and fitted influences. Time O(k + c + h); output descriptor space O(k + c + h).

## data.group_by

```text
data.group_by(self: DataTable, keys: List, value: String, row_id: String, memory_bytes: Int64) -> DataTable
```

See the research methods reference for input, output and backend requirements.

## data.has_profile

```text
data.has_profile(table: DataTable) -> Bool
```

Inspect whether this table retains a profile captured during loading; performs no scan. Requires import aner.data. Time O(1); auxiliary space O(1).

## data.infer_csv

```text
data.infer_csv(path: String, missing: String = "NA", memory_bytes: Int64 = 8388608, sample_rows: Int64 = 0) -> DataSchema
```

Discover a CSV schema before deciding how to load it. Aner 0.0.6 accepts just path, defaulting missing to NA, memory_bytes to 8388608 (8 MiB) and sample_rows to 0 (full-source inference); older runtimes require all four arguments. Named overrides may skip other defaulted parameters. Infer wide primitive storage (Int64/Float64), missingness, timezone-aware ISO datetime values and registered unit suffixes such as Temperature_DegC. Numeric text requiring more precision remains String; inferred Float64 columns retain precision validation for later source records. Inspect the returned schema and choose explicit declarations when the recommendation does not match research intent. Full-source inference marks observed missingness; a positive sample conservatively recommends nullable columns and cannot prove the types of unread rows. Requires import aner.data and a native runtime with modern data support. Time O(b + c); managed workspace space O(memory_bytes), where b is inspected CSV bytes and c is columns.

## data.inputs

```text
data.inputs(self: ContextBatch) -> SemanticTensor
```

Return a shared SemanticTensor input view with ordered feature schema and fit context. Time O(n + p + h) descriptor construction; descriptor space O(n + p + h), sharing numeric storage.

## data.integer

```text
data.integer(table: DataTable, row: Int64, column: String) -> Int64
```

Read an Int64 table cell.

## data.is_cancelled

```text
data.is_cancelled(execution: DataExecution) -> Bool
```

Inspect the shared controller cancellation flag; this does not open a source or run a scan. Requires import aner.data. Time O(1); auxiliary space O(1).

## data.is_in

```text
data.is_in(self: DataColumn, values: List) -> DataCondition
```

Build reusable membership against owned primitive, DateTime or physical scalar literals. Mixed integer/float membership is exact. Missing values yield unknown, including for empty membership; filter keeps only true. Time O(m log m) at binding; condition space O(m). Requires import aner.data.

## data.is_missing

```text
data.is_missing(table: DataTable, row: Int64, column: String) -> Bool
```

Test whether a table cell is missing.

```text
data.is_missing(self: DataColumn) -> DataCondition
```

Build a reusable presence test. These tests always produce true or false, allowing an explicit policy for missing values when composing conditions. Time O(1); condition space O(1). Requires import aner.data.

## data.is_present

```text
data.is_present(self: DataColumn) -> DataCondition
```

Build a reusable presence test. These tests always produce true or false, allowing an explicit policy for missing values when composing conditions. Time O(1); condition space O(1). Requires import aner.data.

## data.is_profile

```text
data.is_profile(report: DataReport) -> Bool
```

Distinguish a rich profiling report from a lightweight summarize or write_csv report. Requires import aner.data. Time O(1); auxiliary space O(1).

## data.join

```text
data.join(left: DataTable, right: DataTable, left_keys: List, right_keys: List, kind: String, cardinality: String, nulls_match: Bool, memory_bytes: Int64) -> DataTable
```

See the research methods reference for input, output and backend requirements.

## data.max

```text
data.max(report: DataReport, column: String) -> Float64
```

Return the maximum present primitive numeric value in the report column as Float64. Missing values are excluded. Statistics cover the validated selected rows actually consumed; inspect report.complete() and report.origin_complete() before making full-source population claims. Unit columns require the corresponding unit_min/unit_max/unit_std call with a literal output unit, rather than silently erasing units. Requires import aner.data. Time O(c); auxiliary space O(1).

## data.max_length

```text
data.max_length(report: DataReport, column: String) -> Int64
```

Return the maximum byte length among valid strings. Only String columns are accepted; lengths count UTF-8 bytes, not Unicode characters. Requires import aner.data. Time O(c); auxiliary space O(1) apart from returned text.

## data.maximum_text

```text
data.maximum_text(report: DataReport, column: String) -> String
```

Return the exact maximum value as text without widening Int64 values or DateTime nanoseconds through Float64. DateTime uses UTC; physical numeric values retain their report unit. Missing values are excluded; an all-missing column fails. Requires import aner.data. Time O(c); auxiliary space O(1) apart from returned text.

## data.mean

```text
data.mean(report: DataReport, column: String) -> Float64
```

Return the Float64 mean of valid Int64/Float64 values. Decimal columns require decimal_values(...).mean(); unit columns require unit_mean with an explicit literal target unit.

## data.min

```text
data.min(report: DataReport, column: String) -> Float64
```

Return the minimum present primitive numeric value in the report column as Float64. Missing values are excluded. Statistics cover the validated selected rows actually consumed; inspect report.complete() and report.origin_complete() before making full-source population claims. Unit columns require the corresponding unit_min/unit_max/unit_std call with a literal output unit, rather than silently erasing units. Requires import aner.data. Time O(c); auxiliary space O(1).

## data.min_length

```text
data.min_length(report: DataReport, column: String) -> Int64
```

Return the minimum byte length among valid strings. Only String columns are accepted; lengths count UTF-8 bytes, not Unicode characters. Requires import aner.data. Time O(c); auxiliary space O(1) apart from returned text.

## data.minimum_text

```text
data.minimum_text(report: DataReport, column: String) -> String
```

Return the exact minimum value as text without widening Int64 values or DateTime nanoseconds through Float64. DateTime uses UTC; physical numeric values retain their report unit. Missing values are excluded; an all-missing column fails. Requires import aner.data. Time O(c); auxiliary space O(1) apart from returned text.

## data.missing

```text
data.missing(report: DataReport, column: String) -> Int64
```

Return the missing-value count for a report column.

## data.missing_fraction

```text
data.missing_fraction(report: DataReport, column: String) -> Float64
```

Return missing / selected rows; an empty selected population returns 0. Requires import aner.data. Time O(c); auxiliary space O(1) apart from returned text.

## data.negative

```text
data.negative(report: DataReport, column: String) -> Int64
```

Return the count of valid values below numeric zero in the report unit. Only primitive numeric or physical numeric columns are accepted; counts apply to valid observations. Requires import aner.data. Time O(c); auxiliary space O(1) apart from returned text.

## data.number

```text
data.number(table: DataTable, row: Int64, column: String) -> Float64
```

Read a Float64 table cell without Decimal conversion. Unit columns require unit_value with an explicit literal target unit.

## data.origin_complete

```text
data.origin_complete(value: DataExecution) -> Bool
```

Return true only when this operation completed its source and every ancestor snapshot completed its original source. Fully traversing a preview snapshot can make complete() true while origin_complete() stays false; it never certifies unread acquisition rows. Only an admitted run replaces this receipt; pre-admission errors retain the idle or previous receipt. Requires import aner.data. Time O(1); auxiliary space O(1).

```text
data.origin_complete(value: DataTable) -> Bool
data.origin_complete(value: DataReport) -> Bool
```

Return true only when this operation completed its source and every ancestor snapshot completed its original source. Fully traversing a preview snapshot can make complete() true while origin_complete() stays false; it never certifies unread acquisition rows. Requires import aner.data. Time O(1); auxiliary space O(1).

## data.override_column

```text
data.override_column(schema: DataSchema, name: String, type: String, nullable: Bool) -> DataSchema
```

Accept an inferred schema selectively by replacing one existing column declaration and returning a new schema. This clears that column's inference precision guard, so review the type and precision policy before explicitly choosing a conversion. Other columns retain their inferred declarations and guards. Requires import aner.data and a native runtime with modern data support. Time O(c); schema output space O(c).

## data.overview

```text
data.overview(table: DataTable) -> DataReport
```

Return the lightweight native report captured automatically during materialization. Inspect structure, storage, coverage, counts, missingness, numeric means and population spread without another pass; format it with summary(). If with_profile was enabled, this is the same enriched report returned by profile(). Sampling and category dictionaries remain opt in. Requires import aner.data. Time O(1); auxiliary space O(1).

## data.parquet_available

```text
data.parquet_available() -> Bool
```

See the research methods reference for input, output and backend requirements.

## data.partition_groups

```text
data.partition_groups(self: AdaptiveFrame, train: List, validation: List, test: List) -> FramePartition
```

Create a trusted exact split from complete disjoint group lists; fit authorization cannot be granted by a matching display name. Time O(n log n + n log(g + 1) + g log(g + 1)); output metadata space O(n + g + h).

## data.peak_bytes

```text
data.peak_bytes(report: DataExecution) -> Int64
```

Return peak tracked execution workspace bytes. Native/OS/allocator overhead, other values and process RSS are excluded. Only an admitted run replaces this receipt; pre-admission errors retain the idle or previous receipt. Requires import aner.data. Time O(1); auxiliary space O(1).

```text
data.peak_bytes(report: DataTable) -> Int64
data.peak_bytes(report: DataReport) -> Int64
```

Return peak tracked execution workspace bytes. Native/OS/allocator overhead, other values and process RSS are excluded. Requires import aner.data. Time O(1); auxiliary space O(1).

## data.preview

```text
data.preview(scan: DataScan, max_rows: Int64, max_bytes: Int64, batch_rows: Int64) -> DataTable
```

Execute a bounded prefix preview and return the first matching rows as a typed table. Retained output automatically spills to temporary disk if it outgrows the managed byte budget; with_spill configures disk policy and without_spill requires RAM retention. Unread source records are not validated; source-work, read-byte or time bounds may return fewer than max_rows. Inspect the receipt to distinguish a prefix from validated EOF. Without explicit scan bounds, preview applies 100000 source rows, 16 MiB source-read bytes and 1000 ms; bounded overrides these defaults, with zero meaning unlimited. Existing collect still fails rather than truncating at max_rows. Reads include header/read-ahead and all source fields consumed before filters. Requires import aner.data. Time O(b + rc), where b is consumed source bytes and r returned rows; tracked workspace space O(max_bytes), plus retained disk space O(rc) when spilled.

## data.profile

```text
data.profile(scan: DataScan, max_bytes: Int64, batch_rows: Int64) -> DataReport
data.profile(scan: DataScan, max_bytes: Int64, batch_rows: Int64, sample_rows: Int64, max_categories: Int64) -> DataReport
```

Execute a native bounded stream and compute an inspectable data profile without retaining a full table. Compute exact counts, missingness, extrema and moments alongside bounded quantiles and category tracking. Approximation and incomplete source coverage are explicit. Defaults use 1024 sampled rows and 64 categories per column; inspect profile_json for the retained policy, schema, recipe, digests and receipt. Requires import aner.data. Time O(b + rc log(s + k)); managed workspace space O(max_bytes), where s and k are configured profile bounds.

```text
data.profile(table: DataTable) -> DataReport
```

Return the profile captured during this table's load, without reading source CSV or table cells again. Fails if collection did not enable with_profile. The cached report is tied to the same immutable selected population, including preview ancestry, current traversal coverage and automatic spill. Requires import aner.data. Time O(1); auxiliary space O(1).

## data.profile_json

```text
data.profile_json(report: DataReport) -> String
```

Serialize rich per-column statistics together with profiling policy, exactness flags, current and ancestral source coverage, schema, recipe, runtime/build identity, implementation fingerprint, digests and receipt. Preserve this alongside research outputs; an incomplete prefix does not certify unread source records. Requires import aner.data. Time and returned space O(profile metadata bytes).

## data.profile_workers

```text
data.profile_workers(report: DataReport) -> Int64
```

Return the actual CPU workers used for this report. Basic and fused reports use one; an explicit standalone profile may admit more within its request and projected column count. This does not report GPU use or CPU affinity. Requires import aner.data. Time O(1); auxiliary space O(1).

## data.provenance

```text
data.provenance(scan: DataScan) -> String
```

Describe the deterministic source path, accepted schema and transformation recipe without reading the source. This recipe does not pin source bytes; use the provenance of the executed table or report to retain the consumed source SHA-256 digest. Requires import aner.data and a native runtime with modern data support. Time O(c + p); output space O(c + p).

```text
data.provenance(scan: DataTable) -> String
data.provenance(scan: DataReport) -> String
```

Describe the deterministic recipe and actual consumed source SHA-256 digest retained at execution. Full-source identity is established only by a complete receipt at validated EOF; prefix provenance covers the consumed source bytes. Requires import aner.data and a native runtime with modern data support. Time O(c + p); output space O(c + p).

## data.quantile_text

```text
data.quantile_text(report: DataReport, column: String, q: Float64) -> String
```

Return a typed textual order statistic from the deterministic bounded profile sample. Uses rank max(0,ceil(q*n)-1) after sorting a deterministic bottom-k sample, without interpolation. Endpoints use exact full-population extrema. Inspect sample_count and quantiles_exact; sampled quantiles do not claim full-population accuracy. Missing values are excluded and an empty valid sample fails. Requires import aner.data. Sample ordering is finalized once during execution; repeated quantile access does not copy or sort samples. Time O(c); bounded returned text space O(1).

## data.quantiles_exact

```text
data.quantiles_exact(report: DataReport, column: String) -> Bool
```

Return whether retained samples cover every valid observation for this column. False means quantiles describe a bounded sample. Requires import aner.data. Time O(c); auxiliary space O(1) apart from returned text.

## data.read_bytes

```text
data.read_bytes(value: DataExecution) -> Int64
```

Return consumed source bytes, including the header and native read-ahead; this differs from bytes in validated selected rows. Only an admitted run replaces this receipt; pre-admission errors retain the idle or previous receipt. Requires import aner.data. Time O(1); auxiliary space O(1).

```text
data.read_bytes(value: DataTable) -> Int64
data.read_bytes(value: DataReport) -> Int64
```

Return consumed source bytes, including the header and native read-ahead; this differs from bytes in validated selected rows. Requires import aner.data. Time O(1); auxiliary space O(1).

## data.read_parquet

```text
data.read_parquet(path: String, columns: List, memory_bytes: Int64, batch_rows: Int64) -> DataTable
data.read_parquet(path: String, columns: List, memory_bytes: Int64, batch_rows: Int64, execution: DataExecution) -> DataTable
```

See the research methods reference for input, output and backend requirements.

## data.receipt

```text
data.receipt(value: DataExecution) -> String
```

Describe the operation, status, validation coverage, stop reason, counts, consumed bytes, elapsed time and managed peak. A receipt does not guarantee source snapshot identity. Only an admitted run replaces this receipt; pre-admission errors retain the idle or previous receipt. Requires import aner.data. Time O(1); bounded output space O(1).

```text
data.receipt(value: DataTable) -> String
data.receipt(value: DataReport) -> String
```

Describe the operation, status, validation coverage, stop reason, counts, consumed bytes, elapsed time and managed peak. A receipt does not guarantee source snapshot identity. Requires import aner.data. Time O(1); bounded output space O(1).

## data.rename

```text
data.rename(self: AdaptiveFrame, from: String, to: String) -> AdaptiveFrame
```

Rename one field without changing its stable identity, role or target-derived status. Time O(c + h); output descriptor space O(c + h), sharing immutable row selection.

## data.returned_rows

```text
data.returned_rows(value: DataExecution) -> Int64
```

Return materialized or emitted output rows; an aggregate report returns zero rather than its selected row count, while a write_csv report counts rows emitted to disk. Only an admitted run replaces this receipt; pre-admission errors retain the idle or previous receipt. Requires import aner.data. Time O(1); auxiliary space O(1).

```text
data.returned_rows(value: DataTable) -> Int64
data.returned_rows(value: DataReport) -> Int64
```

Return materialized or emitted output rows; an aggregate report returns zero rather than its selected row count, while a write_csv report counts rows emitted to disk. Requires import aner.data. Time O(1); auxiliary space O(1).

## data.role

```text
data.role(self: AdaptiveFrame) -> String
```

Inspect the stated native value without granting a new scientific or fitting contract. Bounds and stored type are checked. Time O(1), plus scalar device synchronization when applicable; output and auxiliary space O(1).

## data.row_id

```text
data.row_id(self: AdaptiveFrame, index: Int64) -> Int64
data.row_id(self: ContextBatch, index: Int64) -> Int64
```

Inspect the stated native value without granting a new scientific or fitting contract. Bounds and stored type are checked. Time O(1), plus scalar device synchronization when applicable; output and auxiliary space O(1).

## data.row_ids

```text
data.row_ids(self: AdaptiveFrame) -> List
data.row_ids(self: ContextBatch) -> List
```

Copy exact Int64 observation IDs in their current order into a managed List; large exports must use row_id(index). Time O(n); output space O(n), subject to managed value-slot limits.

## data.rows

```text
data.rows(value: DataReport) -> Int64
data.rows(value: DataTable) -> Int64
```

Return the matching row count of a report or the materialized row count of a table.

```text
data.rows(self: AdaptiveFrame) -> Int64
```

Inspect the stated native value without granting a new scientific or fitting contract. Bounds and stored type are checked. Time O(1), plus scalar device synchronization when applicable; output and auxiliary space O(1).

## data.sample_count

```text
data.sample_count(report: DataReport, column: String) -> Int64
```

Return retained valid sample values for this column; this may be smaller than valid(). Requires import aner.data. Time O(c); auxiliary space O(1) apart from returned text.

## data.scan_csv

```text
data.scan_csv(path: String, schema: DataSchema, missing: String) -> DataScan
```

Create a lazy CSV scan with an explicit schema and missing-value token.

## data.scan_csv_auto

```text
data.scan_csv_auto(path: String, missing: String = "NA", memory_bytes: Int64 = 8388608, sample_rows: Int64 = 0) -> DataScan
```

Discover a schema using the inference policy, then return a lazy scan with that schema. Aner 0.0.6 accepts just path, defaulting missing to NA, memory_bytes to 8388608 (8 MiB) and sample_rows to 0 (full-source inference); older runtimes require all four arguments. Named overrides may skip other defaulted parameters. Discovery reads the source now; terminal execution reopens and validates it. Use infer_csv followed by scan_csv when a scientist should review the recommendation first. Requires import aner.data and a native runtime with modern data support. Time O(b + c); managed inference workspace space O(memory_bytes), plus schema and plan metadata O(c).

## data.scan_table

```text
data.scan_table(table: DataTable) -> DataScan
```

Create a lazy plan over an existing typed table snapshot. Apply the existing selection, filtering, missing-value cleaning, unit conversion, summaries and CSV writing in bounded batches, without reopening the original CSV source. A spill-backed snapshot remains readable after the original source changes or is removed. Requires import aner.data and a native runtime with automatic data spill support. Planning time O(c); plan output space O(c).

## data.scanned_rows

```text
data.scanned_rows(report: DataExecution) -> Int64
```

Return fully validated source data records, excluding the header, including rows that failed filters. Only an admitted run replaces this receipt; pre-admission errors retain the idle or previous receipt. Requires import aner.data. Time O(1); auxiliary space O(1).

```text
data.scanned_rows(report: DataTable) -> Int64
data.scanned_rows(report: DataReport) -> Int64
```

Return fully validated source data records, excluding the header, including rows that failed filters. Requires import aner.data. Time O(1); auxiliary space O(1).

## data.schema

```text
data.schema() -> DataSchema
```

Create an empty CSV schema. Add columns with data.column.

## data.schema_description

```text
data.schema_description(schema: DataSchema) -> String
```

Describe column names, recommended types, unit metadata and missingness without materializing source data. Requires import aner.data and a native runtime with modern data support. Time O(c); output space O(c).

## data.select

```text
data.select(self: DataScan, columns: List) -> DataScan
data.select(self: DataTable, columns: List) -> DataScan
```

Return a lazy plan with exactly the ordered named columns. Filtering still validates every source field, including hidden columns. The source table or scan is unchanged. Time O(c + k c); plan space O(c + k). Requires import aner.data.

```text
data.select(self: AdaptiveFrame, columns: List) -> AdaptiveFrame
```

Project named fields while preserving source row identity, field roles and fitted influences. Time O(c + k c + k log(k + 1) + h); output descriptor space O(c + k + h), sharing row selection and source columns.

## data.selected_rows

```text
data.selected_rows(value: DataExecution) -> Int64
```

Return the number of fully validated source rows that passed every filter. Only an admitted run replaces this receipt; pre-admission errors retain the idle or previous receipt. Requires import aner.data. Time O(1); auxiliary space O(1).

```text
data.selected_rows(value: DataTable) -> Int64
data.selected_rows(value: DataReport) -> Int64
```

Return the number of fully validated source rows that passed every filter. Requires import aner.data. Time O(1); auxiliary space O(1).

## data.shuffle

```text
data.shuffle(self: ContextBatch, seed: Int64) -> ContextBatch
```

Shuffle inputs, targets and exact observation IDs with one seeded permutation. Time O(n p + h); output space O(n p + n + h).

## data.slice

```text
data.slice(self: AdaptiveFrame, start: Int64, stop: Int64) -> AdaptiveFrame
```

Create a checked nonempty half-open observation selection with the same identities and fitted dependencies. Time O(k + c + h); output descriptor space O(k + c + h), sharing source storage.

## data.spill_bytes

```text
data.spill_bytes(value: DataTable) -> Int64
data.spill_bytes(value: DataReport) -> Int64
data.spill_bytes(value: DataExecution) -> Int64
```

Return the retained spill-file byte count recorded by the operation; zero means it retained no automatic spill files. This is separate from source read_bytes and peak managed RAM bytes. Requires import aner.data and a native runtime with automatic data spill support. Time O(1); auxiliary space O(1).

## data.spilled

```text
data.spilled(value: DataTable) -> Bool
data.spilled(value: DataReport) -> Bool
data.spilled(value: DataExecution) -> Bool
```

Inspect whether this operation retained table output in temporary disk storage. A streaming summary or CSV output does not by itself constitute automatic table spill. This flag is also included in the execution receipt and provenance. Requires import aner.data and a native runtime with automatic data spill support. Time O(1); auxiliary space O(1).

## data.std

```text
data.std(report: DataReport, column: String) -> Float64
```

Return the population standard deviation (ddof=0) of present primitive numeric values; one observed value returns zero. Missing values are excluded. Statistics cover the validated selected rows actually consumed; inspect report.complete() and report.origin_complete() before making full-source population claims. Unit columns require the corresponding unit_min/unit_max/unit_std call with a literal output unit, rather than silently erasing units. Requires import aner.data. Time O(c); auxiliary space O(1).

## data.stop_reason

```text
data.stop_reason(value: DataExecution) -> String
```

Return the recorded reason execution stopped, including an incomplete preview or failed/cancelled operation when available. Only an admitted run replaces this receipt; pre-admission errors retain the idle or previous receipt. Requires import aner.data. Time O(1); bounded output space O(1).

```text
data.stop_reason(value: DataTable) -> String
data.stop_reason(value: DataReport) -> String
```

Return the recorded reason execution stopped, including an incomplete preview or failed/cancelled operation when available. Requires import aner.data. Time O(1); bounded output space O(1).

## data.storage

```text
data.storage(table: DataTable) -> String
```

Return "memory" or "disk" without materializing the table. Scalar accessors preserve their types and missingness on either backend; tensor conversion remains an explicit RAM allocation with its own output budget. Requires import aner.data and a native runtime with automatic data spill support. Time O(1); output space O(1).

## data.summarize

```text
data.summarize(scan: DataScan, max_bytes: Int64, batch_rows: Int64) -> DataReport
```

Execute a scan in bounded batches and compute a summary report. Explicit source-work/read/time limits can return an incomplete-prefix report; inspect complete() and receipt() before claiming full-source validation.

## data.summary

```text
data.summary(self: AdaptiveFrame) -> String
data.summary(self: FramePartition) -> String
data.summary(self: ContextBatch) -> String
```

Describe retained native contracts, actual supported storage/backend, roles or source accounting without running a model or reconstructing lost context. Time O(n + p + h) worst case for descriptor traversal; output space O(n + p + h) bounded by native limits.

```text
data.summary(report: DataReport) -> String
```

Format a cached report as text, including structure, column types, physical units, nullability, present/missing counts, numeric means, population spread, exact extrema, table backing and execution coverage. Obtain the cached report with table.overview(); rich samples and categories appear when captured explicitly. Does not read source or table cells. Formatting uses CPU and output memory. Requires import aner.data. Time and returned space O(profile metadata bytes).

## data.targets

```text
data.targets(self: ContextBatch) -> SemanticTensor
```

Return a shared SemanticTensor target view with aligned observation identity and target unit; unlabeled batches reject. Time O(n + h) descriptor construction; descriptor space O(n + h), sharing numeric storage.

## data.test

```text
data.test(self: FramePartition) -> AdaptiveFrame
```

Read the immutable exact population view with its original row identity and declared experiment role. Time O(1); additional space O(1), sharing retained state.

## data.text

```text
data.text(table: DataTable, row: Int64, column: String) -> String
```

Read a String table cell.

## data.time_folds

```text
data.time_folds(frame: AdaptiveFrame, time: String, initial: Duration, horizon: Duration, gap: Duration) -> List
```

See the research methods reference for input, output and backend requirements.

## data.to_tensor

```text
data.to_tensor(table: DataTable, max_bytes: Int64) -> Tensor
```

Convert a table of Int64/Float64 non-missing values to a tensor within a byte limit. Decimal columns are rejected; use decimal_values(...).to_float().to_tensor(...) for explicit rounding. Unit columns are rejected; use unit_values(...).values().to_tensor(...) for an explicit magnitude projection.

## data.top_frequency

```text
data.top_frequency(report: DataReport, column: String) -> Int64
```

Return the exact mode frequency only when category tracking is complete and nonempty. Requires import aner.data. Time O(c); auxiliary space O(1) apart from returned text.

## data.top_value

```text
data.top_value(report: DataReport, column: String) -> String
```

Return the most frequent retained value only when category tracking is complete and nonempty; incomplete or empty profiles fail instead of inventing a mode. Requires import aner.data. Time O(c); auxiliary space O(1) apart from returned text.

## data.train

```text
data.train(self: FramePartition) -> AdaptiveFrame
```

Read the immutable exact population view with its original row identity and declared experiment role. Time O(1); additional space O(1), sharing retained state.

## data.true_count

```text
data.true_count(report: DataReport, column: String) -> Int64
```

Return the exact count of true values in a Bool column. Missing observations remain excluded. Requires import aner.data. Time O(c); auxiliary space O(1) apart from returned text.

## data.unit_column

```text
data.unit_column(schema: DataSchema, name: String, unit: String, nullable: Bool) -> DataSchema
```

Declare a source-unit CSV column with packed Float64 storage; temperature codes create Point columns and linear codes create Quantity columns. The unit describes source values rather than converting them. Requires import aner.data and import aner.units. Time O(c); schema output space O(c).

## data.unit_max

```text
data.unit_max(report: DataReport, column: String, target_unit: String) -> Quantity<target_unit> | Point<target_unit>
```

Convert the maximum present physical value to the compatible literal target unit, preserving Quantity/Point kind. Missing observations are excluded; no valid observations, primitive source columns or incompatible unit kinds/dimensions fail explicitly. Requires import aner.data and import aner.units. Time O(c); auxiliary space O(1).

## data.unit_mean

```text
data.unit_mean(report: DataReport, column: String, target_unit: String) -> Quantity<target_unit> | Point<target_unit>
```

Convert the mean of present physical values to the literal target unit. A temperature mean remains a Point; an all-missing column fails. Primitive columns, incompatible dimensions and wrong quantity/point kind are rejected. Requires import aner.data and import aner.units. Time O(c); auxiliary space O(1).

## data.unit_min

```text
data.unit_min(report: DataReport, column: String, target_unit: String) -> Quantity<target_unit> | Point<target_unit>
```

Convert the minimum present physical value to the compatible literal target unit, preserving Quantity/Point kind. Missing observations are excluded; no valid observations, primitive source columns or incompatible unit kinds/dimensions fail explicitly. Requires import aner.data and import aner.units. Time O(c); auxiliary space O(1).

## data.unit_std

```text
data.unit_std(report: DataReport, column: String, target_unit: String) -> Quantity<target_unit>
```

Return population standard deviation (ddof=0) in the requested compatible linear quantity unit. For Point temperature columns request an interval code such as "delta_degC", rather than "degC"; Point output targets are rejected at runtime. A single observed value returns zero. Missing observations are excluded; no valid observations, primitive source columns or incompatible unit kinds/dimensions fail explicitly. Requires import aner.data and import aner.units. Time O(c); auxiliary space O(1).

## data.unit_value

```text
data.unit_value(table: DataTable, row: Int64, column: String, target_unit: String) -> Quantity<target_unit> | Point<target_unit>
```

Read and convert one present physical cell to the literal target unit; source dimensions and quantity/point kind must match. Primitive source columns and missing cells are rejected; no raw magnitude is silently returned. Requires import aner.data and import aner.units. Time O(c); auxiliary space O(1).

## data.unit_values

```text
data.unit_values(table: DataTable, column: String, target_unit: String) -> Array<Quantity<target_unit>> | Array<Point<target_unit>>
```

Convert a physical column into a fresh detached typed Array, including when its unit already matches or the table is disk-backed. This explicit RAM materialization must fit Array capacity and byte budgets. All cells must be present: filter data.col(column).is_present() before collection to choose that policy explicitly. Primitive source columns, incompatible dimensions and wrong quantity/point kind are rejected. Call .values() on the returned array to explicitly project raw Float64 magnitudes before .to_tensor(). Requires import aner.data and import aner.units. Time O(c + n) for memory tables, O(nc) for disk tables; output space O(n), where n is collected rows.

## data.valid

```text
data.valid(report: DataReport, column: String) -> Int64
```

Return the valid-value count for a report column.

## data.validation

```text
data.validation(self: FramePartition) -> AdaptiveFrame
```

Read the immutable exact population view with its original row identity and declared experiment role. Time O(1); additional space O(1), sharing retained state.

## data.with_execution

```text
data.with_execution(scan: DataScan, execution: DataExecution) -> DataScan
```

Return a new immutable scan plan retaining the supplied shared execution controller. Planning performs no file I/O; simultaneous terminal operations on one controller are rejected. Requires import aner.data. Time O(c + p); plan space O(c + p), where c is schema columns and p is retained plan metadata.

## data.with_profile

```text
data.with_profile(scan: DataScan) -> DataScan
data.with_profile(scan: DataScan, sample_rows: Int64, max_categories: Int64) -> DataScan
```

Return a lazy plan that captures a native profile while collect or preview loads selected rows. No second source scan or per-row interpreter callback is needed; profiling still adds bounded CPU and storage work. Defaults retain 1024 sampled rows and 64 categories per column. Source validation, filters, unit conversion, row order, spill and execution limits remain authoritative. A preview profile describes its selected prefix, and its receipt declares incomplete coverage. Requires import aner.data. Planning time O(c + p); plan space O(c + p), with bounded profile workspace charged during execution.

## data.with_profile_workers

```text
data.with_profile_workers(scan: DataScan, workers: Int64) -> DataScan
```

Return a lazy plan requesting CPU workers only for an explicit streaming profile() terminal. Column accumulators are disjoint; row order, exact values and deterministic samples are preserved. Fused collect/preview profiling remains serial. No GPU profiler or automatic all-core selection is introduced; more workers need not improve performance. Requires import aner.data. Planning time O(c + p); plan space O(c + p).

## data.with_spill

```text
data.with_spill(scan: DataScan, directory: String, max_bytes: Int64) -> DataScan
```

Return an immutable plan with automatic spill enabled and the chosen temporary directory and disk quota. This is already enabled by default. Planning performs no file I/O; directory permissions are checked only if output needs to spill. Collection and preview preserve all selected rows within their explicit row/work limits; retained table data can exceed RAM while parser and batch work must still fit max_bytes. Disk or quota failures throw without returning a partial table. Spill files are ephemeral storage; use write_csv for a durable export. Requires import aner.data and a native runtime with automatic data spill support. Planning time O(c + p); plan output space O(c + p).

## data.without_profile

```text
data.without_profile(scan: DataScan) -> DataScan
```

Return a new plan with fused profiling disabled. Collection still captures its lightweight overview; a table without a rich profile fails profile() access explicitly. Requires import aner.data. Planning time O(c + p); plan space O(c + p).

## data.without_spill

```text
data.without_spill(scan: DataScan) -> DataScan
```

Return an immutable plan requiring collected output to remain in the managed RAM budget. Collection fails explicitly when retained output and workspace cannot fit; it never silently truncates a dataset. Summaries and streaming write_csv still process bounded batches. Requires import aner.data and a native runtime with automatic data spill support. Planning time O(c + p); plan output space O(c + p).

## data.write_csv

```text
data.write_csv(scan: DataScan, path: String, memory_bytes: Int64, batch_rows: Int64) -> DataReport
```

Stream selected and cleaned rows to disk in batches without collecting the full dataset. Validate all consumed source columns, and publish output only when execution reaches validated EOF; cancellation, invalid input and incomplete source bounds fail without publishing a partial result. Physical output headers retain accurate unit suffixes: converted units update the suffix and physical columns without one receive it; duplicate output names fail. The returned report retains statistics and execution coverage. Requires import aner.data and a native runtime with modern data support. Time O(b + rc); managed workspace space O(memory_bytes), plus output disk space O(rc).

## data.zeros

```text
data.zeros(report: DataReport, column: String) -> Int64
```

Return the count of valid values equal to numeric zero. Only primitive numeric or physical numeric columns are accepted; counts apply to valid observations. Requires import aner.data. Time O(c); auxiliary space O(1) apart from returned text.
