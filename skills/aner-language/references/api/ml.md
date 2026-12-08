# ml in Aner 0.1.3

Check model-specific fit and predict placement. Input device and fitted model device may differ.

`import aner.ml`

[Research workflow contracts and current limits](../research-methods.md)

## ml.accuracy

```text
ml.accuracy(report: EvaluationReport) -> Float64
```

Return the fraction correctly classified in an evaluation report.

## ml.algorithm

```text
ml.algorithm(model: CentroidModel) -> String
```

Return e-means, o-means or p-means.

## ml.align_inputs

```text
ml.align_inputs(self: FeatureLedger, observations: AdaptiveFrame, columns: List) -> AdaptiveFrame
ml.align_inputs(self: ContextLinearModel, observations: AdaptiveFrame, columns: List) -> AdaptiveFrame
```

Explicitly map raw external numerical feature columns in fitted order, convert compatible declared units, and retain independent observation IDs. Extra fields are excluded; missing values and ambiguous/incompatible mappings fail. Alignment permits inference only, never fitting. For preprocessing align the first ledger, then apply every fitted stage exactly once. Time O(n p + p c); output space O(n p + N p + p).

```text
ml.align_inputs(self: FittedRidge, observations: AdaptiveFrame, columns: List) -> AdaptiveFrame
ml.align_inputs(self: FittedLogistic, observations: AdaptiveFrame, columns: List) -> AdaptiveFrame
ml.align_inputs(self: FittedHistogramBoost, observations: AdaptiveFrame, columns: List) -> AdaptiveFrame
ml.align_inputs(self: FittedKMeans, observations: AdaptiveFrame, columns: List) -> AdaptiveFrame
ml.align_inputs(self: FittedPCA, observations: AdaptiveFrame, columns: List) -> AdaptiveFrame
```

Map external raw columns explicitly into fitted feature order with compatible units. The aligned view is for inference only. Time O(n p + p c). Output space O(n p + p).

## ml.alpha0

```text
ml.alpha0(model: CentroidModel) -> Float64
```

Return the resolved initial EMA step.

## ml.batch_size

```text
ml.batch_size(model: CentroidModel) -> Int64
```

Return resolved logical batch rows.

## ml.bias

```text
ml.bias(model: FittedClassifier, layer: Int64) -> Tensor
```

Copy the trained bias of a zero-based Dense layer into a detached Tensor with shape 1 × outputs.

## ml.center

```text
ml.center(model: FittedClassifier) -> Tensor
```

Return fitted training-feature means, or zeros when standardization was disabled.

```text
ml.center(self: FeatureLedger) -> Tensor
```

Copy fitted population centers for inspection into an ordinary CPU Float64 Tensor. Time O(p); output space O(p).

```text
ml.center(self: FittedRidge) -> Tensor
ml.center(self: FittedLogistic) -> Tensor
ml.center(self: FittedKMeans) -> Tensor
ml.center(self: FittedPCA) -> Tensor
```

Copy the fitted feature centers in original feature order. Time O(p). Output space O(p).

## ml.centers

```text
ml.centers(model: KMeansModel) -> Tensor
```

Return detached k × D fitted centers in cluster-index order.

```text
ml.centers(model: CentroidModel) -> Tensor
```

Return detached k × D final centers in the fitted dtype and device.

```text
ml.centers(self: FittedKMeans) -> Tensor
```

Copy the fitted cluster centers in model coordinate space. Time O(k p). Output space O(k p).

## ml.classes

```text
ml.classes(model: DecisionTreeClassifier) -> Tensor
```

Return sorted fitted class IDs, defining the probability-column mapping.

```text
ml.classes(model: KNNClassifier) -> Tensor
```

Return sorted distinct fitted class IDs as C × 1 detached CPU Float64 values; this is the predict_proba column mapping.

## ml.classifier

```text
ml.classifier(network: NeuralNetwork, standardize: Bool, loss: String = "cross_entropy", optimizer: String = "sgd") -> ClassifierPipeline
```

Build an immutable classifier plan from a network ending in Dense. standardize fits feature scaling on training rows only. loss defaults to "cross_entropy"; "mse" averages squared softmax-probability errors against one-hot targets over rows × classes.

## ml.closing_length

```text
ml.closing_length(model: CentroidModel) -> Float64
```

Return the resolved exponential closing decay length in passes: p-means defaults to 0.5, o-means below two epochs uses 1.0, and last-pass closing reports 0.0.

## ml.closing_mode

```text
ml.closing_mode(model: CentroidModel) -> String
```

Return recency_weighted for p-means and o-means below two epochs, or last_pass for e-means and longer o-means runs.

## ml.cluster_sizes

```text
ml.cluster_sizes(model: CentroidModel) -> Tensor
```

Return CPU Float64 k × 1 exact final training assignment counts, including empty centers; computed from retained labels in O(N+k) time.

## ml.coarse_cells

```text
ml.coarse_cells(model: CentroidModel) -> Int64
```

Return o-means or p-means coarse-cell count, or zero for e-means.

## ml.coefficients

```text
ml.coefficients(self: FittedRidge) -> Tensor
ml.coefficients(self: FittedLogistic) -> Tensor
```

Copy fitted feature coefficients in model coordinate order. Time O(p). Output space O(p).

## ml.components

```text
ml.components(self: FittedPCA) -> Tensor
```

Copy the fitted PCA components as rows in descending variance order. Time O(k p). Output space O(k p).

## ml.converged

```text
ml.converged(model: KMeansModel) -> Bool
```

Return true when assignments were unchanged or largest absolute Euclidean center movement was <=tolerance; false when only the iteration cap stopped fitting.

```text
ml.converged(self: FittedLogistic) -> Bool
ml.converged(self: FittedKMeans) -> Bool
```

Read whether a native convergence condition was reached within the iteration budget. Time O(1). Output space O(1).

## ml.cross_validate

