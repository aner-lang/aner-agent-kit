# RandomGenerator in Aner 0.1.3

See the requirements of the selected operation.

## RandomGenerator.bernoulli

```text
RandomGenerator.bernoulli(generator: RandomGenerator, probability: Float64) -> Bool
```

Requires import aner.random and an updated native runtime. Sample the next Bool with finite probability in [0,1]. Endpoints still consume one position. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

## RandomGenerator.choice

```text
RandomGenerator.choice(generator: RandomGenerator, values: List) -> Any
```

Requires import aner.random and an updated native runtime. Choose uniformly from a nonempty heterogeneous List and advance once. Selecting and printing the Any result need no cast; use a checked cast for String-only operations or typed function inputs. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

```text
RandomGenerator.choice(generator: RandomGenerator, values: List, weights: List) -> Any
```

Requires import aner.random and an updated native runtime. Choose using relative weights and advance once. Zero weights are excluded; invalid weights do not advance. Selecting and printing the Any result need no cast; use a checked cast for String-only operations or typed function inputs. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

## RandomGenerator.integer

```text
RandomGenerator.integer(generator: RandomGenerator, low: Int64, high: Int64) -> Int64
```

Requires import aner.random and an updated native runtime. Sample the next inclusive integer, using per-position rejection without shifting following observations. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

## RandomGenerator.normal

```text
RandomGenerator.normal(generator: RandomGenerator, mean: Float64, stddev: Float64) -> Float64
```

Requires import aner.random and an updated native runtime. Sample the next normal approximation. Standard deviation zero returns mean and still consumes one position; native libm limits cross-platform replay. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

## RandomGenerator.position

```text
RandomGenerator.position(generator: RandomGenerator) -> Int64
```

Requires import aner.random and an updated native runtime. Inspect the next draw identity without drawing. INT64_MAX is the exhausted sentinel; sampling then fails without advancing. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

## RandomGenerator.reseed

```text
RandomGenerator.reseed(generator: RandomGenerator, seed: Int64) -> Unit
```

Requires import aner.random and an updated native runtime. Validate a nonnegative seed, replace it and reset the shared cursor to zero. Invalid input preserves seed/position. Aliases observe this reset. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

## RandomGenerator.seed

```text
RandomGenerator.seed(generator: RandomGenerator) -> Int64
```

Requires import aner.random and an updated native runtime. Inspect the exact generator seed without drawing. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

## RandomGenerator.uniform

```text
RandomGenerator.uniform(generator: RandomGenerator) -> Float64
```

Requires import aner.random and an updated native runtime. Sample the next Float64 uniform value in [0,1). Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.

## RandomGenerator.weighted_index

```text
RandomGenerator.weighted_index(generator: RandomGenerator, weights: List) -> Int64
```

Requires import aner.random and an updated native runtime. Select the next zero-based weighted index. Relative weights need not sum to one. Addressed calls are stateless; explicit generators own a success-only cursor shared across distributions. Generator objects are rejected inside isolated tasks; not a cryptographic API.
