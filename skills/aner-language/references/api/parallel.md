# parallel in Aner 0.1.3

Local CPU is available for eligible tasks. Worker processes, enrollment and selected device support depend on the plan and platform.

`import aner.parallel`

[Research workflow contracts and current limits](../research-methods.md)

## parallel.cluster

```text
parallel.cluster(config: String) -> ParallelContext
```

Load explicitly configured local/SSH workers. Remote work starts at a supported execution call, not enrollment discovery. repeat supports checked CPU cluster tasks, immutable input registration and ordered typed outputs; ml.fit supports eligible neural replicas. Parsing time O(b); context space O(w + b) for bounded configuration bytes b and worker records w. CPU repeat retains one admitted worker cohort per owning program execution or native Session for unchanged ordered worker definitions. Configuration changes replace it; idle cohorts expire on the next call after 300 seconds unless live resident outputs pin their owners. Return, reset, destruction, failure and cancellation reap workers. Optimized collectives are not implemented.

## parallel.cols

```text
parallel.cols(result: SimulationResults) -> Int64
```

Return the common nonempty numeric output width. Scalar tasks have one column. Time O(1); auxiliary space O(1).

## parallel.column

```text
parallel.column(result: SimulationResults, column: Int64) -> List
```

Copy one numeric output column in iteration order to a List. Time O(n); returned space O(n) for n completed repetitions, subject to collection limits.

## parallel.inventory

```text
parallel.inventory() -> String
```

Return JSON for discovered local CPU availability, effective worker policy and discovery notes. CPU counts bound worker admission; they do not assign workers to CPUs or imply dedicated physical cores. Time and output space O(b + t) for bounded control-file bytes b and inspected topology entries t; no remote execution or network scan.

## parallel.local

```text
parallel.local() -> ParallelContext
```

Create an automatic local worker-thread context for CPU tasks. Threads are reusable and bounded; the OS chooses their logical CPUs, with no per-worker CPU pinning. Time and context space O(p + q) for p workers and bounded queue q; eligible repeat tasks use isolated source execution; unrestricted shared callbacks are not admitted.

```text
parallel.local(workers: Int64) -> ParallelContext
```

Create a bounded native worker-thread context for CPU tasks. Zero chooses automatic; a positive worker count must fit the effective CPU budget. The count does not reserve or assign logical CPUs. Time and context space O(p + q); this budget does not reconfigure unrelated numerical providers.

## parallel.mean

```text
parallel.mean(result: SimulationResults) -> Float64
```

Return the descriptive mean of output column zero. Time O(n); auxiliary space O(1).

```text
parallel.mean(result: SimulationResults, column: Int64) -> Float64
```

Return one numeric column mean over the completed ordered rows. This is descriptive output accounting, not a confidence interval or guarantee of model validity. Time O(n); auxiliary space O(1).

## parallel.reduce

```text
parallel.reduce(iterations: Int64, task: ParallelTask, parameters: List, reducer: String, execution: ParallelContext, seed: Int64, max_bytes: Int64, width: Int64) -> Dictionary
```

See the research methods reference for input, output and backend requirements.

## parallel.release

```text
parallel.release(execution: ParallelContext) -> Unit
```

See the research methods reference for input, output and backend requirements.

## parallel.repeat

```text
parallel.repeat(iterations: Int64, task: ParallelTask, parameters: List, execution: ParallelContext = parallel.local(), seed: Int64 = 42, max_bytes: Int64 = 67108864) -> SimulationResults
```

Repeat an eligible named fn with automatic local CPU policy, master seed 42 and 64 MiB result budget by default. Each optional named setting can be supplied independently. Scalar or numeric List outputs become bounded immutable Float64 rows; changing width or a nonfinite result fails the run. Worker failure is reported rather than returned as a complete simulation. Time O(sum T_i + n h + n c); space O(n c + p (h + W)), subject to native budgets.

```text
parallel.repeat(iterations: Int64, task: ParallelTask, parameters: List, output_shape: List, execution: ParallelContext = parallel.local(), seed: Int64 = 42, max_bytes: Int64 = 67108864, resident: Bool = false) -> OutputResults<T>
```

