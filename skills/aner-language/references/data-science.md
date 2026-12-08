# Data science workflows

## Summarize observations

The [CSV analysis](../examples/csv-summary.aner) reads five synthetic rows. Three selected rows have measurements, one selected row is missing a measurement and one row is outside the selection. The expected observed mean is 6.0. All five rows must parse. Its [CSV fixture](../examples/fixtures/readings.csv) holds the observed values 3, 6 and 9, with one selected row missing a value. Run the example from the skill directory or copy the example and fixture with the same relative layout into the application.

1. Declare each field using `data.schema()` and `data.column`. Keep leading-zero identifiers as String. Set nullability on the column and supply the intended unquoted missing token to `data.scan_csv`. Record physical units when the input has them.
2. Build a lazy plan with `data.filter` and `data.col`. `data.summarize` consumes it with an explicit managed byte budget and batch size. Use `data.scanned_rows`, `data.rows`, `data.valid` and `data.missing` to distinguish population, selection and usable values. Handle zero observed values before asking for a mean.
3. For row access or modeling, request `data.collect`, keep a row budget for small studies, and retain observation IDs. `data.to_tensor` requires eligible complete numeric columns. Use an explicit missing-value policy and record it. Keep held-out rows out of fitted preprocessing.

For grouped aggregates, typed joins, projected Parquet, chronological folds and training-only imputation in the 0.1.3 API, use the [research methods reference](research-methods.md). Joins and grouping require SQLite support. Parquet requires the reader in the installed build. A bounded snapshot is replayable, and its managed memory budget covers only the documented resources.

## Numerical arrays and models

The [feature means](../examples/feature-means.aner) program reduces a 2×2 packed Float64 matrix along axis zero. Aner keeps the reduced axis, so the result has shape 1×2. Subtraction broadcasts those means across observations. For other shapes or dtypes, check the catalog and print the runtime shape as part of the test.

The [classifier](../examples/knn.aner) fits four samples and predicts labels for two new inputs. Pass an N×D feature Tensor and an N×1 label Tensor. Keep the same feature order and units for training and prediction. KNN considers Euclidean distance and uses the fitted row order to resolve equal distances. Its class IDs can be noncontiguous. For genuine evaluation, split observations first, fit any scaling on the training population and compare predictions with held-out labels.

The [one-step neural example](../examples/gradient-step.aner) starts from a scalar weight of 1.0, predicts 2.0 for a target of 4.0, and takes a gradient step with a learning rate of 0.125. The squared error falls from 4.0 to 0.0. Reassign the parameter returned by `nn.sgd` before the next forward pass. Use this fixture to check a translation's gradient sign, scaling and update order before adding batching or additional layers.

## Find another operation

Consult the [API catalog](catalog.md) for plotting, units, databases, scientific modules, LLM connectors, device placement and model workflows. Identify the inputs, return type, execution requirements and side effects. A request to write an Aner application with a coding agent usually needs only a local Aner runtime. Importing `aner.llm` is relevant when the application itself calls a language model.
