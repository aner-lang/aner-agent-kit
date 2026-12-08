# science in Aner 0.1.3

See the requirements of the selected operation.

`import aner.science`

## science.add

```text
science.add(self: EvidenceTensor, other: EvidenceTensor) -> EvidenceTensor
```

Add compatible source-aware affine evidence with shared covariance terms retained; unknown or unresolved cross-registry correlation fails. Time O(n + a + h); output space O(n + a + h).

## science.affine

```text
science.affine(self: EvidenceTensor, slope: Float64, intercept: Float64, slope_unit: String, output_unit: String) -> EvidenceTensor
```

Propagate a declared frozen physical affine relationship, checking slope times input dimensions against output units; this is input-noise propagation, not learned parameter uncertainty. Time O(n + a + h); output space O(n + a + h).

## science.calibrated

```text
science.calibrated(values: Tensor, unit: String, noise_stddev: Float64, calibration_stddev: Float64) -> EvidenceTensor
```

Declare n by 1 CPU Float64 readings with mutually independent per-observation noise and one shared calibration source, independent of that noise. Finite nonnegative standard deviations are required. Time O(n); source/value descriptor space O(n).

## science.convert

```text
science.convert(self: EvidenceTensor, unit: String) -> EvidenceTensor
```

Convert supported measurement units and scale affine source loadings; a unit offset does not change variance. Time O(n + a + h); output space O(n + a + h).

## science.covariance

```text
science.covariance(self: EvidenceTensor, row: Int64, column: Int64, other: EvidenceTensor, other_row: Int64, other_column: Int64) -> Float64
```

Return joint covariance for two selected scalars with compatible retained sources; unresolved independent registries fail. Time O(a_i + a_j); auxiliary space O(1).

## science.exact

```text
science.exact(values: SemanticTensor) -> EvidenceTensor
```

Explicitly declare exact CPU Float64 scientific values; absence of a variance never implies this declaration. Time O(1); additional descriptor space O(1), sharing values.

## science.explain

```text
science.explain(self: EvidenceTensor) -> String
```

Describe retained native contracts, actual supported storage/backend, roles or source accounting without running a model or reconstructing lost context. Time O(n + p + h) worst case for descriptor traversal; output space O(n + p + h) bounded by native limits.

## science.export_values

```text
science.export_values(self: EvidenceTensor, reason: String) -> ContextExport
```

Explicitly acknowledge evidence/context loss, returning shared raw Tensor plus a report that uncertainty was not consumed. Time O(h + reason bytes); report space O(h + reason bytes), shared numeric storage O(1).

## science.gather_rows

```text
science.gather_rows(self: EvidenceTensor, indices: List) -> EvidenceTensor
```

Gather or duplicate evidence while preserving original shared source identities; copying never creates independent measurements. Time O(N + k p + a + h); output space O(k p + a + k + h).

## science.item

```text
science.item(self: EvidenceTensor) -> Float64
```

Inspect the stated native value without granting a new scientific or fitting contract. Bounds and stored type are checked. Time O(1), plus scalar device synchronization when applicable; output and auxiliary space O(1).

## science.mean

```text
science.mean(self: EvidenceTensor, other: EvidenceTensor) -> EvidenceTensor
```

Compute the explicit equal-weight mean of compatible evidence, preserving shared calibration and repeated-observation correlation. Time O(n + a + h); output space O(n + a + h).

## science.measurements

```text
science.measurements(values: SemanticTensor, source_names: List, stddevs: List, coefficients: Tensor, error_unit: String, independence: String) -> EvidenceTensor
```

Declare a bounded CPU Float64 affine source model with explicit independent base sources and finite coefficient matrix; uncertainty is not a probability distribution. Time O(n s + s log s); output sparse-map space O(n + a + s), capped at 65,536 cells/4,096 sources/262,144 coefficients.

## science.source_bytes

```text
science.source_bytes(self: EvidenceTensor) -> Int64
```

Report allocated source-map vector buffers, including capacities and excluding registry/String/allocator overhead. Time O(n); auxiliary space O(1).

## science.source_entries

```text
science.source_entries(self: EvidenceTensor) -> Int64
```

Count retained active affine source coefficients. Time O(n); auxiliary space O(1).

## science.standard_uncertainty

```text
science.standard_uncertainty(self: EvidenceTensor) -> Float64
science.standard_uncertainty(self: EvidenceTensor, row: Int64, column: Int64) -> Float64
```

Return the square root of supported variance at a selected scalar, failing for unknown uncertainty. Time O(a_i); auxiliary space O(1).

## science.subtract

```text
science.subtract(self: EvidenceTensor, other: EvidenceTensor) -> EvidenceTensor
```

Subtract compatible source-aware affine evidence; an observation minus itself cancels its own sources. Time O(n + a + h); output space O(n + a + h).

## science.summary

```text
science.summary(self: EvidenceTensor) -> String
```

Describe retained native contracts, actual supported storage/backend, roles or source accounting without running a model or reconstructing lost context. Time O(n + p + h) worst case for descriptor traversal; output space O(n + p + h) bounded by native limits.

## science.unit

```text
science.unit(self: EvidenceTensor) -> String
```

Inspect the stated native value without granting a new scientific or fitting contract. Bounds and stored type are checked. Time O(1), plus scalar device synchronization when applicable; output and auxiliary space O(1).

## science.unknown

```text
science.unknown(values: SemanticTensor) -> EvidenceTensor
```

Declare unknown uncertainty for CPU Float64 scientific values; unsupported propagation refuses to treat it as zero. Time O(1); additional descriptor space O(1), sharing values.

## science.variance

```text
science.variance(self: EvidenceTensor) -> Float64
science.variance(self: EvidenceTensor, row: Int64, column: Int64) -> Float64
```

Return supported variance at a selected scalar, failing for unknown uncertainty. Time O(a_i) active source coefficients; auxiliary space O(1).