Repeat a checked (List, Int64, Int64, OutputRegion<T>) -> Unit task. Infer the exact numerical dtype T from its fourth parameter and allocate disjoint row-major output regions once. Tasks write their regions directly; every cell must be initialized before success. Publish immutable OutputResults<T> only after all writers complete and native output mappings are sealed read-only. Supports local CPU threads and enrolled clusters: existing sealed shared-memory OutputResults inputs are reused directly by compatible coordinator-host workers without restaging, numerical input transport or payload copies. Other FrozenArray and completed inputs are sent once per compatible host and mapped as native read-only shared memory across its worker processes, with bounded private-copy fallback. Compatible cluster workers share one native output payload per host. Coordinator-host writers commit directly without numerical output transport; other hosts stream completed mapped ranges without a serialization buffer. Preserve global iteration order and deterministic seeds. Local result reuse needs no payload copies; completed input results retain their original producer metadata and remain immutable. Existing reused storage, new shared allocations, private controls and transport copies are reported separately. Later calls reuse the owning interpreter's admitted workers and bounded immutable input cache, including remote inputs without another numerical or producer-metadata transfer. Every call starts fresh checked state and revokes all output writers before workers park. The cache is bounded to 64 entries and 64 MiB of native storage plus 1 MiB of producer metadata per worker, with least-recently-used eviction; its retention counters can overlap current-call input views. With resident:true on a cluster, each worker retains one immutable contiguous output shard and sends no numerical result to the coordinator. Later resident-input calls preserve worker affinity and global indexing without collecting or redistributing numerical payload. OutputResults.collect() explicitly gathers ordered numerical data; ordinary completed results collect by alias. Resident authoritative storage has independent 64-entry, 64 MiB native and 1 MiB metadata bounds per worker; actual managed-heap collection of the final alias queues shard release before a later admission. Session cell boundaries collect unreachable descriptors; source scope exit alone does not. Live outputs prevent idle expiry. Program return, Session reset/destruction, configuration changes, failure and cancellation reap the retained cohort and invalidate resident handles. Time O(sum T_i + n h + n c); space O(n c + p (h + W)), including coverage and region control within max_bytes and additional shared payload capacity per remote host.

## parallel.reserve

```text
parallel.reserve(execution: ParallelContext, per_worker_resources: List, lease_duration: Duration) -> ParallelContext
```

See the research methods reference for input, output and backend requirements.

## parallel.row

```text
parallel.row(result: SimulationResults, iteration: Int64) -> List
```

Copy one stored repetition row to a numeric List. Time O(c); returned space O(c) for c output columns. Mutating the List does not change SimulationResults.

## parallel.rows

```text
parallel.rows(result: SimulationResults) -> Int64
```

Return the number of completed ordered repetition rows. Time O(1); auxiliary space O(1).

## parallel.save_csv

```text
parallel.save_csv(result: SimulationResults, path: String) -> Unit
```

Save ordered numeric outputs and iteration/seed identities to a newly created private CSV file. Existing files and symlinks are never overwritten. Time O(n c), plus formatting/output bytes; bounded row formatting space O(c), excluding the retained result.

## parallel.scatter_rows

```text
parallel.scatter_rows(table: DataTable, execution: ParallelContext, columns: List, max_bytes_per_worker: Int64) -> Dictionary
```

See the research methods reference for input, output and backend requirements.

## parallel.seconds

```text
parallel.seconds(result: SimulationResults) -> Float64
```

Return executor seconds: local scheduling, copying/evaluation and row commits, or cluster initial connection/admission or process reuse, fresh call initialization, work and call cleanup. Initial coordinator snapshot, final publication, statistics and CSV export are excluded. Compare the same task, parameters, rows and seed when evaluating scaling. Time O(1); auxiliary space O(1).

## parallel.seed

```text
parallel.seed(result: SimulationResults) -> Int64
```

Read the configured master seed without rerunning a task. Use seed(iteration) for that row's derived task seed. Time O(1); auxiliary space O(1).

```text
parallel.seed(result: SimulationResults, iteration: Int64) -> Int64
```

Read the deterministic task seed derived from the retained master seed and this checked zero-based iteration. Time O(1); auxiliary space O(1).

## parallel.shard_float

```text
parallel.shard_float(bits: Int64) -> Float64
```

See the research methods reference for input, output and backend requirements.

## parallel.std

```text
parallel.std(result: SimulationResults, column: Int64 = 0, sample: Bool = false) -> Float64
```

Return population standard deviation, or sample standard deviation when sample is true (at least two rows). Time O(n); auxiliary space O(1).

## parallel.summary

```text
parallel.summary(result: SimulationResults) -> String
```

Describe ordered output shape, seed contract, local or cluster worker accounting, timing and result storage. Cluster runs also report worker starts, reuse and retained process counts; immutable-input/typed calls report input registration, cache hits/misses, bounded retained/peak cache storage, collected output payload and transport workspace. No task is rerun. Time O(b); output space O(b) for bounded summary bytes b.

## parallel.tune_repeat

```text
parallel.tune_repeat(execution: ParallelContext, task: ParallelTask, parameters: List, iterations: Int64, seed: Int64, pilot_budget: Int64) -> Dictionary
```

See the research methods reference for input, output and backend requirements.

## parallel.value

```text
parallel.value(result: SimulationResults, iteration: Int64, column: Int64) -> Float64
```

Read one stored finite output without rerunning the task. Int64 task outputs outside the admitted exact Float64 integer range fail; intentional rounding requires an explicit task conversion. Time O(1); auxiliary space O(1).

## parallel.variance

```text
parallel.variance(result: SimulationResults, column: Int64 = 0, sample: Bool = false) -> Float64
```

Return population variance when sample is false, or sample variance using n-1 when true. Sample variance requires at least two rows. Time O(n); auxiliary space O(1).

## parallel.workers

```text
parallel.workers(result: SimulationResults) -> Int64
```

Return the admitted local thread count or sum of admitted cluster CPU thread slots for this repetition run. Worker count does not report distinct logical CPUs or instantaneous CPU utilization, and does not guarantee speedup. Time O(1); auxiliary space O(1).
