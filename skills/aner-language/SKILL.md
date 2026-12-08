---
name: aner-language
description: Write, translate, debug and verify native Aner application programs for data analysis, numerical computing and machine learning using a version-matched Aner installation.
---

# Develop an Aner program

Run `aner --version` and `aner --help` using the executable selected for the project. Compare the complete version with the `anerVersion` field in the [kit manifest](../../manifest.json). If the executable is absent or the versions differ, report the observed state and identify the matching kit or executable before relying on release-specific behavior.

Choose the closest task below. Read its reference and at least one working example before using an unfamiliar API. Look up the import, argument labels, result and backend in the [offline API catalog](references/catalog.md). When coverage is missing, identify the unsupported or unverified operation and its effect on the requested analysis.

| Task | Start here | Example |
| --- | --- | --- |
| Write or repair a script, use a second source file | [Language and diagnostics](references/language.md) | [Calibrate readings](examples/calibration.aner) |
| Read CSV, select observations, handle missing values | [Data science workflows](references/data-science.md) | [Summarize a CSV](examples/csv-summary.aner) |
| Port Python code, array math or a model | [Python migration](references/python-migration.md) | [Center features](examples/feature-means.aner) |
| Fit a classifier, take a neural training step | [Data science workflows](references/data-science.md) | [Nearest neighbor](examples/knn.aner), [gradient step](examples/gradient-step.aner) |
| Run independent simulations, choose a device | [Execution and devices](references/execution.md) | [Repeat on a local CPU](examples/repeat.aner) |

Write UTF-8 `.aner` files in the application. Keep fixture paths relative to the documented working directory. Check the entry file, including imported modules, with `aner check study.aner`. For a new script with explicit declarations, add `--strict-declarations`. When execution is authorized, use `aner run study.aner --device cpu` for a CPU task, or use the requested supported device. Compare counts, shapes and numeric results with expected values. Repair located errors and repeat the affected checks.

Record which executable ran, where it ran, the check and run exit statuses and the observed results. Preserve a failure, unavailable backend or missing runtime in the report. The [example inventory](examples.json) gives expected stdout for each included entry program. Run these entries from the directory containing this skill so their fixture paths resolve.
