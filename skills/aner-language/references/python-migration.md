# Translate an analysis from Python

Begin with the observable result of the source analysis. Record a small deterministic fixture, the expected output and any assumptions about record order, units, missingness, fitted preprocessing, shape and precision. Translate the calculation into native Aner and compare the checked program's output with that expectation.

| Source operation | Native example | Comparison to make |
| --- | --- | --- |
| Function and loop | [Calibrate readings](../examples/calibration.aner) | Subtract each offset before summing. Check the empty-input total, 0.0. |
| Filter rows and average a nullable field | [CSV summary](../examples/csv-summary.aner) | Keep the four selected rows in the row count. The three observed readings determine the mean of 6.0. Keep leading zeros in IDs. |
| Column means and centering | [Center features](../examples/feature-means.aner) | Retain the reduced axis when the source expects a 1×2 result. Check shape before values. |
| Nearest-neighbor classification | [Predict classes](../examples/knn.aner) | Preserve the original fit order where distance ties depend on it and compare predicted class IDs. |
| Neural parameter update | [Take a gradient step](../examples/gradient-step.aner) | Use the same initial values and loss reduction. Compare the initial loss, parameter after one SGD step and final loss. |
| Independent indexed work | [Repeat a simulation](../examples/repeat.aner) | Four deterministic iterations return squares. Compare by iteration ID regardless of scheduling. |

Use the [recorded expected output](../examples.json) to reproduce the examples. For the researcher's own data, establish an expectation for the estimator, dtype, reduction and shape rules used in the source analysis.

- Python `//` floors for negative operands. Aner `integer_div` truncates toward zero and integer remainder follows the dividend's sign. A negative test case catches this difference. Use explicit width and overflow decisions for Python integers that may exceed Int64.
- Aner packed arrays use zero-based nonnegative indices. `reshape` of fixed storage shares the underlying buffer. `.copy()` makes an independent array. Inspect the relevant receiver's behavior when Python code relies on slicing or mutations.
- Preserve float width and finite-value requirements. Keep CSV missingness, Optional absence and measured zero distinct. Match sums and counts on empty inputs and decide what to report for undefined means.
- Preserve evaluation order where Python expressions mutate data or calculate expensive defaults. Aner call arguments evaluate left to right. Bool operators short-circuit. Collection semantics and broadcasting depend on the actual Aner type.
- Use fixed input values when comparing implementations across languages. An equal seed in two RNG implementations does not establish equal samples. Match exact values for counts, IDs, labels and shapes. For general floating results, establish relative and absolute tolerances in the units of the result, including an absolute tolerance near zero.

If a Python dependency has no verified Aner equivalent, identify the specific operation and data that prevent the translation. Implement the equivalent native algorithm only when the required semantics and a comparison fixture are available. Include the reference outcome, actual result and any residual difference in the handoff.