```text
ml.cross_validate(self: RidgePlan, training: AdaptiveFrame, folds: Int64, seed: Int64) -> List
ml.cross_validate(self: RidgePlan, training: AdaptiveFrame, folds: Int64, seed: Int64, max_bytes: Int64) -> List
```

Score whole-group held-out folds with fresh preprocessing per fold. Returns one root mean square error score per fold. Time O(f) fits and held-out scores for f folds. Workspace O(n + p²) plus O(n) fold metadata.

```text
ml.cross_validate(self: LogisticPlan, training: AdaptiveFrame, folds: Int64, seed: Int64, max_bytes: Int64 = 67108864, workers: Int64 = 0) -> List
```

Score whole-group held-out folds with fresh preprocessing per fold. Returns one mean binary log loss score per fold. Time O(f) fits and held-out scores for f folds. Workspace O(n + p²) with optional O(n p) input caching plus O(n) fold metadata.

```text
ml.cross_validate(self: HistogramBoostPlan, training: AdaptiveFrame, folds: Int64, seed: Int64, max_bytes: Int64 = 67108864, workers: Int64 = 0) -> List
```

Score whole-group held-out folds with fresh preprocessing per fold. Returns one mean squared error or binary log loss, according to the objective score per fold. Time O(f) fits and held-out scores for f folds. Workspace O(n p + l p b + i l) plus O(n) fold metadata.

```text
ml.cross_validate(self: KMeansPlan, training: AdaptiveFrame, folds: Int64, seed: Int64, max_bytes: Int64 = 67108864, workers: Int64 = 0) -> List
```

Score whole-group held-out folds with fresh preprocessing per fold. Returns one mean squared distance to the nearest center score per fold. Time O(f) fits and held-out scores for f folds. Workspace O(n + k p) plus bounded worker scratch plus O(n) fold metadata.

```text
ml.cross_validate(self: PCAPlan, training: AdaptiveFrame, folds: Int64, seed: Int64, max_bytes: Int64 = 67108864, workers: Int64 = 0) -> List
```

Score whole-group held-out folds with fresh preprocessing per fold. Returns one mean squared reconstruction distance in the fitted feature space score per fold. Time O(f) fits and held-out scores for f folds. Workspace O(n + p²) with optional O(n p) input caching plus O(n) fold metadata.

## ml.depth

```text
ml.depth(model: DecisionTreeClassifier) -> Int64
```

Return maximum fitted edge depth; a root-only tree has depth zero.

## ml.device

```text
ml.device(model: CentroidModel) -> String
```

Return the fitted native device.

## ml.dropout_seed

```text
ml.dropout_seed(pipeline: ClassifierPipeline, seed: Int64) -> ClassifierPipeline
```

Return an immutable plan with an explicit dropout seed for both full-batch and mini-batch fitting. Streams advance by cumulative training update and layer. Omission automatically seeds a fresh active-dropout fit and records its seed. Warm starts restore the saved seed and counter; a conflicting seed fails.

## ml.dtype

```text
ml.dtype(model: CentroidModel) -> String
```

Return the fitted numerical dtype: Float32 or Float64.

## ml.emeans_restarts

```text
ml.emeans_restarts(features: Tensor, clusters: Int64, epochs: Float64, seeds: List, execution: ParallelContext, max_bytes_per_worker: Int64) -> Dictionary
```

See the research methods reference for input, output and backend requirements.

## ml.epochs

```text
ml.epochs(model: CentroidModel) -> Float64
```

Return the requested pass budget.

## ml.evaluate

```text
ml.evaluate(model: FittedClassifier, testing: Dataset) -> EvaluationReport
```

Evaluate a fitted classifier on a testing dataset using its fitted preprocessing and selected loss.

```text
ml.evaluate(self: FittedRidge, held_out: AdaptiveFrame) -> Float64
```

Evaluate only an admitted held-out view. Returns root mean square error. Time O(n p). Workspace O(n) or less, plus O(p) feature scratch.

```text
ml.evaluate(self: FittedLogistic, held_out: AdaptiveFrame) -> Float64
```

Evaluate only an admitted held-out view. Returns mean binary log loss. Time O(n p). Workspace O(n) or less, plus O(p) feature scratch.

```text
ml.evaluate(self: FittedHistogramBoost, held_out: AdaptiveFrame) -> Float64
```

Evaluate only an admitted held-out view. Returns mean squared error or binary log loss, according to the objective. Time O(n i l). Workspace O(n) or less, plus O(p) feature scratch.

```text
ml.evaluate(self: FittedKMeans, held_out: AdaptiveFrame) -> Float64
```

Evaluate only an admitted held-out view. Returns mean squared distance to the nearest center. Time O(n k p). Workspace O(n) or less, plus O(p) feature scratch.

```text
ml.evaluate(self: FittedPCA, held_out: AdaptiveFrame) -> Float64
```

Evaluate only an admitted held-out view. Returns mean squared reconstruction distance in the fitted feature space. Time O(n p k). Workspace O(n) or less, plus O(p) feature scratch.

## ml.explain

```text
ml.explain(self: FeatureLedger) -> String
ml.explain(self: ContextLinearModel) -> String
ml.explain(self: ContextPrediction) -> String
```

Describe retained native contracts, actual supported storage/backend, roles or source accounting without running a model or reconstructing lost context. Time O(n + p + h) worst case for descriptor traversal; output space O(n + p + h) bounded by native limits.

## ml.explained_variance

```text
ml.explained_variance(self: FittedPCA) -> Tensor
```

Copy the fitted variance for each retained principal component. Time O(k). Output space O(k).

## ml.explained_variance_ratio

```text
ml.explained_variance_ratio(self: FittedPCA) -> Tensor
```

Copy the fraction of training variance explained by each retained component. Time O(k). Output space O(k).

## ml.export_tree

```text
ml.export_tree(model: DecisionTreeClassifier, path: String) -> Unit
```

Write a text, DOT or SVG visualization of the fitted tree to a .txt, .dot or .svg destination.

## ml.features

```text
ml.features(model: CentroidModel) -> Int64
```

