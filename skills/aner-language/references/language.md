# Language and diagnostics

An entry file uses either executable top-level statements or a typed `fn main() -> Unit`. Place imports before statements and function declarations. Use `public fn` with a declared return type in a project-local module and `import "lib/calibration.aner" as calibration` in its caller. Relative source imports resolve from the importing file within the entry directory tree. A library has no entry point of its own. Follow the [entry program](../examples/calibration.aner) and its [exported function](../examples/lib/calibration.aner).

| Construct | Aner spelling and behavior |
| --- | --- |
| Source text | Names are case-sensitive. Use ASCII letters or underscore to begin an identifier. Double quotes delimit strings. `//` starts a line comment. Braces delimit blocks. A completed statement can end at a newline. |
| Declarations | `let label = "batch"` fixes the binding. `var total: Float64 = 0.0` permits reassignment at that type. Both require initializers. A fixed array binding still allows element mutation. Use `=` for assignment. |
| Numbers | `3` infers `Int64`, `3.0` infers `Float64`. Integer widths are checked. Ordinary integer division with `/` produces Float64. `integer_div(-3, 2)` yields −1. |
| Choosing a collection | `Array<Float64>(size: 4, fill: 0.0)` is fixed-length packed storage. Use `DynamicArray<Float64>(capacity: 4)` and `.append` for growth. `List(1, "A")` can hold mixed values. Use a checked `cast<T>` to recover a concrete type from `Any`. |
| Indexing | Use `a[0]` or `mat[row, col]` for checked scalar access on packed arrays. Bounds are zero-based and nonnegative. Use Tensor accessors such as `tensor.value(t, row, col)` after importing `aner.tensor`. |
| Control flow | `for i in Range(n) { ... }` visits 0 through n−1. Use `while condition { ... }` and `if condition { ... } else { ... }`. Conditions have type Bool. Blocks introduce lexical scopes. |
| Functions | `fn square(x: Float64) -> Float64 { return x * x }`. A newline immediately after `return` ends the return. Pass named arguments with `name: value`. |
| Operators | From low to high precedence, `||`, `&&`, equality, ordering, addition/subtraction, multiplication/division/remainder, unary, then calls and indexing. Arguments evaluate left to right. `&&` and `||` short-circuit. Write both comparisons in `a < b && b < c`. |
| Missing and failed outcomes | Guard an `Optional<T>` with `.is_some()` before `.unwrap()`. Inspect `Result<T,E>` with `.is_ok()` and read the matching value or error. CSV nullability and missing counts use the data module. |

Python indentation, Julia's one-based indices and C++ headers have different meanings here. Choose the documented Aner import for the operation. An unknown import, receiver or argument label is a reason to consult the [catalog](catalog.md).

Use `aner check entry.aner --strict-declarations` on new explicitly declared scripts. Success prints `OK`. A check can validate a CSV program even when the file is missing or a header is wrong. Run from the working directory containing its inputs to observe those errors. Read stderr, retain the diagnostic location and code, fix the cause and rerun. `aner run` uses the native Aner interpreter. `aner build` accepts a narrower CPU subset and requires a matching development SDK and C++ toolchain. The installed executable's help gives the actual commands.
