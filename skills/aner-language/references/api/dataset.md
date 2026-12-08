# dataset in Aner 0.1.3

See the requirements of the selected operation.

`import aner.dataset`

## dataset.audit

```text
dataset.audit(partition: DatasetPartition) -> String
```

Verify exact eligible-row coverage, unique roles, source/schema equality, and disjoint attached groups when enabled. Report source and row-selection fingerprints. Time/metadata O(n+g).

```text
dataset.audit(partition: DatasetFolds) -> String
```

Verify every eligible row validates exactly once across folds and whole groups never span validation folds. Official test is excluded by construction. Time/metadata O(n+g).

## dataset.batch

```text
dataset.batch(schedule: DatasetBatches, index: Int64) -> Dataset
```

Return a zero-based mini-batch view over shared immutable data. O(b) selected-row indices; features are materialized only when requested. for batch in schedule iterates the same order.

## dataset.batches

```text
dataset.batches(data: Dataset, size: Int64, seed: Int64, shuffle: Bool) -> DatasetBatches
```

Create an immutable lazy batch schedule, with unbiased SplitMix64 Fisher-Yates shuffling when enabled. Exactly one occurrence per selected source row, including the incomplete final batch; roles and groups are preserved. Schedule time/indices O(n), batch access O(b), materialized features O(b×d). Batch feature and one-hot sizes must fit the Tensor bound.

## dataset.center

```text
dataset.center(scaler: Standardizer) -> Tensor
```

Return the fitted per-feature means as a 1 × features tensor.

## dataset.citation

```text
dataset.citation(data: Dataset) -> String
```

Return the dataset citation.

## dataset.class_name

```text
dataset.class_name(data: Dataset, index: Int64) -> String
```

Return a class name by zero-based class index.

## dataset.classes

```text
dataset.classes(data: Dataset) -> Int64
```

Return the number of dataset classes.

## dataset.cols

```text
dataset.cols(data: Dataset) -> Int64
```

Return the number of feature columns.

## dataset.count

```text
dataset.count() -> Int64
```

Return the number of bundled datasets.

```text
dataset.count(value: DatasetFolds) -> Int64
```

Return the number of folds. O(1).

```text
dataset.count(value: DatasetBatches) -> Int64
```

Return the number of batches, including the incomplete final batch. O(1).

## dataset.description

```text
dataset.description(data: Dataset) -> String
```

Return the dataset description.

## dataset.diabetes

```text
dataset.diabetes() -> Dataset
```

Load the bundled Pima diabetes classification dataset with its documented missing-value handling.

## dataset.feature_name

```text
dataset.feature_name(data: Dataset, index: Int64) -> String
```

Return a feature name by zero-based column index.

## dataset.feature_unit

```text
dataset.feature_unit(data: Dataset, index: Int64) -> String
```

Return a feature unit by zero-based column index.

## dataset.features

```text
dataset.features(data: Dataset) -> Tensor
```

Return the feature matrix for the rows in this dataset view.

## dataset.fit_standardizer

```text
dataset.fit_standardizer(features: Tensor) -> Standardizer
```

Fit per-feature mean and scale from a feature matrix. Fit on training rows, then reuse the result for test rows.

```text
dataset.fit_standardizer(features: Dataset) -> Standardizer
```

Fit population means/scales using source-row streaming, avoiding a full feature Tensor. Reject validation/test roles. Constant columns use scale 1; fitted statistics remain immutable. Time O(n×d), auxiliary statistics O(d).

## dataset.fold

```text
dataset.fold(folds: DatasetFolds, index: Int64) -> DatasetPartition
```

Return immutable training/validation views for a zero-based fold. Official test stays outside folds. Time and metadata O(n); source pixels/features are shared.

## dataset.from_tensors

```text
dataset.from_tensors(features: Tensor, targets: Tensor) -> Dataset
```

Create an immutable custom source from finite feature rows and an N×1 tensor of exact nonnegative class IDs below 1024. Rows must match. Class names are generated deterministically. Source SHA256 fingerprints values, labels and schema; role starts unspecified. Time/storage O(n×d).

## dataset.id

```text
dataset.id(index: Int64) -> String
```

Return the bundled dataset identifier at a zero-based catalogue index.

## dataset.iris

```text
dataset.iris() -> Dataset
```

Load the bundled Iris classification dataset.

## dataset.kfold

```text
dataset.kfold(data: Dataset, count: Int64, seed: Int64) -> DatasetFolds
```

Create 2–100 seeded stratified folds, preserving attached whole groups. Every eligible row validates exactly once; all other folds form training. Validation/test roles and official test are excluded. Row path time/metadata O(n+c×k); group path O(g k² c) bounded work.

```text
dataset.kfold(data: Dataset, count: Int64, seed: Int64, stratify: Bool, group_aware: Bool) -> DatasetFolds
```

Select fold stratification/group policy explicitly. Whole-group balancing is a seeded heuristic, not an exact size guarantee. Every requested stratified fold must retain every class or fail. Metadata O(n+g+kc); no feature Tensor is materialized.

## dataset.license

```text
dataset.license(data: Dataset) -> String
```

Return the dataset license information.

## dataset.load

```text
dataset.load(name: String) -> Dataset
```

Load a bundled dataset by its catalogue identifier.

## dataset.mnist

```text
dataset.mnist(directory: String, partition: String) -> Dataset
```

Load local verified canonical MNIST IDX bytes. partition is train (60000 rows) or test (10000 held-out rows); exact 28×28 shape and four pinned file SHA256 values are checked. Source pixels remain uint8; batches materialize /255.0 values. Full feature Tensor exceeds the one-million-element bound. Time/compact source memory O(n×784).