Return the fitted feature count.

## ml.fit

```text
ml.fit(pipeline: ClassifierPipeline, training: Dataset, epochs: Int64, rate: Float64, progress: Bool = false) -> FittedClassifier
```

Train with full-batch SGD or Adam, one update per epoch, on the explicitly selected device. The plan resolves requested device and preserve/adapt/fast precision policy before training; CPU and CUDA support Float64/Float32, Metal/MPS Float32. Features, targets, parameters, gradients and Adam moments use the resolved precision after CPU Float64 preprocessing. Returns an immutable fitted model; scaling uses training rows only. For e epochs, b rows, parameter count p and activations a: numerical time O(e b p + e p), working space O(b a + p), plus reachable graph validation per stage. Adam adds two O(p) resident moment buffers. Optional progress records actual dtype/device/backend and at most 64 measurements; fixed-horizon ETA begins after five epochs. Notebook output appears after the cell finishes.

```text
ml.fit(pipeline: ClassifierPipeline, training: Dataset, config: TrainingConfig, progress: Bool = false) -> FittedClassifier
```

Fit fixed-epoch mini-batches with resolved precision/device and keyed optimizer state. Training roles and disjoint validation/groups are required; normalization fits training only. Validation evaluation occurs after epochs, with bounded progress/ETA observations. Source remains compact; working tensors are per batch. Time O(e×n×p+e×ceil(n/b)×p), working space O(b×activations+p), plus graph validation and validation passes.

```text
ml.fit(pipeline: ClassifierPipeline, training: Dataset, config: TrainingConfig, execution: ParallelContext, progress: Bool = false) -> FittedClassifier
```

Fit eligible Dense models on an explicit strict local neural placement or configured neural replica context. Frozen global mini-batches split by positive relative replica weights; Float64 host reduction produces one canonical CPU update in the selected dtype. Canonical parameters and optimizer state also use that dtype. Training roles, disjoint validation/groups and training-only normalization remain audited. No model-memory pooling or promised speedup. With e epochs, n rows, p parameters, batch b, activation width a and r replicas: numerical work O(e n p), coordinator reduction work O(e ceil(n/b) r p), working space O(r p + b a + b d), plus input staging, source/schedule storage, validation and evaluation. Optional progress observes the same updates.

```text
ml.fit(self: RidgePlan, training: AdaptiveFrame) -> FittedRidge
ml.fit(self: RidgePlan, training: AdaptiveFrame, max_bytes: Int64) -> FittedRidge
```

Fit an immutable model on an authorized training view and enforce the managed workspace budget. Time O(n p²). Managed workspace O(n + p²).

```text
ml.fit(self: LogisticPlan, training: AdaptiveFrame, max_bytes: Int64 = 67108864, workers: Int64 = 0) -> FittedLogistic
```

Fit an immutable model on an authorized training view and enforce the managed workspace budget. Time O(i (n p² + p³)). Managed workspace O(n + p²) with optional O(n p) input caching.

```text
ml.fit(self: HistogramBoostPlan, training: AdaptiveFrame, max_bytes: Int64 = 67108864, workers: Int64 = 0) -> FittedHistogramBoost
```

Fit an immutable model on an authorized training view and enforce the managed workspace budget. Time O(n p log(n) + i l p (n + b)). Managed workspace O(n p + l p b + i l).

```text
ml.fit(self: KMeansPlan, training: AdaptiveFrame, max_bytes: Int64 = 67108864, workers: Int64 = 0) -> FittedKMeans
```

Fit an immutable model on an authorized training view and enforce the managed workspace budget. Time O(r (i + 1) n k p). Managed workspace O(n + k p) plus bounded worker scratch.

```text
ml.fit(self: PCAPlan, training: AdaptiveFrame, max_bytes: Int64 = 67108864, workers: Int64 = 0) -> FittedPCA
```

Fit an immutable model on an authorized training view and enforce the managed workspace budget. Time O(n p² + s p³). Managed workspace O(n + p²) with optional O(n p) input caching.

## ml.fit_emeans

```text
ml.fit_emeans(features: Tensor, clusters: Int64, epochs: Float64, seed: Int64, batch_size: Int64 = 0, alpha0: Float64 = 0.0, max_workspace_bytes: Int64 = 268435456, unused_threshold: Float64 = -1.0) -> CentroidModel
ml.fit_emeans(features: Tensor, clusters: Int64, epochs: Float64, seed: Int64, execution: ParallelContext, batch_size: Int64 = 0, alpha0: Float64 = 0.0, max_workspace_bytes: Int64 = 268435456, unused_threshold: Float64 = -1.0) -> CentroidModel
```

Fit native e-means using exhaustive batch assignment, occupancy-weighted EMA and closing statistics. Final labels and inertia use an additional exhaustive assignment to the returned centers. Requires import aner.ml.

## ml.fit_exploratory_standardizer

```text
ml.fit_exploratory_standardizer(data: AdaptiveFrame) -> FeatureLedger
```

Fit unsplit exploratory statistics and retain every influencing row; later splitting cannot authorize those influences for strict training. Time O(n p + n log n + H); retained fitted space O(p + h), peak workspace O(n p + n + p + h).

## ml.fit_imputer

```text
ml.fit_imputer(training: AdaptiveFrame, columns: List, strategy: String) -> FeatureLedger
```

See the research methods reference for input, output and backend requirements.

## ml.fit_kmeans

```text
ml.fit_kmeans(features: Tensor, clusters: Int64, max_iterations: Int64, tolerance: Float64, seed: Int64, max_workspace_bytes: Int64 = 67108864) -> KMeansModel
ml.fit_kmeans(features: Tensor, clusters: Int64, max_iterations: Int64, tolerance: Float64, seed: Int64, execution: ParallelContext, max_workspace_bytes: Int64 = 67108864) -> KMeansModel
```

