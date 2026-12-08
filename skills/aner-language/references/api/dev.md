# dev in Aner 0.1.3

See the requirements of the selected operation.

`import aner.dev`

## dev.automatic

```text
dev.automatic(enabled: Bool) -> Unit
```

Enable/disable automatic Dev capture of source mutations during this execution. Disabling previews reduces observation overhead; explicit captures and bounded progress remain available. Prod remains a no-op. O(1).

## dev.capture

```text
dev.capture(label: String, value: Any) -> Unit
```

Record a bounded typed value snapshot at this checkpoint in Development mode; a no-op in Production. Ordinary arguments still evaluate in either mode. Labels, automatic step numbers, aliases/cycles and omitted counts appear in the read-only Inspector. Time and space depend on the bounded observed graph.

## dev.enabled

```text
dev.enabled() -> Bool
```

Return true when execution explicitly enabled Development mode. Production is the default; use aner run file.aner --dev report-directory or the notebook Dev toolbar.

## dev.progress

```text
dev.progress(epoch: Int64, epochs: Int64, loss: Float64, accuracy: Float64, seconds: Float64) -> Unit
```

Record a bounded manually computed training progress observation in Dev mode; no-op in Prod. Pass finite measured loss, validation accuracy as a fraction in [0,1], seconds, and fixed epoch horizon. It reports current execution placement; it does not train or fabricate estimates. O(1) per admitted bounded sample.

```text
dev.progress(epoch: Int64, epochs: Int64, loss: Float64, accuracy: Float64, seconds: Float64, validation_loss: Float64) -> Unit
```

Record measured online training loss and held-out validation loss/accuracy for a fixed epoch budget. Values remain observations; custom finite scalar objectives may be negative. Accuracy is a fraction in [0,1]. Dev plots distinguish online and post-epoch validation phases; Prod is a no-op. O(1) per bounded sample.
