# Research methods

These APIs run in the Aner interpreter. Project-local imports also work through `aner check`, the notebook session and the native compiler’s supported CPU subset. The process-based cluster methods use an owner-only `parallel.cluster` configuration and matching Aner builds on each enrolled worker. They inherit the process transport’s macOS and Linux scope. Cluster setup

## Language and arrays

### Import project code

Put reusable functions in `.aner` files. A module can declare functions and import other modules. An exported function uses `public fn` and declares its result type. Each file resolves relative imports from its own directory. The project boundary is the entry file’s directory for CLI programs and the current working directory for notebook cells. A cell uses the alias it declares in that cell. The resolver reports cycles and inaccessible exports. Native build receipts include the source graph identity.

```aner
// stats.aner
public fn square(x: Float64) -> Float64 { return x * x }
```

```aner
// study.aner
import "stats.aner" as stats
print(stats.square(3.0))
```

### Reduce and slice packed arrays

`values.sum(axis)`, `values.mean(axis)` and `values.std(axis, ddof)` accept Float32 and Float64 `NDArray` values. The reduced axis stays in the Float64 result with extent one. Pass an explicit `ddof`, e.g. zero for population standard deviation. A zero-length reduced axis yields zero for `sum`, and `mean` and `std` require enough observations. Axis indices are zero-based.

`values.slice(axis, start, stop)` is a read-only, half-open view. It retains the underlying storage, uses its strides and sees later writes to the source. `.copy()` makes a writable independent array. Ordinary scalar reductions and array dtype rules continue to apply. Packed array guide

## Prepare and move research data

### Group and join tables

`data.group_by(table, keys, value, row_id, memory_bytes)` returns the key columns followed by `count`, `present`, `sum`, `mean` and `first_id`. It preserves the order of first appearance of each group. `present` counts nonmissing values, while `first_id` retains the exact Int64 observation ID from the first row in the group. An all-missing group yields missing aggregates. A physical-point column has a mean in its original unit.

`data.join(left, right, left_keys, right_keys, kind, cardinality, nulls_match, memory_bytes)` supports `inner` and `left`. Cardinality is one of `one_to_one`, `one_to_many`, `many_to_one` and `many_to_many`. A violation fails the operation before publishing a table. The result keeps left-column order and appends non-key right fields with a `right_` prefix. Keys are compared using their typed values. `nulls_match` controls whether missing keys can match one another. The SQLite-backed operators use temporary disk staging and preserve exact Int64 keys. The build needs SQLite to enable these two operations.

### Load PostgreSQL or a projected Parquet file

`postgres.query_table(connection, sql, parameters, memory_bytes[, execution])` runs one parameterized query in an owned read-only transaction on an idle connection. It consumes libpq single-row results into a spillable typed snapshot. Bigint stays Int64, `numeric` stays text and SQL NULL stays missing. Use an explicit `ORDER BY` when order matters for downstream analysis. During cancellation or a connection failure, an in-flight read may close the connection.

`data.read_parquet(path, columns, memory_bytes, batch_rows[, execution])` reads the named fields from a local file. The supported flat subset consists of nullable Int32, Int64, Float32, Float64, Bool and UTF-8 strings. Int32 becomes Int64 and Float32 becomes Float64. Use `data.parquet_available()` to check the build. A source build enables this reader with `ANER_USE_PARQUET=ON` and installed Arrow and Parquet C++ libraries. A source build enables the native PostgreSQL connector through `ANER_USE_POSTGRES=ON` and libpq. PostgreSQL connection guide

Both methods return an explicit replayable `DataTable`. `data.batch(table, start, count, memory_bytes)` extracts a bounded sequential range from either source. It also works on collected CSV tables. Table budgets govern managed memory and spill storage. Driver buffers, native library overhead and process RSS are separate measurements. Source consumption happens during the read call. A language-level live cursor is outside this snapshot API.

### Append a snapshot with PostgreSQL COPY

`postgres.copy_from_table(connection, source, schema, table, columns, batch_bytes)` streams the selected fields into an existing destination using a transaction and bounded CSV chunks. Source and destination column names must match in the supplied order. Missing cells are SQL NULL, while empty strings remain strings. The method returns the number of committed rows. Use an idle, dedicated connection and a complete snapshot. PostgreSQL enforces destination constraints. A lost commit acknowledgement is reported as an unknown outcome.

## Keep analysis tied to the study design

### Chronological folds

`data.time_folds(frame, time, initial, horizon, gap)` returns up to 128 expanding-window `FramePartition` values. Pass the name of a complete DateTime column and `Duration` values. The earliest timestamp anchors the windows. Each validation range is half-open, and training ends before the requested gap. Equal timestamps are ordered by exact observation ID and stay on the same side of each time boundary. Empty validation windows are skipped. Each fold authorizes training on its own earlier rows.

```aner
let folds = data.time_folds(observations, "observed_at",
    Duration.from_seconds(2592000), Duration.from_seconds(604800),
    Duration.from_seconds(86400))
let fold = cast<FramePartition>(folds.get(0))
```

### Fit mean imputation on training rows

`ml.fit_imputer(training, columns, "mean")` accepts selected nullable Float64 features from an authorized training frame. The fitted `FeatureLedger` exposes `.observed_counts()` and `.center()`. `.transform(frame)` fills missing values with the corresponding training mean and carries the fitted scope and feature identities forward. The transform uses the original feature units. An entirely missing training field is an error. Imputer persistence is currently unavailable.

### Compare two fixed predictors with a paired bootstrap