Fit one seeded Lloyd K-means run. Distinct fitting row indices initialize centers; empty clusters keep the previous center. Exact Float64 centroid sums are divided by cluster size with one final rounding. Existing calls remain serial; explicit local execution uses independent row/centroid tasks with deterministic exact reductions. No K-means++ or automatic restarts.

## ml.fit_knn

```text
ml.fit_knn(features: Tensor, labels: Tensor, k: Int64, weights: String = "uniform") -> KNNClassifier
```

Fit an exact Euclidean KNN classifier with uniform (default) or distance-weighted voting, native CPU computation and detached Float64 fitting copies. No optimizer, automatic scaling or seed knob is involved; fitting preserves row order for exact distance ties. Weighting is immutable model state.

## ml.fit_linear

```text
ml.fit_linear(training: ContextBatch) -> ContextLinearModel
```

Fit native CPU Float64 intercept least squares with checked two-pass QR and exact fit authorization; deficient rank fails without hidden regularization. The resolved execution profile must be CPU Float64; conflicting GPU/Float32 requests raise R3501 E_BACKEND_UNSUPPORTED. Time O(n p squared + n log n + H); solver workspace O(n p + p squared + n + h).

## ml.fit_omeans

```text
ml.fit_omeans(features: Tensor, clusters: Int64, epochs: Float64, seed: Int64, batch_size: Int64 = 0, alpha0: Float64 = 0.0, max_workspace_bytes: Int64 = 268435456, unused_threshold: Float64 = -1.0, coarse_cells: Int64 = 0, probes: Int64 = 0) -> CentroidModel
ml.fit_omeans(features: Tensor, clusters: Int64, epochs: Float64, seed: Int64, execution: ParallelContext, batch_size: Int64 = 0, alpha0: Float64 = 0.0, max_workspace_bytes: Int64 = 268435456, unused_threshold: Float64 = -1.0, coarse_cells: Int64 = 0, probes: Int64 = 0) -> CentroidModel
```

Fit native o-means using multi-probe coarse-cell assignment, occupancy-weighted EMA and closing statistics. Final labels and inertia use an additional exhaustive assignment to the returned centers. Requires import aner.ml.

## ml.fit_pmeans

```text
ml.fit_pmeans(features: Tensor, clusters: Int64, epochs: Float64, seed: Int64, batch_size: Int64 = 0, alpha0: Float64 = 0.0, max_workspace_bytes: Int64 = 268435456, unused_threshold: Float64 = -1.0, coarse_cells: Int64 = 0, probes: Int64 = 0, closing_length: Float64 = 0.0) -> CentroidModel
ml.fit_pmeans(features: Tensor, clusters: Int64, epochs: Float64, seed: Int64, execution: ParallelContext, batch_size: Int64 = 0, alpha0: Float64 = 0.0, max_workspace_bytes: Int64 = 268435456, unused_threshold: Float64 = -1.0, coarse_cells: Int64 = 0, probes: Int64 = 0, closing_length: Float64 = 0.0) -> CentroidModel
```

Fit native p-means using multi-probe coarse-cell assignment and recency-weighted closing at every budget, occupancy-weighted EMA and closing statistics. Final labels and inertia use an additional exhaustive assignment to the returned centers. Requires import aner.ml.

## ml.fit_standardizer

```text
ml.fit_standardizer(training: AdaptiveFrame) -> FeatureLedger
```

Fit population ddof=0 statistics only on the authorized training observations and transitive fit sources. Targets and identity/group roles are excluded; constant scale is one. Time O(n p + n log n + H); retained fitted space O(p + h), peak workspace O(n p + n + p + h).

## ml.fit_tree

```text
ml.fit_tree(features: Tensor, labels: Tensor, criterion: String = "gini", max_depth: Int64 = 8, min_samples_split: Int64 = 2, min_samples_leaf: Int64 = 1) -> DecisionTreeClassifier
```

Fit an immutable CPU classification tree with numeric binary splits. Only strictly positive-gain splits grow; majority ties choose the smallest class ID.

## ml.histogram_boosting

```text
ml.histogram_boosting(objective: String = "squared_error", iterations: Int64 = 100, learning_rate: Float64 = 0.1, max_leaves: Int64 = 31, min_leaf: Int64 = 20, max_bins: Int64 = 255, l2: Float64 = 0.0) -> HistogramBoostPlan
```

Create a CPU Float64 histogram gradient boosting plan for squared error or binary log loss. Time O(1). Additional space O(1).

## ml.inertia

```text
ml.inertia(model: KMeansModel) -> Float64
```

Return the once-rounded exact sum of squared checked Float64 Euclidean distances to final assigned centers. The distances themselves are rounded hypot results. It depends on feature scale and k, and does not alone select a useful model.

```text
ml.inertia(model: CentroidModel) -> Float64
```

Return the sum of final squared assignment distances; divide by N for MSE.

```text
ml.inertia(self: FittedKMeans) -> Float64
```

Read the fitted sum of squared distances to assigned centers. Time O(1). Output space O(1).

## ml.initial_loss

```text
ml.initial_loss(model: FittedClassifier) -> Float64
```

Return the training loss before the first optimizer update, using the classifier loss policy.

## ml.intercept

```text
ml.intercept(self: FittedRidge) -> Float64
ml.intercept(self: FittedLogistic) -> Float64
```

Read the fitted intercept in the model coordinate space. Time O(1). Output space O(1).

## ml.iterations

```text
ml.iterations(model: KMeansModel) -> Int64
```

Return completed Lloyd updates, including a final update that met the convergence criterion.

```text
ml.iterations(self: FittedLogistic) -> Int64
ml.iterations(self: FittedHistogramBoost) -> Int64
ml.iterations(self: FittedKMeans) -> Int64
```

Read the number of updates completed by the fit. Time O(1). Output space O(1).

## ml.kmeans

```text
ml.kmeans(clusters: Int64 = 8, init: String = "kmeans++", n_init: Int64 = 1, max_iterations: Int64 = 300, tolerance: Float64 = 1e-4, seed: Int64 = 0, standardize: Bool = true) -> KMeansPlan
```