## dataset.name

```text
dataset.name(data: Dataset) -> String
```

Return the dataset name.

## dataset.one_hot

```text
dataset.one_hot(data: Dataset) -> Tensor
```

Return class targets as an N × classes one-hot tensor.

## dataset.partition

```text
dataset.partition(data: Dataset, validation: Float64, test: Float64, seed: Int64) -> DatasetPartition
```

Create exact rounded train/validation/test row counts with seeded class stratification and group preservation when groups are attached. Fractions are nonnegative, not both zero, and sum below one; each requested class partition must be nonempty. Canonical MNIST training allows validation only: test=0. Held-out roles cannot be repartitioned. Row path time/indices O(n+c); group heuristic may produce different sizes and can fail explicitly.

```text
dataset.partition(data: Dataset, validation: Float64, test: Float64, seed: Int64, stratify: Bool, group_aware: Bool) -> DatasetPartition
```

Explicit partition policy. Row stratification yields exact rounded total counts; attached whole groups use a seeded size/class-balance heuristic, never split groups, and do not promise exact fractions or globally optimal balance. Infeasible class/group coverage fails. Group heuristic O(g k² c) work and O(n+g+kc) metadata, bounded by 50 million work units.

## dataset.provenance

```text
dataset.provenance(data: Dataset) -> String
```

Report source SHA256, role, row count, row-selection hash, split/fold seed/settings and attached group-selection hash. Identity is source fingerprint plus original row ID. Time O(n), bounded text plus hashing state.

## dataset.require_disjoint

```text
dataset.require_disjoint(left: Dataset, right: Dataset) -> Unit
```

Reject duplicate source-row identities and any shared attached groups; group metadata must be consistent. Use before training/validation and final testing. Time/auxiliary metadata O(n+m).

## dataset.require_training

```text
dataset.require_training(data: Dataset) -> Unit
```

Fail before fitting when data has validation/test role. Legacy unpartitioned built-ins retain unspecified role for compatibility. O(1).

## dataset.role

```text
dataset.role(data: Dataset) -> String
```

Return unspecified, training, validation, or test. Immutable selection/batching preserves role. O(1).

## dataset.row_ids

```text
dataset.row_ids(data: Dataset) -> Tensor
```

Return exact source-row IDs in view order as an N × 1 tensor.

## dataset.rows

```text
dataset.rows(data: Dataset) -> Int64
```

Return the number of rows in this dataset view.

## dataset.scale

```text
dataset.scale(scaler: Standardizer) -> Tensor
```

Return the fitted per-feature scales as a 1 × features tensor.

## dataset.sha256

```text
dataset.sha256(data: Dataset) -> String
```

Return the dataset content SHA256 for provenance and reproducibility.

## dataset.source

```text
dataset.source(data: Dataset) -> String
```

Return the dataset source.

## dataset.split

```text
dataset.split(data: Dataset, test: Float64, seed: Int64) -> DatasetSplit
```

Create a reproducible stratified train/test split. test is strictly between 0.0 and 1.0; every class needs at least two rows. Both views preserve source-row order.

## dataset.synthetic

```text
dataset.synthetic(rows: Int64, inputs: Int64, classes: Int64, seed: Int64) -> Dataset
```

Create a deterministic finite synthetic classification source with native teacher labels and a value/schema fingerprint. Starts with unspecified role; partition before fitting. Requires 1..1000000 rows, 1..4096 inputs, 2..256 classes and at most 8M feature elements (64,000,000 bytes of Float64 values) and 500M teacher-work units. Source generation and labeling time O(n d c), source space O(n d + n + d c); batches avoid a full-source Tensor. This is a controlled fixture, not a real-world accuracy benchmark.

## dataset.targets

```text
dataset.targets(data: Dataset) -> Tensor
```

Return class IDs as an N × 1 tensor.

## dataset.test

```text
dataset.test(split: DatasetSplit) -> Dataset
```

Return the testing dataset view from a split.

```text
dataset.test(split: DatasetPartition) -> Dataset
```

Return the protected test view; fails when this partition deliberately has no test selection. Official MNIST test is loaded separately. O(1).

## dataset.titanic

```text
dataset.titanic() -> Dataset
```

Load the bundled Titanic survival classification dataset with its documented feature encoding.

## dataset.train

```text
dataset.train(split: DatasetSplit) -> Dataset
```

Return the training dataset view from a split.

```text
dataset.train(split: DatasetPartition) -> Dataset
```

Return the immutable training view with protected training role. O(1) shared descriptor.

## dataset.transform

```text
dataset.transform(scaler: Standardizer, features: Tensor) -> Tensor
```

Apply a fitted standardizer to a feature matrix with the same feature count.

## dataset.validation

```text
dataset.validation(partition: DatasetPartition) -> Dataset
```

Return the protected validation view. Fitting and repartitioning held-out rows fail. An absent validation selection raises an error. O(1).

## dataset.version

```text
dataset.version(data: Dataset) -> String
```

Return the bundled dataset version.

## dataset.wine

```text
dataset.wine() -> Dataset
```

Load the bundled Wine classification dataset.

## dataset.with_groups

```text
dataset.with_groups(data: Dataset, keys: List) -> Dataset
```

Attach one immutable Int64/String group key per selected row. Key types remain distinct. Subsequent group-aware partitions/folds preserve entire groups; wrong counts, empty String keys and unsupported key types fail. Time/source-row metadata O(n), bounded total key bytes.