`metrics.paired_bootstrap(a, b, truth, "mae", resample_by, confidence, replicates, seed[, workers])` aligns two `ContextPrediction` values to the same protected `ContextBatch`. It resamples paired absolute-error differences by `row` or `group` and returns the estimate, percentile bounds, sampling units, confidence and seed. The estimate is MAE of `a` minus MAE of `b`. Group replication samples whole groups and computes a row-weighted difference within each replicate. A seed fixes the draw for each replicate independently of the local worker count. This estimates variation over the held-out population with both fits held fixed.

## Use cluster CPU, RAM and GPU

### Run independent e-means restarts

`ml.emeans_restarts(features, clusters, epochs, seeds, execution, max_bytes_per_worker)` runs full Float32 fits. With an enrolled cluster each worker retains its own copy of the full matrix for its assigned seeds. The worker uses its configured `cpu`, `mps` or `cuda` backend. Each attempt is scored with a common Float32 CPU rule on the training matrix. The result lists objectives, timings, seeds, worker IDs, devices and workspace in seed order. `winner` is a portable CPU `CentroidModel`, with ties resolved by the original seed order. Cast it from the result dictionary and pass Float32 CPU input to its predictor. A failed attempt fails the request.

### Reduce exact integer results

`parallel.reduce(iterations, task, parameters, "int64_sum", execution, seed, max_bytes, width)` accepts an isolated task that returns a nonnegative Int64 or a fixed-width list of nonnegative Int64 values. Pass `width: 1` for a scalar task or the exact width of each list. The same addressed seed is used for a given iteration across execution plans. Cluster workers combine count blocks before transfer, so the coordinator stores the aggregate and receives compact summaries. A negative count, overflow, malformed result or incomplete run fails the call.

### Scatter rows to their owners

`parallel.scatter_rows(table, execution, columns, max_bytes_per_worker)` stages one contiguous worker range at a time. Supply a nonmissing Int64 observation ID as the first selected column, followed by primitive Int64, Float64 or Bool fields. Use unique IDs when joining downstream predictions by observation. The dictionary records `worker_ranges`, `columns`, `types` and `shards`. The `shards` value is `OutputResults<Int64>` with alternating value and missing-flag lanes in projection order. Bool uses zero and one. Float64 uses its exact bits and `parallel.shard_float(bits)` decodes them. The checked repetition API can consume those resident rows on their owners with their global indices. `.collect()` explicitly transfers a resident result to the coordinator.

### Reserve cooperative worker capacity

`parallel.reserve(execution, per_worker_resources, lease_duration)` returns a leased `ParallelContext`. Supply one dictionary per enrolled worker in configuration order, with Int64 keys `cpu_slots`, `ram_bytes`, `gpu_bytes`, `ram_capacity_bytes` and `gpu_capacity_bytes`. Capacity is the common managed allowance for cooperating Aner processes on the worker host. CPU-only records use zero GPU bytes and capacity. On Metal, GPU bytes contribute to the unified host RAM total. The lease uses whole seconds from 1 to 3,600.

The worker processes hold the grants. A partial admission releases that request’s earlier tentative grants. Expiry or loss fences the worker cohort, and `parallel.release(leased_execution)` closes it explicitly. Checked repetitions, reduction, scatter, e-means restarts and sharded prediction accept the leased context. Use `parallel.tune_repeat` before requesting a lease. Managed reservations coordinate Aner processes under the same worker account. Available RAM and VRAM can also be affected by other workloads.

### Score a fixed Dense classifier on the shards

`ml.predict_sharded(model, scatter, execution, batch_rows)` sends one bounded inference payload per worker. It carries the fixed topology, parameters, fitted preprocessing, precision and class order. The scatter projection has the observation ID first and the numeric features in fitted order. All inference feature values must be present. The result dictionary contains `predictions`, a resident `OutputResults<Int64>` with observation ID, zero-based class index and one exact Float64 probability bit lane per class. It also reports class names and model transfer bytes. Use a Float32 model for a Metal cohort.

### Pick a CPU repetition plan with a pilot

`parallel.tune_repeat(execution, task, parameters, iterations, seed, pilot_budget)` times the same iteration prefix across a bounded set of local or enrolled CPU plans. Plans vary admitted slots and cluster request limits. The chosen `execution` value is reusable with `parallel.repeat`. `candidate_receipts` identifies actual work, transfers and timing for each candidate. The pilot charges its repetitions against `pilot_budget` and keeps the scientific iterations and random seeds fixed across plans. Time the full production workload when comparing plans.

### Overlap CNN gradient communication

`model.overlap_gradients(bucket_bytes)` enables experimental gradient overlap for the existing CUDA/MPI/NCCL CNN path. Use a multiple of eight from 256 bytes through 64 MiB. Zero disables the option. Finalized gradient segments are reduced in place in the same parameter order on a separate CUDA communication stream. The training step waits for transport completion and a rank-wide finite result before updating model parameters. Empty ranks participate in the same collective sequence. Apply the option again after loading a checkpoint. CNN distributed training

## Arity in Aner 0.1.3

The published API guide describes two defaults that the 0.1.3 checker rejects with E1002. For `let a = NDArray<Float64>(List(2, 2), 1.0)`, `a.std(0, 0)` passes checking and `a.std(0)` fails. For an eligible scalar task, `parallel.reduce(3, hits, List(), "int64_sum", parallel.local(workers: 1), 7, 1048576, 1)` passes checking. Omitting its final width fails. Here `hits` is a top-level `fn hits(p: List, i: Int64, s: Int64) -> Int64 { return 1 }`.

Upstream guide at the manifest source revision: `docs/RESEARCH_METHODS.md`.