Create a CPU Float64 Lloyd K-means plan with seeded restarts, optional standardization and a center-movement tolerance. Time O(1). Additional space O(1).

## ml.labels

```text
ml.labels(model: KMeansModel) -> Tensor
```

Return detached N × 1 assignments for fitted rows, recomputed against the returned final centers.

```text
ml.labels(model: CentroidModel) -> Tensor
```

Return detached N × 1 final exhaustive nearest-center IDs in original input order.

## ml.load_classifier

```text
ml.load_classifier(path: String) -> FittedClassifier
```

Load a validated versioned classifier checkpoint with its architecture, finite trained weights, preprocessing and class schema. Prediction and warm_start use the restored immutable model. Current checkpoints retain Adam moments and update count; version-1 checkpoints restore SGD.

## ml.load_histogram_boosting

```text
ml.load_histogram_boosting(path: String, training_anchor: AdaptiveFrame, max_bytes: Int64 = 67108864, workers: Int64 = 0) -> FittedHistogramBoost
```

Verify the artifact by refitting its matching trusted training view using the recorded solver or settings. Time O(n p log(n) + i l p (n + b)) plus O(b) to read the artifact. Workspace O(n p + l p b + i l) plus O(b) for b serialized bytes.

## ml.load_kmeans

```text
ml.load_kmeans(path: String, training_anchor: AdaptiveFrame, max_bytes: Int64 = 67108864, workers: Int64 = 0) -> FittedKMeans
```

Verify the artifact by refitting its matching trusted training view using the recorded solver or settings. Time O(r (i + 1) n k p) plus O(b) to read the artifact. Workspace O(n + k p) plus bounded worker scratch plus O(b) for b serialized bytes.

## ml.load_linear

```text
ml.load_linear(path: String, training_anchor: ContextBatch) -> ContextLinearModel
```

Validate a bounded regression artifact against a live trusted contextual training batch and recomputed QR fit. The resolved execution profile must be CPU Float64; conflicting GPU/Float32 requests raise R3501 E_BACKEND_UNSUPPORTED. Time O(b + n p squared + n log n + H); additional space O(b + n p + p squared + h).

## ml.load_logistic

```text
ml.load_logistic(path: String, training_anchor: AdaptiveFrame, max_bytes: Int64 = 67108864, workers: Int64 = 0) -> FittedLogistic
```

Verify the artifact by refitting its matching trusted training view using the recorded solver or settings. Time O(i (n p² + p³)) plus O(b) to read the artifact. Workspace O(n + p²) with optional O(n p) input caching plus O(b) for b serialized bytes.

## ml.load_pca

```text
ml.load_pca(path: String, training_anchor: AdaptiveFrame, max_bytes: Int64 = 67108864, workers: Int64 = 0) -> FittedPCA
```

Verify the artifact by refitting its matching trusted training view using the recorded solver or settings. Time O(n p² + s p³) plus O(b) to read the artifact. Workspace O(n + p²) with optional O(n p) input caching plus O(b) for b serialized bytes.

## ml.load_ridge

```text
ml.load_ridge(path: String, training_anchor: AdaptiveFrame) -> FittedRidge
ml.load_ridge(path: String, training_anchor: AdaptiveFrame, max_bytes: Int64) -> FittedRidge
```

Verify the artifact by refitting its matching trusted training view using the recorded solver or settings. Time O(n p²) plus O(b) to read the artifact. Workspace O(n + p²) plus O(b) for b serialized bytes.

## ml.load_standardizer

```text
ml.load_standardizer(path: String, training_anchor: AdaptiveFrame) -> FeatureLedger
```

Validate a bounded artifact against a live trusted training anchor and recomputed parameters; bytes or display IDs never grant a fit scope. Time O(b + n p + n log n + H); additional space O(b + n p + n + p + h).

## ml.logistic

```text
ml.logistic(alpha: Float64 = 1.0, standardize: Bool = true, max_iterations: Int64 = 100, tolerance: Float64 = 1e-8) -> LogisticPlan
```

Create a CPU Float64 binary logistic plan with L2 regularization and a gradient-based convergence tolerance. Time O(1). Additional space O(1).

## ml.loss

```text
ml.loss(report: EvaluationReport) -> Float64
```

Return the evaluation loss chosen by ml.classifier: cross-entropy averaged over rows, or MSE between softmax probabilities and one-hot targets averaged over rows × classes.

## ml.minibatch_kmeans

```text
ml.minibatch_kmeans(clusters: Int64 = 8, batch_size: Int64 = 1024, max_iterations: Int64 = 100, n_init: Int64 = 1, seed: Int64 = 0, standardize: Bool = true) -> KMeansPlan
```

Create a CPU Float64 mini-batch K-means plan with seeded restarts and an explicit mini-batch size. Time O(1). Additional space O(1).

## ml.neighbor_distances

```text
ml.neighbor_distances(model: KNNClassifier, input: Tensor, max_workspace_bytes: Int64 = 67108864) -> Tensor
ml.neighbor_distances(model: KNNClassifier, input: Tensor, execution: ParallelContext, max_workspace_bytes: Int64 = 67108864) -> Tensor
```

Return Q × k Euclidean distances, not squared distances, in the same order as neighbor_indices(). Training queries may include themselves.

## ml.neighbor_indices

```text
ml.neighbor_indices(model: KNNClassifier, input: Tensor, max_workspace_bytes: Int64 = 67108864) -> Tensor
ml.neighbor_indices(model: KNNClassifier, input: Tensor, execution: ParallelContext, max_workspace_bytes: Int64 = 67108864) -> Tensor
```

Return Q × k nearest-first zero-based fitted-matrix row indices. Equal distances use fitted-row order; map through saved dataset.row_ids yourself for source identities.

## ml.node_count

```text
ml.node_count(model: DecisionTreeClassifier) -> Int64
```

Return total internal nodes plus leaves in the fitted tree.

## ml.observed_counts

