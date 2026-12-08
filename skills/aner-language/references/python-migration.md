# Translate an analysis from Python

Identify the observable contract first. Preserve record order, units, missing-value policy, target leakage boundaries, output shape and numerical precision. Write down an independent expected result using a small deterministic fixture. Produce native Aner application files and use Python only as an optional reference during development.

| Python workflow | Paired examples | What to preserve |
| --- | --- | --- |
| A function and a loop | [Python](../examples/python/calibration.py) · [Aner](../examples/calibration.aner) | Subtract each offset before summing. Both empty-input totals are 0.0. |
| Filter rows and average a nullable field | [Python](../examples/python/csv_summary.py) · [Aner](../examples/csv-summary.aner) | The selected-row count includes missing readings. The mean denominator counts only present readings. IDs retain leading zeros. |
| NumPy-style column means and centering | [Python](../examples/python/feature_means.py) · [Aner](../examples/feature-means.aner) | The equivalent NumPy reduction uses `axis=0, keepdims=True`. Compare matrix shape before comparing values. |
| Nearest-neighbor classification | [Python](../examples/python/knn.py) · [Aner](../examples/knn.aner) | A direct 1-neighbor calculation checks predicted class IDs using the original fit order for distance ties. |
| A neural parameter update | [Python](../examples/python/gradient_step.py) · [Aner](../examples/gradient-step.aner) | A direct derivative checks one MSE gradient and one SGD step using fixed initial values. |
| Independent indexed work | [Python](../examples/python/repeat.py) · [Aner](../examples/repeat.aner) | Four deterministic iterations return squares. Compare results by iteration ID, independent of scheduling. |

These Python scripts use only the standard library. The pairs establish equivalence for their fixtures. A different estimator, Pandas dtype, NumPy shape rule or PyTorch loss reduction needs its own contract and checks.

- Python `//` floors for negative operands. Aner `integer_div` truncates toward zero and integer remainder follows the dividend's sign. A negative test case catches this difference. Use explicit width and overflow decisions for Python integers that may exceed Int64.
- Aner packed arrays use zero-based nonnegative indices. `reshape` of fixed storage shares the underlying buffer. `.copy()` makes an independent array. Inspect the relevant receiver's behavior when Python code relies on slicing or mutations.
- Preserve float width and finite-value requirements. Keep CSV missingness, Optional absence and measured zero distinct. Match sums and counts on empty inputs and decide what to report for undefined means.
- Preserve evaluation order where Python expressions mutate data or calculate expensive defaults. Aner call arguments evaluate left to right. Bool operators short-circuit. Collection semantics and broadcasting depend on the actual Aner type.
- Use fixed input values when comparing implementations across languages. An equal seed in two RNG implementations does not establish equal samples. Match exact values for counts, IDs, labels and shapes. For general floating results, establish relative and absolute tolerances in the units of the result, including an absolute tolerance near zero.

If a Python dependency has no verified Aner equivalent, identify the specific operation and data that prevent the translation. Implement the equivalent native algorithm only when the required semantics and a comparison fixture are available. Include the reference outcome, actual result and any residual difference in the handoff.
