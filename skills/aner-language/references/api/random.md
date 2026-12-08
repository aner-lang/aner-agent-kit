# random in Aner 0.1.3

See the requirements of the selected operation.

`import aner.random`

## random.bernoulli

```text
random.bernoulli(probability: Float64, seed: Int64, draw: Int64 = 0) -> Bool
```

Requires import aner.random and an updated native runtime. Select true or false from a specified probability. Zero is false and one is true; invalid/nonfinite probabilities fail. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

## random.choice

```text
random.choice(values: List, seed: Int64, draw: Int64 = 0) -> Any
```

Requires import aner.random and an updated native runtime. Choose uniformly from a nonempty heterogeneous List. Selecting and printing the Any result need no cast. Use a checked cast for String-only operations or typed function inputs. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

```text
random.choice(values: List, weights: List, seed: Int64, draw: Int64 = 0) -> Any
```

Requires import aner.random and an updated native runtime. Choose with relative weights, normalized internally; List(2,8) means probabilities 0.2/0.8. Zero weight excludes an alternative. Extreme ratios are limited by floating-point resolution. Selecting and printing need no cast; a checked cast is needed for String-only operations or typed function inputs. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

## random.engine

```text
random.engine() -> String
```

Requires import aner.random and an updated native runtime. Return the scalar sampler protocol identifier aner.philox4x32-10/v1. Neural and dataset operations record their own random protocols. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

## random.generator

```text
random.generator() -> RandomGenerator
```

Requires import aner.random and an updated native runtime. Create an explicitly owned generator using one OS-derived seed. Retain generator.seed() for replay; later method calls advance its cursor. No process-global RNG state. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

```text
random.generator(seed: Int64) -> RandomGenerator
```

Requires import aner.random and an updated native runtime. Create an explicitly owned generator with the nonnegative seed and position zero. Let-bound handles can advance their state. Aliases share the cursor; construct another generator for a separate replay cursor. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

## random.integer

```text
random.integer(low: Int64, high: Int64, seed: Int64, draw: Int64 = 0) -> Int64
```

Requires import aner.random and an updated native runtime. Select an integer with inclusive endpoints, using rejection mapping to avoid modulo bias. Each draw owns its retry addresses; later observations are unaffected. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

## random.normal

```text
random.normal(mean: Float64, stddev: Float64, seed: Int64, draw: Int64 = 0) -> Float64
```

Requires import aner.random and an updated native runtime. Sample a normal approximation using domain-separated Box-Muller with no cached spare. Finite parameters and output are required. Platform libm last bits may differ. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

## random.seed

```text
random.seed() -> Int64
```

Requires import aner.random and an updated native runtime. Obtain a nonnegative 63-bit seed from OS entropy; retain it for replay. Acquisition fails explicitly and seeds can repeat. Rejected inside isolated parallel tasks. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

## random.uniform

```text
random.uniform(seed: Int64, draw: Int64 = 0) -> Float64
```

Requires import aner.random and an updated native runtime. Return a Float64 on the 53-bit uniform grid in [0,1): zero is possible, one is excluded. Repeated omitted draw repeats observation zero. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

## random.weighted_index

```text
random.weighted_index(weights: List, seed: Int64, draw: Int64 = 0) -> Int64
```

Requires import aner.random and an updated native runtime. Return a zero-based index using finite nonnegative relative weights. An all-zero list fails. Extreme ratios and platform extended precision limit exact numerical replay. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.