```text
ml.observed_counts(self: FeatureLedger) -> List
```

See the research methods reference for input, output and backend requirements.

## ml.on

```text
ml.on(pipeline: ClassifierPipeline, device: String) -> ClassifierPipeline
```

Return an immutable classifier plan changing requested device while retaining its requested precision and preserve/adapt/fast policy. auto resolves available CUDA, then Metal/MPS, then CPU. An unavailable explicitly requested accelerator fails. Preserve on MPS with Float64 uses reported CPU Float64 fallback; adapt permits MPS Float32. Time O(1) after bounded device initialization; descriptor space O(1).

```text
ml.on(pipeline: ClassifierPipeline, device: String, precision: String, policy: String) -> ClassifierPipeline
```

Return an immutable classifier plan with explicit device, requested Float64/Float32 precision and preserve/adapt/fast policy. Preserve keeps precision; adapt lowers only when the selected backend cannot support it; fast intentionally uses Float32, with no speed guarantee. Resolve before training; summaries/checkpoints record requested and effective configuration. Parameters, gradients and Adam moments use effective precision. Time O(1) after bounded initialization; descriptor space O(1).

## ml.pca

```text
ml.pca(components: Int64, standardize: Bool = false) -> PCAPlan
```

Create a CPU Float64 PCA plan with a required component count and optional feature standardization. Time O(1). Additional space O(1).

## ml.predict

```text
ml.predict(model: FittedClassifier, input: Dataset) -> Tensor
```

Predict class labels or cluster IDs for each input row as an N × 1 tensor.

```text
ml.predict(model: DecisionTreeClassifier, input: Tensor) -> Tensor
```

Predict each query row's class ID by traversing the fitted tree.

```text
ml.predict(model: KNNClassifier, input: Tensor, max_workspace_bytes: Int64 = 67108864) -> Tensor
ml.predict(model: KNNClassifier, input: Tensor, execution: ParallelContext, max_workspace_bytes: Int64 = 67108864) -> Tensor
```

Return Q × 1 original fitted class IDs using the fitted voting policy. Exact computed-score ties choose the smallest class ID; probability-column indices need not equal class IDs. Existing calls stay serial; explicit local execution uses native query parallelism.

```text
ml.predict(model: KMeansModel, input: Tensor, max_workspace_bytes: Int64 = 67108864) -> Tensor
ml.predict(model: KMeansModel, input: Tensor, execution: ParallelContext, max_workspace_bytes: Int64 = 67108864) -> Tensor
```

Return Q × 1 nearest-center indices 0..k−1; distance ties choose the lowest cluster index. Existing calls remain serial; explicit local execution uses independent query rows. Cluster IDs are not class predictions.

```text
ml.predict(model: CentroidModel, input: Tensor, max_workspace_bytes: Int64 = 268435456) -> Tensor
ml.predict(model: CentroidModel, input: Tensor, execution: ParallelContext, max_workspace_bytes: Int64 = 268435456) -> Tensor
```

Return Q × 1 final nearest-center IDs using exhaustive native search. Exact distance ties choose the lowest center ID. Does not update the model.

```text
ml.predict(self: FittedRidge, observations: AdaptiveFrame) -> ContextPrediction
ml.predict(self: FittedLogistic, observations: AdaptiveFrame) -> ContextPrediction
```

Predict from compatible observations and retain their row identities. Time O(n p). Output space O(n).

```text
ml.predict(self: FittedHistogramBoost, observations: AdaptiveFrame) -> ContextPrediction
```

Predict from compatible observations and retain their row identities. Time O(n i l). Output space O(n).

```text
ml.predict(self: FittedKMeans, observations: AdaptiveFrame) -> ContextPrediction
```

Predict from compatible observations and retain their row identities. Time O(n k p). Output space O(n).

```text
ml.predict(self: ContextLinearModel, samples: ContextBatch) -> ContextPrediction
```

Validate ordered feature meaning and exact experiment compatibility, then require the exact ordered preprocessing chain used by training and predict while retaining observation identity and target units. Raw, extra or differently ordered processing fails before output. Independent unlabeled observations require explicit align_inputs against the raw model or first fitted ledger; prediction retains external IDs and the fitted target unit. Missing targets are never fabricated. The resolved execution profile must be CPU Float64; conflicting GPU/Float32 requests raise R3501 E_BACKEND_UNSUPPORTED. Time O(n p + h); output space O(n + h).

```text
ml.predict(model: FittedClassifier, input: Tensor) -> Tensor
```

Score rows with a fitted classifier and the fitted feature order. Return class predictions.

## ml.predict_proba

```text
ml.predict_proba(model: DecisionTreeClassifier, input: Tensor) -> Tensor
```

Return leaf class frequencies; probability columns follow sorted ml.classes(model). Frequencies are not calibrated confidence estimates.

```text
ml.predict_proba(model: KNNClassifier, input: Tensor, max_workspace_bytes: Int64 = 67108864) -> Tensor
ml.predict_proba(model: KNNClassifier, input: Tensor, execution: ParallelContext, max_workspace_bytes: Int64 = 67108864) -> Tensor
```

Return Q × C normalized uniform or inverse-distance vote fractions; columns follow sorted classes(). Scaled compensated weighting avoids reciprocal overflow. These fractions are not calibrated-probability guarantees.

```text
ml.predict_proba(self: FittedLogistic, observations: AdaptiveFrame) -> ContextPrediction
```

Return binary class-one probabilities with row identity retained. Histogram boosting requires the binary objective. Time O(n p). Output space O(n).

```text
ml.predict_proba(self: FittedHistogramBoost, observations: AdaptiveFrame) -> ContextPrediction
```

Return binary class-one probabilities with row identity retained. Histogram boosting requires the binary objective. Time O(n i l). Output space O(n).

## ml.predict_sharded

```text
ml.predict_sharded(model: FittedClassifier, shards: Dictionary, execution: ParallelContext, batch_rows: Int64) -> Dictionary
```

