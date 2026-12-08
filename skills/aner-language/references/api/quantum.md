# quantum in Aner 0.1.3

Local CPU reference simulator.

`import aner.quantum`

## quantum.available

```text
quantum.available(backend: QuantumBackend) -> Bool
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Report execution support for this backend. Only the local CPU simulator is available in this increment. Time and auxiliary space O(1).

## quantum.circuit

```text
quantum.circuit(qubits: Int64) -> QuantumCircuit
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Create a backend-independent circuit initialized to |0...0>. Gate builders return new circuits. Time and descriptor space O(1).

## quantum.cluster

```text
quantum.cluster() -> QuantumBackend
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Describe a planned distributed simulator backend. available() is false; execution fails explicitly in this increment. Time and descriptor space O(1).

## quantum.count

```text
quantum.count(result: QuantumResult, bits: String) -> Int64
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Read the measured count for a full-width binary outcome; returns zero when absent. Time O(n*log(k+1)); auxiliary space O(1), for k observed outcomes.

## quantum.counts

```text
quantum.counts(result: QuantumResult) -> Dictionary
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Copy observed nonzero outcome counts to a Dictionary of binary String keys and Int64 counts. Time and output space O(k*n) for k observed outcomes. Existing Dictionary object, slot and string budgets still apply; use count(bits) for direct queries.

## quantum.cpu

```text
quantum.cpu() -> QuantumBackend
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Select the implemented local CPU state-vector simulator with Float64 complex amplitudes. Time and descriptor space O(1).

## quantum.cx

```text
quantum.cx(circuit: QuantumCircuit, control: Int64, target: Int64) -> QuantumCircuit
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Append a controlled X gate using distinct control and target qubits. Time and output descriptor space O(g).

## quantum.cz

```text
quantum.cz(circuit: QuantumCircuit, control: Int64, target: Int64) -> QuantumCircuit
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Append a controlled Z gate using distinct control and target qubits. Time and output descriptor space O(g).

## quantum.expectation_z

```text
quantum.expectation_z(result: QuantumResult, qubit: Int64) -> Float64
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Read exact simulator Pauli-Z expectation P(0)-P(1) on a qubit. Time O(2^n); auxiliary space O(1).

## quantum.gates

```text
quantum.gates(circuit: QuantumCircuit) -> Int64
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Return the number of stored gate operations. Time and auxiliary space O(1).

## quantum.gpu

```text
quantum.gpu() -> QuantumBackend
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Describe a planned GPU simulator backend. available() is false; execution fails explicitly in this increment. Time and descriptor space O(1).

## quantum.h

```text
quantum.h(circuit: QuantumCircuit, qubit: Int64) -> QuantumCircuit
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Append the H gate and return a new circuit. Time and output descriptor space O(g) for g stored gates.

## quantum.hardware

```text
quantum.hardware(target: String) -> QuantumBackend
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Describe a planned physical quantum target. No provider connection or submission is implemented; available() is false. Time and descriptor space O(target bytes).

## quantum.probability

```text
quantum.probability(result: QuantumResult, bits: String) -> Float64
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Read an exact simulator probability for a full-width outcome. This is not a finite-shot frequency or hardware observable. Time O(n); auxiliary space O(1).

## quantum.qubits

```text
quantum.qubits(circuit: QuantumCircuit) -> Int64
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Return circuit qubit count. Time and auxiliary space O(1).

## quantum.run

```text
quantum.run(circuit: QuantumCircuit, backend: QuantumBackend, shots: Int64, seed: Int64) -> QuantumResult
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Execute from |0...0> using the explicitly selected backend. Local CPU only; no implicit fallback. Exact state-vector evolution costs time O(g*2^n); sampling and ordered count storage cost time O(2^n + shots*n*log(k+1)) and retained space O(2^n + k*n), for k observed outcomes. Measurement is terminal; no mid-circuit collapse or noise model.

## quantum.rx

```text
quantum.rx(circuit: QuantumCircuit, qubit: Int64, angle: Float64) -> QuantumCircuit
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Append an RX rotation by a finite angle in radians. Time and output descriptor space O(g) for g stored gates.

## quantum.ry

```text
quantum.ry(circuit: QuantumCircuit, qubit: Int64, angle: Float64) -> QuantumCircuit
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Append an RY rotation by a finite angle in radians. Time and output descriptor space O(g) for g stored gates.

## quantum.rz

```text
quantum.rz(circuit: QuantumCircuit, qubit: Int64, angle: Float64) -> QuantumCircuit
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Append an RZ rotation by a finite angle in radians. Time and output descriptor space O(g) for g stored gates.

## quantum.s

```text
quantum.s(circuit: QuantumCircuit, qubit: Int64) -> QuantumCircuit
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Append the S gate and return a new circuit. Time and output descriptor space O(g) for g stored gates.

## quantum.sampled_z

```text
quantum.sampled_z(result: QuantumResult, qubit: Int64) -> Float64
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Estimate Pauli-Z expectation from sampled counts; requires positive shots. Finite-shot results fluctuate. Time O(k) for k observed outcomes; auxiliary space O(1).

## quantum.shots

```text
quantum.shots(result: QuantumResult) -> Int64
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Return the measurement sample count. Time and auxiliary space O(1).

## quantum.summary

```text
quantum.summary(value: QuantumCircuit) -> String
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Describe the QuantumCircuit including experimental execution status. Time and bounded output space O(1), excluding stored target identifier bytes.

```text
quantum.summary(value: QuantumBackend) -> String
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Describe the QuantumBackend including experimental execution status. Time and bounded output space O(1), excluding stored target identifier bytes.

```text
quantum.summary(value: QuantumResult) -> String
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Describe the QuantumResult including experimental execution status. Time and bounded output space O(1), excluding stored target identifier bytes.

## quantum.swap

```text
quantum.swap(circuit: QuantumCircuit, a: Int64, b: Int64) -> QuantumCircuit
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Append a SWAP between two distinct qubits. Time and output descriptor space O(g).

## quantum.t

```text
quantum.t(circuit: QuantumCircuit, qubit: Int64) -> QuantumCircuit
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Append the T gate and return a new circuit. Time and output descriptor space O(g) for g stored gates.

## quantum.x

```text
quantum.x(circuit: QuantumCircuit, qubit: Int64) -> QuantumCircuit
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Append the X gate and return a new circuit. Time and output descriptor space O(g) for g stored gates.

## quantum.y

```text
quantum.y(circuit: QuantumCircuit, qubit: Int64) -> QuantumCircuit
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Append the Y gate and return a new circuit. Time and output descriptor space O(g) for g stored gates.

## quantum.z

```text
quantum.z(circuit: QuantumCircuit, qubit: Int64) -> QuantumCircuit
```

[experimental] Experimental aner.quantum; requires import aner.quantum. Append the Z gate and return a new circuit. Time and output descriptor space O(g) for g stored gates.
