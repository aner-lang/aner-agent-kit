# ContextExport in Aner 0.1.3

See the requirements of the selected operation.

## ContextExport.report

```text
ContextExport.report(self: ContextExport) -> String
```

Read the bounded explicit contract-loss report. Time O(b); output space O(b) for the owned report String.

## ContextExport.values

```text
ContextExport.values(self: ContextExport) -> Tensor
```

Read the explicitly exported shared raw Tensor. This read does not restore scientific context or fit authorization. Time O(1); additional space O(1).