See the research methods reference for input, output and backend requirements.

## ml.probabilities

```text
ml.probabilities(model: FittedClassifier, input: Dataset) -> Tensor
```

Return per-class softmax probabilities for a fitted neural classifier on a dataset.

```text
ml.probabilities(model: FittedClassifier, input: Tensor) -> Tensor
```

Score rows with a fitted classifier and the fitted feature order. Return probabilities in the fitted class order.

## ml.probes

```text
ml.probes(model: CentroidModel) -> Int64
```

Return o-means or p-means cells probed per row, or zero for e-means.

## ml.recipe

```text
ml.recipe(model: CentroidModel) -> String
```

Return the versioned empirical recipe identity.

## ml.revivals

```text
ml.revivals(model: CentroidModel) -> Int64
```

Return the number of revived low-mass centers.

## ml.ridge

```text
ml.ridge() -> RidgePlan
ml.ridge(alpha: Float64) -> RidgePlan
ml.ridge(standardize: Bool) -> RidgePlan
ml.ridge(alpha: Float64, standardize: Bool) -> RidgePlan
```

Create a CPU Float64 ridge regression plan with an unpenalized intercept and optional training-only standardization. Time O(1). Additional space O(1).

## ml.rmse

```text
ml.rmse(self: ContextPrediction, targets: ContextBatch) -> Float64
```

Compute numerical RMSE only for exactly aligned prediction/target observations and matching target meaning. Time O(n + h); auxiliary space O(1) after retained-context validation.

## ml.row_id

```text
ml.row_id(self: ContextPrediction, index: Int64) -> Int64
```

Inspect the stated native value without granting a new scientific or fitting contract. Bounds and stored type are checked. Time O(1), plus scalar device synchronization when applicable; output and auxiliary space O(1).

## ml.row_ids

```text
ml.row_ids(report: EvaluationReport) -> Tensor
```

Return the exact source-row IDs and order used for evaluation.

```text
ml.row_ids(self: ContextPrediction) -> List
```

Copy exact Int64 observation IDs in their current order into a managed List; large exports must use row_id(index). Time O(n); output space O(n), subject to managed value-slot limits.

## ml.rows

```text
ml.rows(report: EvaluationReport) -> Int64
```

Return the evaluated row count.

## ml.samples_seen

```text
ml.samples_seen(model: CentroidModel) -> Int64
```

Return rows processed by training, including repeated epochs.

## ml.save

```text
ml.save(model: FittedClassifier, path: String) -> Unit
```

Save a bounded versioned finite classifier checkpoint to a new file. An existing path is not overwritten; preprocessing, class schema, architecture, trained parameters, and Adam moments/update count are retained.

```text
ml.save(self: FittedRidge, path: String) -> Unit
ml.save(self: FittedLogistic, path: String) -> Unit
ml.save(self: FittedHistogramBoost, path: String) -> Unit
ml.save(self: FittedKMeans, path: String) -> Unit
ml.save(self: FittedPCA, path: String) -> Unit
```

Save a bounded versioned artifact exclusively to a new path. Time O(b) for b serialized bytes. Temporary space O(b).

```text
ml.save(self: FeatureLedger, path: String) -> Unit
ml.save(self: ContextLinearModel, path: String) -> Unit
```

Exclusively create a bounded versioned fitted artifact with integrity validation; existing files are not overwritten. Time O(b) for serialized bytes; temporary space O(b), capped at 1 MiB.

## ml.scale

```text
ml.scale(model: FittedClassifier) -> Tensor
```

Return fitted training-feature scales, or ones when standardization was disabled.

```text
ml.scale(self: FeatureLedger) -> Tensor
```

Copy fitted population scales for inspection into an ordinary CPU Float64 Tensor; constant features use one. Time O(p); output space O(p).

```text
ml.scale(self: FittedRidge) -> Tensor
ml.scale(self: FittedLogistic) -> Tensor
ml.scale(self: FittedKMeans) -> Tensor
ml.scale(self: FittedPCA) -> Tensor
```

Copy the fitted feature scales in original feature order. Time O(p). Output space O(p).

## ml.score

```text
ml.score(model: CentroidModel, input: Tensor, max_workspace_bytes: Int64 = 268435456) -> Float64
ml.score(model: CentroidModel, input: Tensor, execution: ParallelContext, max_workspace_bytes: Int64 = 268435456) -> Float64
```

Return nonnegative SSE against final centers using exhaustive native search and a compensated Float64 sum of backend-rounded distances; divide by Q for MSE. Does not update the model.

## ml.seed

```text
ml.seed(model: CentroidModel) -> Int64
```

Return the supplied signed initialization/shuffle seed.

## ml.select_best

```text
ml.select_best(config: TrainingConfig, enabled: Bool) -> TrainingConfig
```

Choose whether fixed-budget training returns the best validation snapshot. Selection uses validation, never official test; checkpoints record selection and optimizer/schedule continuation. O(1) configuration, additional O(p) selected parameter/state snapshot during fitting.

## ml.squared_distances

```text
ml.squared_distances(model: CentroidModel, input: Tensor, max_workspace_bytes: Int64 = 268435456) -> Tensor
ml.squared_distances(model: CentroidModel, input: Tensor, execution: ParallelContext, max_workspace_bytes: Int64 = 268435456) -> Tensor
```

Return CPU Float64 Q × 1 exhaustive nearest-center squared distances, retaining the fitted backend/dtype rounding. No Q × k distance matrix is materialized. Does not update the model.

## ml.summary

```text
ml.summary(value: NeuralNetwork) -> String
```

Describe the declared layer topology, seed and initialization; no training occurs.

```text
ml.summary(value: ClassifierPipeline) -> String
```

Describe the classifier topology, initialization, loss, optimizer and preprocessing policy before training.

```text
ml.summary(value: FittedClassifier) -> String
ml.summary(value: EvaluationReport) -> String
```

Return a readable summary of a fitted classifier or evaluation report.

