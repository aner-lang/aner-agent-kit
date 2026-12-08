# math in Aner 0.1.3

See the requirements of the selected operation.

`import aner.math`

## math.abs

```text
math.abs(value: Float64) -> Float64
```

Absolute value of a Float64 value. Requires import aner.math. Inputs and results must be finite; domain/range failures raise R3601 with an E_MATH diagnostic. Integer and Number inputs use checked exact Float64 promotion; Float32 widens exactly. Scalar only: no vectorization, units or differentiation. Time O(1); auxiliary space O(1).

## math.ceil

```text
math.ceil(value: Float64) -> Float64
```

Round a finite Float64 toward positive infinity, returning Float64 and preserving signed zero. Requires import aner.math. Inputs and results must be finite; domain/range failures raise R3601 with an E_MATH diagnostic. Integer and Number inputs use checked exact Float64 promotion; Float32 widens exactly. Scalar only: no vectorization, units or differentiation. Time O(1); auxiliary space O(1).

## math.close

```text
math.close(a: Float64, b: Float64, relative: Float64 = 1.7763568394002505e-15, absolute: Float64 = 0.0) -> Bool
```

Compare finite scalars using abs(a - b) <= max(absolute, relative * max(abs(a), abs(b))), evaluated without overflowing intermediate differences. Requires import aner.math. Tolerances apply to this comparison only; == retains exact equality. Nonfinite inputs and invalid tolerances raise R3601 with an E_MATH diagnostic. Integer and Number inputs use checked exact Float64 promotion; Float32 widens exactly. Choose tolerances for the data and computation; approximate equality is not transitive. Scalar only: no vectorization, units or differentiation. Time O(1); auxiliary space O(1).

## math.cos

```text
math.cos(value: Float64) -> Float64
```

Cosine of a Float64 angle in radians. Requires import aner.math. Inputs and results must be finite; domain/range failures raise R3601 with an E_MATH diagnostic. Integer and Number inputs use checked exact Float64 promotion; Float32 widens exactly. Scalar only: no vectorization, units or differentiation. Time O(1); auxiliary space O(1).

## math.e

```text
math.e -> Float64
```

Base of the natural logarithm; approximately 2.718281828459045. Immutable, dimensionless Float64 approximation. Requires import aner.math. Read the property without parentheses; it is not a function. Time O(1); auxiliary space O(1).

## math.exp

```text
math.exp(value: Float64) -> Float64
```

Natural exponential. A nonzero result underflowing to zero is rejected. Requires import aner.math. Inputs and results must be finite; domain/range failures raise R3601 with an E_MATH diagnostic. Integer and Number inputs use checked exact Float64 promotion; Float32 widens exactly. Scalar only: no vectorization, units or differentiation. Time O(1); auxiliary space O(1).

## math.floor

```text
math.floor(value: Float64) -> Float64
```

Round a finite Float64 toward negative infinity, returning Float64 and preserving signed zero. Requires import aner.math. Inputs and results must be finite; domain/range failures raise R3601 with an E_MATH diagnostic. Integer and Number inputs use checked exact Float64 promotion; Float32 widens exactly. Scalar only: no vectorization, units or differentiation. Time O(1); auxiliary space O(1).

## math.log

```text
math.log(value: Float64) -> Float64
```

Natural logarithm of a strictly positive Float64 value. Requires import aner.math. Inputs and results must be finite; domain/range failures raise R3601 with an E_MATH diagnostic. Integer and Number inputs use checked exact Float64 promotion; Float32 widens exactly. Scalar only: no vectorization, units or differentiation. Time O(1); auxiliary space O(1).

## math.log10

```text
math.log10(value: Float64) -> Float64
```

Base-ten logarithm of a strictly positive Float64 value. Requires import aner.math. Inputs and results must be finite; domain/range failures raise R3601 with an E_MATH diagnostic. Integer and Number inputs use checked exact Float64 promotion; Float32 widens exactly. Scalar only: no vectorization, units or differentiation. Time O(1); auxiliary space O(1).

## math.log2

```text
math.log2(value: Float64) -> Float64
```

Base-two logarithm of a strictly positive Float64 value. Requires import aner.math. Inputs and results must be finite; domain/range failures raise R3601 with an E_MATH diagnostic. Integer and Number inputs use checked exact Float64 promotion; Float32 widens exactly. Scalar only: no vectorization, units or differentiation. Time O(1); auxiliary space O(1).

## math.pi

```text
math.pi -> Float64
```

Ratio of a circle's circumference to its diameter; approximately 3.141592653589793. Immutable, dimensionless Float64 approximation. Requires import aner.math. Read the property without parentheses; it is not a function. Time O(1); auxiliary space O(1).

## math.pow

```text
math.pow(base: Float64, exponent: Float64) -> Float64
```

Raise base to exponent. Negative bases require an integral Float64 exponent; zero with a negative exponent is rejected. Zero to zero is 1.0. A nonzero result underflowing to zero is rejected. Requires import aner.math. Inputs and results must be finite; domain/range failures raise R3601 with an E_MATH diagnostic. Integer and Number inputs use checked exact Float64 promotion; Float32 widens exactly. Scalar only: no vectorization, units or differentiation. Time O(1); auxiliary space O(1).

## math.round

```text
math.round(value: Float64) -> Float64
```

Round a finite Float64 to the nearest integer value, with ties to even. Returns Float64, preserves signed zero and does not depend on the ambient rounding mode. Requires import aner.math. Inputs and results must be finite; domain/range failures raise R3601 with an E_MATH diagnostic. Integer and Number inputs use checked exact Float64 promotion; Float32 widens exactly. Scalar only: no vectorization, units or differentiation. Time O(1); auxiliary space O(1).

## math.sin

```text
math.sin(value: Float64) -> Float64
```

Sine of a Float64 angle in radians. Requires import aner.math. Inputs and results must be finite; domain/range failures raise R3601 with an E_MATH diagnostic. Integer and Number inputs use checked exact Float64 promotion; Float32 widens exactly. Scalar only: no vectorization, units or differentiation. Time O(1); auxiliary space O(1).

## math.sqrt

```text
math.sqrt(value: Float64) -> Float64
```

Square root of a nonnegative Float64 value. Requires import aner.math. Inputs and results must be finite; domain/range failures raise R3601 with an E_MATH diagnostic. Integer and Number inputs use checked exact Float64 promotion; Float32 widens exactly. Scalar only: no vectorization, units or differentiation. Time O(1); auxiliary space O(1).

## math.tan

```text
math.tan(value: Float64) -> Float64
```

Tangent of a Float64 angle in radians; no tolerance-based pole exclusion is applied. Requires import aner.math. Inputs and results must be finite; domain/range failures raise R3601 with an E_MATH diagnostic. Integer and Number inputs use checked exact Float64 promotion; Float32 widens exactly. Scalar only: no vectorization, units or differentiation. Time O(1); auxiliary space O(1).

## math.tau

```text
math.tau -> Float64
```

One full turn in radians, equal to 2 * math.pi; approximately 6.283185307179586. Immutable, dimensionless Float64 approximation. Requires import aner.math. Read the property without parentheses; it is not a function. Time O(1); auxiliary space O(1).
