# metrics in Aner 0.1.3

See the requirements of the selected operation.

`import aner.metrics`

[Research workflow contracts and current limits](../research-methods.md)

## metrics.accuracy

```text
metrics.accuracy(predicted: Tensor, actual: Tensor) -> Float64
```

Return the fraction of matching labels from predicted and actual N × 1 tensors.

## metrics.adjusted_rand_index

```text
metrics.adjusted_rand_index(predicted: Tensor, actual: Tensor) -> Float64
```

Compare cluster assignments against actual labels with the adjusted Rand index. Inputs are matching N × 1 label tensors.

## metrics.confusion_matrix

```text
metrics.confusion_matrix(predicted: Tensor, actual: Tensor, classes: Int64) -> Tensor
```

Count classification outcomes in a classes × classes matrix, with actual labels as rows and predicted labels as columns.

## metrics.mean_absolute_error

```text
metrics.mean_absolute_error(predicted: Tensor, actual: Tensor) -> Float64
```

Return detached Float64 mean absolute error across all cells of matching nonempty rank-two tensors, in target units. CPU stored-value evaluation can synchronize and read back accelerator tensors; no observation-ID alignment is performed.

## metrics.mean_squared_error

```text
metrics.mean_squared_error(predicted: Tensor, actual: Tensor) -> Float64
```

Return mean squared error across all elements of two tensors with matching shapes as a Float64.

## metrics.paired_bootstrap

```text
metrics.paired_bootstrap(a: ContextPrediction, b: ContextPrediction, truth: ContextBatch, metric: String, resample_by: String, confidence: Float64, replicates: Int64, seed: Int64, workers: Int64 = 1) -> Dictionary
```

See the research methods reference for input, output and backend requirements.

## metrics.root_mean_squared_error

```text
metrics.root_mean_squared_error(predicted: Tensor, actual: Tensor) -> Float64
```

Return detached Float64 root mean squared error across all cells of matching nonempty rank-two tensors, in target units. Scaled evaluation does not require representable MSE; CPU stored-value evaluation can read back accelerator tensors. No observation-ID alignment is performed.