```text
ml.summary(value: TrainingConfig) -> String
```

Describe fixed epochs, mini-batch size, seed, rate and validation/model-selection policy. Bounded descriptor output.

```text
ml.summary(value: CentroidModel) -> String
```

Describe algorithm, recipe, execution and measured counters.

```text
ml.summary(self: FeatureLedger) -> String
ml.summary(self: ContextLinearModel) -> String
ml.summary(self: ContextPrediction) -> String
```

Describe retained native contracts, actual supported storage/backend, roles or source accounting without running a model or reconstructing lost context. Time O(n + p + h) worst case for descriptor traversal; output space O(n + p + h) bounded by native limits.

```text
ml.summary(self: RidgePlan) -> String
ml.summary(self: FittedRidge) -> String
ml.summary(self: LogisticPlan) -> String
ml.summary(self: FittedLogistic) -> String
ml.summary(self: HistogramBoostPlan) -> String
ml.summary(self: FittedHistogramBoost) -> String
ml.summary(self: KMeansPlan) -> String
ml.summary(self: FittedKMeans) -> String
ml.summary(self: PCAPlan) -> String
ml.summary(self: FittedPCA) -> String
```

Describe fitted settings or immutable plan settings and numerical provenance without fitting or scoring. Time O(1) plus formatting bounded metadata. Output space O(1) plus that metadata.

## ml.training

```text
ml.training(epochs: Int64, batch: Int64, rate: Float64, seed: Int64) -> TrainingConfig
```

Build immutable fixed-epoch mini-batch settings. Epoch schedule seed is seed+completedEpoch; fit uses exactly the Dataset.batches ordering. Source row order, dtype/device, seed, batch size and optimizer state must match for exact continuation. Construction O(1); training O(e×n×p+e×ceil(n/b)×p), numerical memory O(b×activations+p), plus graph validation.

## ml.training_accuracy

```text
ml.training_accuracy(model: FittedClassifier) -> Float64
```

Return the final training classification accuracy.

## ml.training_loss

```text
ml.training_loss(model: FittedClassifier) -> Float64
```

Return the final training loss using the classifier loss policy: row-mean cross-entropy or softmax-probability MSE averaged over rows × classes.

## ml.training_row_ids

```text
ml.training_row_ids(model: FittedClassifier) -> Tensor
```

Return the exact source-row IDs and order used to fit the classifier.

## ml.training_rows

```text
ml.training_rows(model: CentroidModel) -> Int64
```

Return the number of original training rows.

## ml.training_seconds

```text
ml.training_seconds(model: FittedClassifier) -> Float64
```

Return measured wall-clock seconds for the latest fit, including preprocessing and final metrics. Timing depends on the machine, backend and recording overhead; it is not a benchmark or a projected ETA. Time O(1); auxiliary space O(1).

```text
ml.training_seconds(model: CentroidModel) -> Float64
```

Return native fitting wall time; see the guide for timer boundaries.

## ml.transform

```text
ml.transform(self: FeatureLedger, data: AdaptiveFrame) -> AdaptiveFrame
```

Apply the fixed ordered fitted statistics without changing population role or raw target; incompatible experiment scopes or applied preprocessing input chains fail. Applying this artifact to its own output fails; at most 64 ordered applied stages are retained. Time expected O(n p + h) with indexed values; output space O(n p + N p + h).

```text
ml.transform(self: FittedPCA, data: AdaptiveFrame) -> AdaptiveFrame
```

Project compatible observations onto the fitted PCA components, retaining row identity and fitted preprocessing provenance. Time O(n p k). Output space O(n k).

## ml.tree_dot

```text
ml.tree_dot(model: DecisionTreeClassifier) -> String
```

Return Graphviz DOT source with explicit omitted branches beyond the display limit.

## ml.tree_svg

```text
ml.tree_svg(model: DecisionTreeClassifier) -> String
```

Return a self-contained SVG tree image without requiring Graphviz.

## ml.tree_text

```text
ml.tree_text(model: DecisionTreeClassifier) -> String
```

Describe branch tests and leaf predictions as text, marking branches omitted beyond the 127-node display limit.

## ml.unit

```text
ml.unit(self: ContextPrediction) -> String
```

Inspect the stated native value without granting a new scientific or fitting contract. Bounds and stored type are checked. Time O(1), plus scalar device synchronization when applicable; output and auxiliary space O(1).

## ml.unused_threshold

```text
ml.unused_threshold(model: CentroidModel) -> Float64
```

Return the resolved low-mass revival ratio; zero disables revival.

## ml.updates

```text
ml.updates(model: CentroidModel) -> Int64
```

Return completed statistical updates.

## ml.validation

```text
ml.validation(config: TrainingConfig, data: Dataset) -> TrainingConfig
```

Attach protected validation rows to the training configuration. They are evaluated, never optimized or used to fit normalization; row/group leakage is rejected. O(1) immutable descriptor, audit cost at fit admission.

## ml.values

```text
ml.values(self: ContextPrediction) -> SemanticTensor
```

Return a shared SemanticTensor prediction view with observation and target meaning retained. Time O(n + h) descriptor construction; descriptor space O(n + h), sharing numeric storage.

## ml.warm_start

```text
ml.warm_start(pipeline: ClassifierPipeline, model: FittedClassifier) -> ClassifierPipeline
```

Return a classifier plan initialized from an immutable fitted model, retaining its preprocessing and class schema. Topology, loss and scaling policy must match. Fit continues on copied weights, with matching Adam moments and update count preserved; changing optimizer resets its state.

## ml.weights

```text
ml.weights(model: FittedClassifier, layer: Int64) -> Tensor
```

Copy the trained weights of a zero-based Dense layer into a detached Tensor with shape inputs × outputs.

## ml.workers

```text
ml.workers(model: CentroidModel) -> Int64
```

Return admitted CPU workers.

## ml.workspace_bytes

```text
ml.workspace_bytes(model: CentroidModel) -> Int64
```

Return charged native workspace estimate.
