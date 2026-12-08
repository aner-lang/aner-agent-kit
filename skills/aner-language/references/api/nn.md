# nn in Aner 0.1.3

Check the architecture and execution profile. CUDA/MPI/NCCL CNN overlap is experimental.

`import aner.nn`

[Research workflow contracts and current limits](../research-methods.md)

## nn.abs

```text
nn.abs(value: Tensor) -> Tensor
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

## nn.accuracy

```text
nn.accuracy(report: NeuralEvaluation) -> Float64
```

Return detached held-out accuracy. Samples count selected task positions; observations count the loss denominator. Accuracy is -1 when the objective is not classification.

```text
nn.accuracy(model: CNNModel, images: Tensor, targets: Tensor) -> Float64
```

Measure CNN top-1 accuracy on supplied image and target tensors.

```text
nn.accuracy(scores: Tensor, labels: Tensor) -> Float64
```

Compare the row-wise argmax of score rows against N × 1 class labels and return the fraction correct.

## nn.adaptive_avg_pool2d

```text
nn.adaptive_avg_pool2d(value: Tensor, height: Int64 = 1, width: Int64 = 1) -> Tensor
```

Apply the native CNN adaptive avg pool2d operation with explicit immutable model state and inferred shapes.

## nn.add

```text
nn.add(a: Tensor, b: Tensor) -> Tensor
```

Add two tensors element by element; shapes must match.

## nn.add_bias

```text
nn.add_bias(value: Tensor, bias: Tensor) -> Tensor
```

Add a 1 × columns bias row to every row of value.

## nn.architectures

```text
nn.architectures() -> String
```

List implemented model-zoo architectures and aliases.

## nn.argmax

```text
nn.argmax(value: Tensor) -> Tensor
```

Return the index of the largest value in each row as an N × 1 tensor; ties choose the first index.

## nn.astype

```text
nn.astype(value: Tensor, dtype: String) -> Tensor
```

Explicitly convert detached tensor values to Float32 or Float64. Different dtype requires no differentiation graph; convert before nn.parameter, or explicitly detach. Same dtype shares storage in O(1); conversion costs O(n) time and O(n) result space, rejects nonrepresentable finite values, and does not implicitly select a device. CUDA supports either precision; Metal/MPS Float64 storage is unavailable. Supported GPU conversion preserves device, stages O(n) host values, and uploads detached values in the new dtype. Metal/MPS Float64 conversion requires explicit CPU transfer first.

## nn.attempts

```text
nn.attempts(model: RecurrentModel) -> Int64
```

Return attempted training updates, including mixed-precision overflow skips; this counter is distinct from successful updates().

```text
nn.attempts(model: CNNModel) -> Int64
```

Return attempted optimizer steps, including skipped overflow steps.

## nn.attention

```text
nn.attention(query: Tensor, key: Tensor, value: Tensor, mask: Tensor, causal: Bool, offset: Int64) -> Tensor
```

Differentiable scaled dot-product attention over final sequence and feature axes. Leading batch/head axes broadcast. No projection weights are hidden. CPU only.

## nn.avg_pool2d

```text
nn.avg_pool2d(value: Tensor, kernel: Int64, stride: Int64 = 0, padding: Int64 = 0, count_include_pad: Bool = true) -> Tensor
nn.avg_pool2d(model: CNNModel, kernel: Int64 = 2, stride: Int64 = 2, padding: Int64 = 0) -> CNNModel
```

Apply the native CNN avg pool2d operation with explicit immutable model state and inferred shapes.

## nn.awd_lstm

```text
nn.awd_lstm(vocabulary: Int64, embedding: Int64, hidden: Int64, layers: Int64 = 3, seed: Int64 = 42) -> RecurrentModel
```

Build a tied-embedding vocabulary LSTM with locked dropout and recurrent DropConnect. This architecture does not automate the paper optimizer recipe.

## nn.backend

```text
nn.backend() -> String
```

Return the compiled CPU matrix provider: apple_accelerate or native_blocked. Use nn.backend(value) or value.backend() for a specific Tensor actual provider. Device placement is separate from Dev/Prod. Time O(1); output space O(1).

```text
nn.backend(value: Tensor) -> String
```

Return the actual native provider for this Tensor placement. CPU reports apple_accelerate or native_blocked; available MPS/CUDA reports its actual integrated provider. Time O(1); auxiliary space O(1).

## nn.backend_details

```text
nn.backend_details() -> String
```

Report compiled CPU matrix provider and runtime native backend details. Available provider and hardware do not by themselves establish throughput. Bounded output.

## nn.backward

```text
nn.backward(loss: Tensor) -> Unit
```

Backpropagate from a 1 × 1 loss tensor and populate gradients for its differentiation graph.

## nn.batch_norm

```text
nn.batch_norm(model: CNNModel) -> CNNModel
```

Apply the native CNN batch norm operation with explicit immutable model state and inferred shapes.

## nn.batch_norm2d

```text
nn.batch_norm2d(value: Tensor, gain: Tensor, bias: Tensor, mean: Tensor, variance: Tensor, training: Bool = true, epsilon: Float64 = 0.00001) -> Tensor
```

Apply the native CNN batch norm2d operation with explicit immutable model state and inferred shapes.

## nn.budget

```text
nn.budget(model: RecurrentModel, tensor_elements: Int64, graph_elements: Int64) -> RecurrentModel
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

```text
nn.budget(model: CNNModel, tensor_elements: Int64, graph_elements: Int64) -> CNNModel
```

Set conservative per-call Tensor and differentiation-graph element budgets, including convolution workspaces.

## nn.channel_mean2d

```text
nn.channel_mean2d(value: Tensor) -> Tensor
```

Apply the native CNN channel mean2d operation with explicit immutable model state and inferred shapes.

## nn.channel_variance2d

```text
nn.channel_variance2d(value: Tensor) -> Tensor
```

Apply the native CNN channel variance2d operation with explicit immutable model state and inferred shapes.

## nn.clip_grad_norm

```text
nn.clip_grad_norm(parameters: List, max_norm: Float64) -> Float64
```

Clip the global CPU parameter gradient norm after backward. Tied leaves are counted once; max_norm must be finite and positive. Return the original norm. All parameters are checked before gradients change.

## nn.clock

```text
nn.clock() -> Float64
```

Read monotonic seconds for durations. Synchronize the selected GPU before measuring completed device work. O(1) time and space.

## nn.cnn

```text
nn.cnn(channels: Int64, height: Int64, width: Int64, seed: Int64 = 42) -> CNNModel
```

Declare an immutable CNN with NCHW input geometry. Infer every later layer shape; parameters initialize lazily. Seed defaults to 42.

## nn.cnn_capabilities

```text
nn.cnn_capabilities() -> String
```

Report native CNN backend capabilities and reserved accelerator support.

## nn.cols

```text
nn.cols(value: Tensor) -> Int64
```

Return the tensor column count.

## nn.configure

```text
nn.configure(device: String, precision: String, policy: String) -> Unit
```

Configure this run or persistent session before placing data or building classifier plans. Devices: auto/cpu/mps/cuda. Preserve keeps requested Float64/Float32; MPS Float64 uses reported CPU fallback. Adapt lowers only when native precision is unavailable. Fast intentionally uses Float32, with no speed guarantee. Explicit unavailable accelerators fail. Existing tensors and model plans are unchanged. Time O(1) after bounded native initialization; auxiliary space O(1).

## nn.conv2d

```text
nn.conv2d(value: Tensor, weight: Tensor, bias: Tensor, stride: Int64 = 1, padding: Int64 = 0, groups: Int64 = 1, dilation: Int64 = 1) -> Tensor
nn.conv2d(model: CNNModel, outputs: Int64, kernel: Int64 = 3, stride: Int64 = 1, padding: Int64 = 0, groups: Int64 = 1, dilation: Int64 = 1) -> CNNModel
```

Apply grouped or dilated NCHW convolution with OIHW weights, or append a shape-inferred CNN convolution. Matching placement and precision are required.

## nn.convlstm

```text
nn.convlstm(channels: Int64, hidden: Int64, outputs: Int64 = 1, kernel: Int64 = 3, seed: Int64 = 42) -> RecurrentModel
```

Build spatial LSTM gates for [batch,time,channels,height,width] with channel-shared peepholes.

## nn.correct

```text
nn.correct(report: NeuralEvaluation) -> Int64
```

Return detached held-out correct. Samples count selected task positions; observations count the loss denominator. Accuracy is -1 when the objective is not classification.

## nn.cross_entropy

```text
nn.cross_entropy(logits: Tensor, targets: Tensor) -> Tensor
```

Return a differentiable 1 × 1 cross-entropy loss, averaged over rows. Supply raw logits and matching constant, exactly one-hot target rows.

## nn.cross_entropy_ids

```text
nn.cross_entropy_ids(logits: Tensor, targets: List, ignore_index: Int64) -> Tensor
```

Stable integer-target cross-entropy averaged over nonignored positions; native CPU and supported Metal/CUDA sequence execution preserve logical shapes and explicit dtype/device.

## nn.deepar

```text
nn.deepar(inputs: Int64, hidden: Int64, outputs: Int64 = 1, layers: Int64 = 1, seed: Int64 = 42) -> RecurrentModel
```

Build a Gaussian autoregressive LSTM. Pack causal lags and observed indicators with nn.deepar_inputs; pack training targets with nn.deepar_targets.

## nn.deepar_inputs

```text
nn.deepar_inputs(targets: Tensor, observed: Tensor, covariates: Tensor = default) -> Tensor
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

## nn.deepar_targets

```text
nn.deepar_targets(targets: Tensor, observed: Tensor) -> Tensor
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

## nn.dense

```text
nn.dense(model: CNNModel, outputs: Int64) -> CNNModel
```

Apply the native CNN dense operation with explicit immutable model state and inferred shapes.

```text
nn.dense(network: NeuralNetwork, inputs: Int64, outputs: Int64) -> NeuralNetwork
```

Append a fully connected layer and return a new network. inputs must match the preceding stage width. For a classifier, first inputs must match feature count and final outputs must match class count.

```text
nn.dense(network: NeuralNetwork, inputs: Int64, outputs: Int64, initialization: String) -> NeuralNetwork
```

Append a Dense layer with deterministic seeded, Xavier-uniform or He-uniform initialization and zero bias. No training occurs. Widths must match adjacent stages. Appending copies s stage descriptors: time and output descriptor space O(s), with s capped at 32. Parameter allocation is deferred until fit.

```text
nn.dense(network: NeuralNetwork, inputs: Int64, outputs: Int64, weights: Tensor, bias: Tensor) -> NeuralNetwork
```

Append a Dense layer using finite initial weights of shape inputs × outputs and bias of shape 1 × outputs. Inputs are copied and detached; later edits do not change the architecture.

## nn.detach

```text
nn.detach(value: Tensor) -> Tensor
```

Copy tensor values without retaining the differentiation graph.

## nn.device

```text
nn.device(model: RecurrentModel) -> String
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

```text
nn.device(model: GNNModel) -> String
```

Inspect native GNN device without fitting or changing its immutable numerical state.

```text
nn.device(model: CNNModel) -> String
```

Return the CNN actual selected device.

```text
nn.device(value: Tensor) -> String
```

Return actual tensor memory and execution placement: cpu, mps or cuda. Dev/Prod controls recording separately. Time O(1); auxiliary space O(1).

## nn.device_available

```text
nn.device_available(device: String) -> Bool
```

Check actual runtime availability for cpu, mps or cuda. A GPU backend must be compiled and a compatible device must be present. Known unavailable rocm/cluster return false; unknown names raise an error. Capability probes may initialize the native device context; no fallback is selected.

## nn.devices

```text
nn.devices() -> String
```

Describe compiled and actual runtime capabilities, including CPU provider and available accelerator devices. CPU and CUDA support Float64 and Float32; Metal/MPS supports Float32. The report identifies native initialization errors instead of promising execution from a physical GPU name alone.

## nn.diagram

```text
nn.diagram(model: RecurrentModel) -> String
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

```text
nn.diagram(model: GNNModel) -> String
```

Inspect native GNN diagram without fitting or changing its immutable numerical state.

```text
nn.diagram(model: CNNModel) -> String
```

Return the declared CNN architecture as Mermaid without running a forward pass.

## nn.divide

```text
nn.divide(left: Tensor, right: Tensor) -> Tensor
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

## nn.dropout

```text
nn.dropout(model: RecurrentModel, probability: Float64) -> RecurrentModel
```

Configure locked training dropout between stacked recurrent layers; reuse a sample’s mask across timesteps. Prediction disables it. This is distinct from Dense elementwise dropout.

```text
nn.dropout(model: GNNModel, probability: Float64) -> GNNModel
```

Configure training-only node-feature dropout. Full-topology replicas reuse the same node/update/layer addressed masks. Inference disables dropout.

```text
nn.dropout(model: CNNModel, probability: Float64 = 0.5) -> CNNModel
```

Apply the native CNN dropout operation with explicit immutable model state and inferred shapes.

```text
nn.dropout(network: NeuralNetwork, probability: Float64) -> NeuralNetwork
```

Append training-only elementwise inverted dropout. Finite probability in [0,1); 0.2 independently drops each activation with probability 20%, rather than selecting an exact count. Evaluation is identity. Control replay with the classifier dropout_seed; the initialization seed is separate.

```text
nn.dropout(value: Tensor, probability: Float64, seed: Int64, training: Bool) -> Tensor
```

Seeded inverted dropout with explicit train/eval state, independent of dev/prod. Probability is in [0,1). The same seed reproduces the same mask; change the seed between training calls. Native CPU, Metal and CUDA use the supported tensor precision.

## nn.dtype

```text
nn.dtype(model: RecurrentModel) -> String
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

```text
nn.dtype(model: GNNModel) -> String
```

Inspect native GNN dtype without fitting or changing its immutable numerical state.

```text
nn.dtype(model: CNNModel) -> String
```

Return the CNN configured compute precision.

```text
nn.dtype(value: Tensor) -> String
```

Return the Tensor storage precision: Float64 or Float32. Time O(1); auxiliary space O(1).

## nn.edges

```text
nn.edges(graph: GraphData) -> Int64
```

Return the immutable topology edges count; duplicate COO edges retain their multiplicity.

## nn.embedding

```text
nn.embedding(table: Tensor, ids: List, shape: List) -> Tensor
```

Gather trainable vocabulary rows using exact Int64 IDs. Output dimensions are ID shape plus table width. Repeated IDs accumulate gradients. CPU only.

## nn.evaluate

```text
nn.evaluate(model: GNNModel, graph: GraphData, features: Tensor, targets: Tensor, indices: List = List()) -> NeuralEvaluation
```

Evaluate selected supervised nodes or graph components with inference dropout disabled. Empty indices select all positions. Unselected labels never contribute to metrics; all neighbors remain in message passing.

```text
nn.evaluate(model: RecurrentModel, inputs: Tensor, targets: Tensor, batch: Int64 = 32, lengths: List = List()) -> NeuralEvaluation
```

Evaluate held-out sequences in bounded inference batches using valid objective counts; preserve parameters, optimizer counters, normalization and retained state.

```text
nn.evaluate(model: CNNModel, images: Tensor, targets: Tensor, batch: Int64 = 32) -> NeuralEvaluation
```

Evaluate held-out image batches using stored BatchNorm statistics and disabled dropout. Return detached loss and accuracy without changing training state.

## nn.execution

```text
nn.execution() -> String
```

Describe the configured profile: requested device, requested precision, policy, effective device, storage precision, compute precision, accumulation precision and reason. Actual Tensor dtype/device/backend remain separately inspectable. CPU Float32 uses Float32 storage with Float64 intermediate scalar/reduction arithmetic; reports distinguish it. Time O(1); bounded output space O(1).

## nn.execution_context

```text
nn.execution_context() -> ParallelContext
```

Resolve the active NN execution profile into a strict local Dense-training placement context. The default profile resolves CPU Float64; configured preserve/adapt/fast policies resolve before placement. Use with ml.fit(..., execution: context). Time O(1) after bounded backend initialization; descriptor space O(1).

```text
nn.execution_context(device: String, dtype: String) -> ParallelContext
```

Create a strict local Dense-training placement context: CPU/CUDA support Float64 and Float32, MPS supports Float32. Unavailable backends and MPS Float64 fail without an implicit downgrade. This context places neural training, not arbitrary repeat tasks. Time O(1) after bounded backend initialization; descriptor space O(1).

## nn.exp

```text
nn.exp(value: Tensor) -> Tensor
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

## nn.export_diagram

```text
nn.export_diagram(model: CNNModel, path: String) -> Unit
nn.export_diagram(model: RecurrentModel, path: String) -> Unit
nn.export_diagram(model: GNNModel, path: String) -> Unit
```

Export the declared neural architecture as a self-contained .svg or .html file without inference or training. Format completely before exclusively creating the destination; existing paths are refused and no external JavaScript is loaded.

## nn.feed_forward

```text
nn.feed_forward(input: Tensor, w_in: Tensor, b_in: Tensor, w_out: Tensor, b_out: Tensor) -> Tensor
```

Apply exact GELU((input × w_in)+b_in) × w_out+b_out to rank-two through rank-eight input, preserving leading dimensions and autograd. Normalization, dropout and residual addition remain explicit caller choices. Requires import aner.nn. Time O(leading_rows × (input_width×hidden_width+hidden_width×output_width)); graph space follows retained projections within native tensor/work limits.

## nn.fit

```text
nn.fit(model: RecurrentModel, inputs: Tensor, targets: Tensor, epochs: Int64 = 1, batch: Int64 = 32, rate: Float64 = 0.001, seed: Int64 = 42, optimizer: String = "adam", clip_norm: Float64 = 1.0, weight_decay: Float64 = 0.0, shuffle: Bool = true, lengths: List = List(), execution: ParallelContext = parallel.local()) -> RecurrentModel
```

Train an immutable recurrent snapshot with padding masks, global gradient clipping, Adam or SGD, deterministic shuffling and optional aner.parallel execution.

```text
nn.fit(model: GNNModel, graph: GraphData, features: Tensor, targets: Tensor, epochs: Int64 = 1, batch: Int64 = 32, rate: Float64 = 0.001, seed: Int64 = 42, optimizer: String = "adam", clip_norm: Float64 = 1.0, weight_decay: Float64 = 0.0, shuffle: Bool = true, indices: List = List(), execution: ParallelContext = parallel.local()) -> GNNModel
```

Train immutable sparse GNN snapshots with Adam or SGD. Each replica retains the complete graph and shards only supervised positions. Global observation-weighted gradients are reduced once; continued fit requires the same graph/data/mask/shuffle identity.

```text
nn.fit(model: CNNModel, images: Tensor, targets: Tensor, epochs: Int64 = 1, batch: Int64 = 32, rate: Float64 = 0.001, seed: Int64 = 42, optimizer: String = "adam", clip_norm: Float64 = 1.0, weight_decay: Float64 = 0.0, shuffle: Bool = true, execution: ParallelContext = parallel.local()) -> CNNModel
```

Train CNN images with Adam or SGD, explicit global gradient clipping, decoupled weight decay and deterministic sample shuffling. Compatible subsequent fits retain optimizer and epoch continuation. Explicit replicas preserve one global optimizer update and require frozen BatchNorm running statistics.

## nn.fit_chunk

```text
nn.fit_chunk(model: RecurrentModel, inputs: Tensor, targets: Tensor, state: RecurrentState, rate: Float64 = 0.001, optimizer: String = "adam", clip_norm: Float64 = 1.0, lengths: List = List()) -> RecurrentModel
```

Train one whole ordered batch with an explicit detached state boundary for truncated BPTT. The returned immutable model retains final carry and matching optimizer state.

## nn.flatten

```text
nn.flatten(model: CNNModel) -> CNNModel
```

Apply the native CNN flatten operation with explicit immutable model state and inferred shapes.

## nn.forecast

```text
nn.forecast(model: RecurrentModel, context: Tensor, last_target: Tensor, horizon: Int64, samples: Int64 = 100, seed: Int64 = 42) -> Tensor
nn.forecast(model: RecurrentModel, context: Tensor, last_target: Tensor, future_covariates: Tensor, samples: Int64 = 100, seed: Int64 = 42) -> Tensor
```

Sample Gaussian trajectories autoregressively using each sampled value as its next lag; returns [batch,samples,horizon,outputs].

## nn.freeze_backbone

```text
nn.freeze_backbone(model: CNNModel, frozen: Bool = true) -> CNNModel
```

Freeze backbone parameters and BatchNorm running statistics for head-only transfer learning.

## nn.freeze_batch_norm

```text
nn.freeze_batch_norm(model: CNNModel, frozen: Bool = true) -> CNNModel
```

Freeze BatchNorm running statistics while retaining trainable affine parameters. Explicitly required for replicated CNN batches.

## nn.gaussian_nll

```text
nn.gaussian_nll(distribution: Tensor, targets: Tensor, observed: Tensor) -> Tensor
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

## nn.gelu

```text
nn.gelu(model: CNNModel) -> CNNModel
```

Apply the native CNN gelu operation with explicit immutable model state and inferred shapes.

```text
nn.gelu(value: Tensor) -> Tensor
```

Apply exact erf-based GELU with native reverse-mode gradients. CPU only.

## nn.global_pool

```text
nn.global_pool(model: CNNModel) -> CNNModel
```

Apply the native CNN global pool operation with explicit immutable model state and inferred shapes.

## nn.gnn

```text
nn.gnn(inputs: Int64, hidden: Int64, outputs: Int64, architecture: String = "gcn", layers: Int64 = 2, seed: Int64 = 42) -> GNNModel
```

Build a native sparse GCN, mean GraphSAGE (sage), or trainable-epsilon GIN. Parameters initialize lazily; the default objective is node regression. Select classification explicitly before preparation. No dense adjacency is allocated.

## nn.grad

```text
nn.grad(value: Tensor) -> Tensor
```

Read the valid gradient from the most recent successful backward pass as a tensor.

## nn.graph

```text
nn.graph(nodes: Int64, sources: List, destinations: List, graph_ids: List = List()) -> GraphData
```

Create immutable directed sparse COO topology. Source/destination IDs are exact zero-based Int64 values; duplicates are separate messages. Optional contiguous component IDs declare disjoint graphs; cross-component edges fail.

## nn.graph_count

```text
nn.graph_count(graph: GraphData) -> Int64
```

Return the immutable topology graph_count count; duplicate COO edges retain their multiplicity.

## nn.gru

```text
nn.gru(inputs: Int64, hidden: Int64, outputs: Int64 = 1, layers: Int64 = 1, bidirectional: Bool = false, seed: Int64 = 42) -> RecurrentModel
```

Build a native batch-first GRU with explicit reset/update gates and detached streaming state.

## nn.head

```text
nn.head(model: CNNModel, classes: Int64) -> CNNModel
```

Append global spatial pooling when needed, then a class projection with raw logits.

## nn.initial_state

```text
nn.initial_state(model: RecurrentModel, batch: Int64) -> RecurrentState
```

Return zero detached per-layer/direction memories for a declared batch size; ConvLSTM spatial state is inferred by step(input).state().

## nn.item

```text
nn.item(value: Tensor) -> Float64
```

Extract a Float64 from a 1 × 1 tensor.

## nn.last_loss

```text
nn.last_loss(model: RecurrentModel) -> Float64
```

Return the latest retained finite measured recurrent training loss; this is not a held-out validation score.

```text
nn.last_loss(model: GNNModel) -> Float64
```

Return the latest finite training loss; this is separate from held-out evaluate().

```text
nn.last_loss(model: CNNModel) -> Float64
```

Return the most recently recorded native CNN training loss.

## nn.layer_norm

```text
nn.layer_norm(value: Tensor, gain: Tensor, bias: Tensor, epsilon: Float64) -> Tensor
```

Normalize the last axis with trainable gain and bias, each [width] or [1,width]. Epsilon must be finite and positive. CPU only.

## nn.load_cnn

```text
nn.load_cnn(path: String) -> CNNModel
```

Restore a native CNN checkpoint for portable inference or resumed training.

## nn.load_gnn

```text
nn.load_gnn(path: String) -> GNNModel
```

Load a bounded checked GNN checkpoint into portable CPU storage. Supply graph topology and preprocessing explicitly when resuming.

## nn.load_recurrent

```text
nn.load_recurrent(path: String) -> RecurrentModel
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

## nn.load_weights

```text
nn.load_weights(model: CNNModel, path: String) -> CNNModel
```

Import exact topology-compatible names and shapes from a local Safetensors file.

## nn.log

```text
nn.log(value: Tensor) -> Tensor
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

## nn.logits

```text
nn.logits(model: RecurrentModel, inputs: Tensor, lengths: List = List()) -> Tensor
```

Return detached task-shaped raw output values/scores with reset streaming state; classification probabilities are not applied automatically.

```text
nn.logits(model: GNNModel, graph: GraphData, features: Tensor) -> Tensor
```

Return detached node or graph output scores. Every layer uses complete sparse topology; graph tasks mean-pool disjoint components.

```text
nn.logits(model: CNNModel, images: Tensor) -> Tensor
```

Run native CNN evaluation and return detached [N,classes] logits using saved BatchNorm statistics.

## nn.loss

```text
nn.loss(model: CNNModel, images: Tensor, targets: Tensor, batch: Int64 = 32) -> Float64
```

Return held-out CNN cross-entropy from bounded evaluation batches without changing optimizer or normalization state.

```text
nn.loss(report: NeuralEvaluation) -> Float64
```

Return detached held-out loss. Samples count selected task positions; observations count the loss denominator. Accuracy is -1 when the objective is not classification.

## nn.loss_scale

```text
nn.loss_scale(model: RecurrentModel) -> Float64
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

```text
nn.loss_scale(model: CNNModel) -> Float64
```

Return the retained mixed-precision loss scaling factor.

## nn.lstm

```text
nn.lstm(inputs: Int64, hidden: Int64, outputs: Int64 = 1, layers: Int64 = 1, bidirectional: Bool = false, seed: Int64 = 42) -> RecurrentModel
```

Build a native batch-first LSTM with explicit detached streaming state and a positive forget bias.

## nn.masked_mean

```text
nn.masked_mean(input: Tensor, mask: Tensor) -> Tensor
```

Pool nonpadding tokens to [batch,width] with zero gradient at excluded positions. No causal restriction or attention weighting is added. Mask validation may inspect mask data; activation data remains on its execution backend. Requires import aner.nn. Time O(batch×time×width); graph space O(batch×time×width) within native tensor/work limits.

## nn.masked_softmax

```text
nn.masked_softmax(scores: Tensor, mask: Tensor, causal: Bool, offset: Int64) -> Tensor
```

Normalize the last score axis over allowed keys. A detached 0/1 mask broadcasts to scores. Causality permits key <= query + offset; empty rows fail. CPU only.

## nn.matmul

```text
nn.matmul(a: Tensor, b: Tensor) -> Tensor
```

Multiply matching-device, matching-dtype row-major matrices m × k and k × n. Time O(m k n), result space O(m n), plus graph validation O(G) when differentiable. CPU Float64 allows 50,000,000 multiply-add terms; GPU Float64 and CPU/GPU Float32 allow 1,000,000,000. Execution uses the selected native CPU or available GPU provider; operands are never implicitly moved or promoted.

## nn.max_pool2d

```text
nn.max_pool2d(value: Tensor, kernel: Int64, stride: Int64 = 0, padding: Int64 = 0) -> Tensor
nn.max_pool2d(model: CNNModel, kernel: Int64 = 2, stride: Int64 = 2, padding: Int64 = 0) -> CNNModel
```

Apply the native CNN max pool2d operation with explicit immutable model state and inferred shapes.

## nn.maximum

```text
nn.maximum(left: Tensor, right: Tensor) -> Tensor
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

## nn.mean

```text
nn.mean(value: Tensor) -> Tensor
```

Return the differentiable mean of all tensor elements as a 1 × 1 tensor.

## nn.memory

```text
nn.memory() -> String
```

Return JSON counters for native Tensor host/device buffers and observed peaks. These counters omit source datasets, runtime objects, vendor workspaces and whole-process RSS; report those separately. O(1) time and bounded output.

## nn.mlp

```text
nn.mlp(inputs: Int64, hidden: List, outputs: Int64, seed: Int64) -> NeuralNetwork
```

Build an immutable Dense MLP with Xavier weights, zero biases, ReLU after each hidden Dense, and raw output logits. Hidden widths must be positive Int64 values, such as List(300,100). Dense seed is seed+layer. Time/descriptor space O(layers); parameter initialization occurs during fitting.

## nn.mse

```text
nn.mse(prediction: Tensor, target: Tensor) -> Tensor
```

Return a differentiable 1 × 1 mean squared error tensor. Shapes must match; squared differences are averaged over all rows × columns. This function does not apply softmax.

## nn.multiply

```text
nn.multiply(a: Tensor, b: Tensor) -> Tensor
```

Multiply two tensors element by element; shapes must match.

## nn.nodes

```text
nn.nodes(graph: GraphData) -> Int64
```

Return the immutable topology nodes count; duplicate COO edges retain their multiplicity.

## nn.objective

```text
nn.objective(report: NeuralEvaluation) -> String
```

Return detached held-out objective. Samples count selected task positions; observations count the loss denominator. Accuracy is -1 when the objective is not classification.

## nn.observations

```text
nn.observations(report: NeuralEvaluation) -> Int64
```

Return detached held-out observations. Samples count selected task positions; observations count the loss denominator. Accuracy is -1 when the objective is not classification.

## nn.on

```text
nn.on(model: RecurrentModel, device: String = "auto", precision: String = "Float32") -> RecurrentModel
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

```text
nn.on(model: GNNModel, device: String = "auto", precision: String = "Float32") -> GNNModel
```

Place native sparse GNN tensors on an available CPU, MPS or CUDA provider. MPS supports Float32; CPU/CUDA support Float32 and Float64.

```text
nn.on(model: CNNModel, device: String = "auto", precision: String = "Float32") -> CNNModel
```

Return a CNN with explicit device and precision. Auto selects an available native accelerator; unsupported requests fail with capability diagnostics.

## nn.optimizer

```text
nn.optimizer(name: String, rate: Float64) -> Optimizer
```

Create keyed SGD or Adam state; rate must be finite and positive, representable in actual parameter precision. Adam beta1=.9, beta2=.999, epsilon=1e-8. Initialization O(1); resident moments allocate on first keyed update.

## nn.overlap_gradients

```text
nn.overlap_gradients(model: CNNModel, bucket_bytes: Int64) -> CNNModel
```

[experimental] See the research methods reference for input, output and backend requirements.

## nn.parameter

```text
nn.parameter(model: RecurrentModel, name: String) -> Tensor
```

Return a detached copy of the named recurrent parameter; arbitrary automatic field registration is not performed.

```text
nn.parameter(model: GNNModel, name: String) -> Tensor
```

Return a detached named GNN parameter without exposing mutable optimizer storage.

```text
nn.parameter(model: CNNModel, name: String) -> Tensor
```

Return an independent detached named CNN parameter for inspection.

```text
nn.parameter(value: Tensor) -> Tensor
```

Create a trainable parameter leaf from tensor values. Use nn.backward before requesting gradients or applying nn.sgd.

## nn.parameter_count

```text
nn.parameter_count(model: RecurrentModel) -> Int64
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

```text
nn.parameter_count(model: GNNModel) -> Int64
```

Return the GNN parameter_count count without changing the snapshot.

```text
nn.parameter_count(model: CNNModel) -> Int64
```

Return the architecture parameter count without allocating weights.

## nn.parameter_names

```text
nn.parameter_names(model: RecurrentModel) -> List
```

Return exact registered recurrent parameter names for explicit detached inspection.

```text
nn.parameter_names(model: GNNModel) -> List
```

Return exact registered sparse GNN parameter names.

```text
nn.parameter_names(model: CNNModel) -> List
```

List exact named parameters for local weight import and inspection.

## nn.performance

```text
nn.performance(model: RecurrentModel, amp: String = "off", matmul: String = "strict", collectives: String = "auto") -> RecurrentModel
```

Declare CUDA GEMM AMP and strict/TF32 compute plus MPI/NCCL collective policy. Float32 master weights and moments are retained.

```text
nn.performance(model: GNNModel, collectives: String = "auto") -> GNNModel
```

Declare auto, mpi or nccl gradient collectives. Native full-precision gather/scatter message passing preserves graph neighbors in every replica.

```text
nn.performance(model: CNNModel, amp: String = "off", matmul: String = "strict", collectives: String = "auto") -> CNNModel
```

Declare explicit CUDA compute and collective policies without allocating weights. AMP uses Float32 parameter/storage with fp16 or bf16 GEMM compute; strict/tf32 controls Float32 GEMM. Unsupported execution fails rather than changing backend. Collective choices are auto, nccl or mpi.

## nn.performance_summary

```text
nn.performance_summary(model: RecurrentModel) -> String
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

```text
nn.performance_summary(model: GNNModel) -> String
```

Inspect native GNN performance_summary without fitting or changing its immutable numerical state.

```text
nn.performance_summary(model: CNNModel) -> String
```

Describe the requested CNN compute/collective policies, loss scaling and optimizer-attempt counters.

## nn.place

```text
nn.place(value: Tensor) -> Tensor
```

Apply the configured execution profile to Tensor data, converting and transferring once as required. Call before nn.parameter when dtype changes. Matching dtype preserves its graph through transfer; changing dtype on an existing differentiation graph fails. CPU/CUDA support Float64/Float32; MPS Float64 preserve runs on CPU, adapt runs MPS Float32. Reports and warnings identify actual execution. Time O(n), result space O(n) when conversion/transfer is needed; identical dtype/device share O(1) storage.

## nn.predict

```text
nn.predict(model: RecurrentModel, inputs: Tensor, lengths: List = List()) -> Tensor
```

Return detached task-shaped regression values or argmax class IDs. Right-padding is masked using explicit lengths; prediction starts with reset state.

```text
nn.predict(model: GNNModel, graph: GraphData, features: Tensor) -> Tensor
```

Return zero-based class IDs [positions,1] or regression values [positions,outputs], according to the declared task.

```text
nn.predict(model: CNNModel, images: Tensor) -> Tensor
```

Run CNN evaluation and return zero-based predicted class IDs.

## nn.prepare

```text
nn.prepare(model: RecurrentModel) -> RecurrentModel
```

Initialize lazy recurrent parameters once without fitting; repeated inference can reuse the resident immutable model.

```text
nn.prepare(model: GNNModel) -> GNNModel
```

Initialize and retain native GNN weights without fitting. Reuse the returned immutable snapshot for inference.

```text
nn.prepare(model: CNNModel) -> CNNModel
```

Initialize a lazy CNN once and return an immutable resident model. Use for repeated inference before training; fitted or loaded models already retain initialized weights.

## nn.probabilities

```text
nn.probabilities(model: GNNModel, graph: GraphData, features: Tensor) -> Tensor
```

Return detached normalized class probabilities for a classification task. Regression requests fail.

```text
nn.probabilities(model: RecurrentModel, inputs: Tensor, lengths: List = List()) -> Tensor
```

Return detached class probabilities with padded positions zeroed, dropout disabled and retained streaming state preserved.

```text
nn.probabilities(model: CNNModel, images: Tensor) -> Tensor
```

Run CNN evaluation and return detached class probabilities.

## nn.random

```text
nn.random(rows: Int64, cols: Int64, seed: Int64, scale: Float64) -> Tensor
```

Create a deterministic rows × cols tensor with uniform values in [-scale, scale).

## nn.read_images

```text
nn.read_images(model: CNNModel, path: String, samples: Int64) -> Tensor
```

Read exact-size raw little-endian NCHW Float32 or Float64 image data under this model's input geometry, precision and Tensor budget. No decoding, resizing, normalization or augmentation occurs.

## nn.reciprocal

```text
nn.reciprocal(value: Tensor) -> Tensor
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

## nn.relu

```text
nn.relu(model: CNNModel) -> CNNModel
```

Apply the native CNN relu operation with explicit immutable model state and inferred shapes.

```text
nn.relu(value: NeuralNetwork) -> NeuralNetwork
```

Append a relu activation stage and return a new network.

```text
nn.relu(value: Tensor) -> Tensor
```

Apply relu element by element to a tensor.

## nn.require_device

```text
nn.require_device(device: String) -> Unit
```

Require an available cpu, mps or cuda device before allocating or training. An uncompiled backend, missing compatible device or initialization failure raises an error without fallback. rocm and cluster remain unavailable. Unknown names fail.

## nn.reset

```text
nn.reset(optimizer: Optimizer) -> Unit
```

Clear all keyed optimizer moments and counters. Existing parameters are unchanged. Time O(keys+p) for releasing retained state.

## nn.reset_memory_peaks

```text
nn.reset_memory_peaks() -> Unit
```

Reset native Tensor buffer peaks to currently retained allocations; does not release or modify tensors. O(1).

## nn.reset_optimizer

```text
nn.reset_optimizer(model: CNNModel) -> CNNModel
nn.reset_optimizer(model: GNNModel) -> GNNModel
```

Begin a new fitting phase, retaining learned weights and lifetime updates while clearing optimizer moments, epoch continuation and training-data fingerprint.

```text
nn.reset_optimizer(model: RecurrentModel) -> RecurrentModel
```

Begin a new training phase with the same learned weights and lifetime update counts, clearing optimizer moments and dataset/epoch continuation.

## nn.reset_state

```text
nn.reset_state(model: RecurrentModel) -> RecurrentModel
```

Return an immutable model with retained carry cleared; parameters and optimizer history remain intact.

## nn.rnn

```text
nn.rnn(inputs: Int64, hidden: Int64, outputs: Int64 = 1, layers: Int64 = 1, bidirectional: Bool = false, seed: Int64 = 42) -> RecurrentModel
```

Build a native batch-first tanh RNN with fused sequence input projection.

## nn.rows

```text
nn.rows(value: Tensor) -> Int64
```

Return the tensor row count.

## nn.samples

```text
nn.samples(report: NeuralEvaluation) -> Int64
```

Return detached held-out samples. Samples count selected task positions; observations count the loss denominator. Accuracy is -1 when the objective is not classification.

## nn.save

```text
nn.save(model: RecurrentModel, path: String) -> Unit
```

Save versioned weights, optimizer, precision policy, counters and retained state for continuation.

```text
nn.save(model: GNNModel, path: String) -> Unit
```

Exclusively create a checked GNN checkpoint retaining architecture, weights, optimizer moments, counters and training continuation identity.

```text
nn.save(model: CNNModel, path: String) -> Unit
```

Exclusively create a versioned native CNN checkpoint preserving architecture, trained parameters, BatchNorm buffers, optimizer and shuffle state.

## nn.scale

```text
nn.scale(value: Tensor, factor: Float64) -> Tensor
```

Multiply every tensor element by a scalar factor.

## nn.segment_sum

```text
nn.segment_sum(values: Tensor, segment_ids: List, segments: Int64) -> Tensor
```

Sum rank-two rows into exact Int64 segments. Repeated IDs accumulate; empty segments are zero. Native CPU/MPS/CUDA backward gathers segment gradients without a host activation fallback.

## nn.sequence_targets

```text
nn.sequence_targets(series: Tensor, window: Int64, horizon: Int64 = 1, stride: Int64 = 1) -> Tensor
```

Build detached aligned future targets for sequence_windows. Retain the same window/horizon/stride and fit preprocessing on training data only.

## nn.sequence_windows

```text
nn.sequence_windows(series: Tensor, window: Int64, horizon: Int64 = 1, stride: Int64 = 1) -> Tensor
```

Build detached chronological [windows,time,features] inputs from a rank-two series. Horizon and stride control aligned future supervision; split chronologically before constructing windows.

## nn.sequential

```text
nn.sequential(seed: Int64) -> NeuralNetwork
```

Create an empty immutable sequential network with a deterministic initialization seed. Append Dense and activation stages before creating a classifier.

## nn.sgd

```text
nn.sgd(parameter: Tensor, rate: Float64) -> Tensor
```

Return a new parameter with value − rate × gradient. The input must be a parameter leaf with a valid gradient from nn.backward. Assign the result back to your parameter for the next step. For p values, time O(p) and output space O(p); the returned leaf does not retain the prior forward graph.

## nn.sigmoid

```text
nn.sigmoid(value: NeuralNetwork) -> NeuralNetwork
```

Append a sigmoid activation stage and return a new network.

```text
nn.sigmoid(value: Tensor) -> Tensor
```

Apply sigmoid element by element to a tensor.

## nn.skipped_updates

```text
nn.skipped_updates(model: RecurrentModel) -> Int64
```

Return mixed-precision overflow attempts that did not update model parameters.

```text
nn.skipped_updates(model: CNNModel) -> Int64
```

Return skipped optimizer updates caused by nonfinite mixed-precision gradients.

## nn.softmax

```text
nn.softmax(value: Tensor) -> Tensor
```

Apply a numerically stable softmax independently to each row, producing class probabilities.

## nn.softplus

```text
nn.softplus(value: Tensor) -> Tensor
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

## nn.sqrt

```text
nn.sqrt(value: Tensor) -> Tensor
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

## nn.state

```text
nn.state(model: RecurrentModel) -> RecurrentState
nn.state(result: RecurrentOutput) -> RecurrentState
```

Return detached retained or final recurrent state.

## nn.step

```text
nn.step(model: RecurrentModel, inputs: Tensor, state: RecurrentState = default, lengths: List = List()) -> RecurrentOutput
```

Evaluate a sequence using explicit/retained detached state and return values plus a new detached final state; no gradient crosses this boundary.

## nn.subtract

```text
nn.subtract(a: Tensor, b: Tensor) -> Tensor
```

Subtract b from a element by element; shapes must match.

## nn.summary

```text
nn.summary(model: RecurrentModel) -> String
```

Native recurrent operation with explicit immutable state, checked shapes, placement and precision.

```text
nn.summary(model: GNNModel) -> String
```

Inspect native GNN summary without fitting or changing its immutable numerical state.

```text
nn.summary(report: NeuralEvaluation) -> String
```

Return detached held-out summary. Samples count selected task positions; observations count the loss denominator. Accuracy is -1 when the objective is not classification.

```text
nn.summary(model: CNNModel) -> String
```

Describe CNN topology, parameter count, execution policy and retained training state.

```text
nn.summary(network: NeuralNetwork) -> String
```

Describe a network topology, deterministic initialization seed, and explicit initial parameter policy; no training occurs.

```text
nn.summary(network: Optimizer) -> String
```

Describe the keyed optimizer algorithm, rate, registered slots, and update counts. Time/output O(keys).

## nn.synchronize

```text
nn.synchronize(device: String) -> Unit
```

Wait for previously submitted work on the selected device and surface native errors. CPU is immediate. Use synchronization before and after GPU timing; it changes observation timing, not Tensor values. Waiting time depends on queued work; auxiliary space O(1).

## nn.tanh

```text
nn.tanh(value: NeuralNetwork) -> NeuralNetwork
```

Append a tanh activation stage and return a new network.

```text
nn.tanh(value: Tensor) -> Tensor
```

Apply tanh element by element to a tensor.

## nn.task

```text
nn.task(model: RecurrentModel, task: String) -> RecurrentModel
```

Select regression, classification, sequence_regression or sequence_classification with an explicit output contract.

```text
nn.task(model: GNNModel, task: String) -> GNNModel
```

Select node_classification, node_regression, graph_classification or graph_regression before preparation. Graph objectives mean-pool each disjoint component.

## nn.to

```text
nn.to(value: Tensor, device: String) -> Tensor
```

Place a Tensor on a required device with graph preserved. Same-device requests share storage in O(1) time and space; different-device transfers cost O(n) time and O(n) destination storage and preserve differentiation through the transfer. CPU and CUDA preserve Float64 or Float32; Metal/MPS requires Float32. Unavailable strict devices fail without fallback. Host reads and transfer completion synchronize device work.

## nn.train_step

```text
nn.train_step(model: CNNModel, images: Tensor, targets: Tensor, rate: Float64 = 0.001, optimizer: String = "adam", clip_norm: Float64 = 1.0, weight_decay: Float64 = 0.0, execution: ParallelContext = parallel.local()) -> CNNModel
```

Train one complete independent image batch while retaining optimizer moments and successful update counters. Use for explicit data loaders and learning-rate schedules.

```text
nn.train_step(model: RecurrentModel, inputs: Tensor, targets: Tensor, rate: Float64 = 0.001, optimizer: String = "adam", clip_norm: Float64 = 1.0, weight_decay: Float64 = 0.0, lengths: List = List(), execution: ParallelContext = parallel.local()) -> RecurrentModel
```

Train one independent global sequence batch while retaining optimizer moments and successful update counters. Use fit_chunk for ordered streaming state.

```text
nn.train_step(model: GNNModel, graph: GraphData, features: Tensor, targets: Tensor, rate: Float64 = 0.001, optimizer: String = "adam", clip_norm: Float64 = 1.0, weight_decay: Float64 = 0.0, indices: List = List(), execution: ParallelContext = parallel.local()) -> GNNModel
```

Train one independent graph/supervision batch while retaining Adam moments and counters across changing graphs, data or masks. Replicas keep full graph topology.

## nn.transpose

```text
nn.transpose(value: Tensor) -> Tensor
```

Swap the rows and columns of a tensor.

## nn.update

```text
nn.update(optimizer: Optimizer, parameter: Tensor, key: String) -> Tensor
```

Replace a parameter leaf using its valid gradient; retain the returned Tensor. Each stable nonempty key owns its own step and resident moments; shape, dtype and device must remain consistent. Aliases share optimizer state. Time O(p), additional state O(p); Adam keeps two moment buffers. Failed updates retain prior state.

## nn.updates

```text
nn.updates(model: RecurrentModel) -> Int64
```

Return successful optimizer updates retained by the recurrent model.

```text
nn.updates(model: GNNModel) -> Int64
```

Return the GNN updates count without changing the snapshot.

```text
nn.updates(model: CNNModel) -> Int64
```

Return the number of optimizer updates retained by this immutable CNN snapshot.

## nn.value

```text
nn.value(tensor: Tensor, row: Int64, column: Int64) -> Float64
```

Read a tensor element using zero-based row and column indices.

## nn.values

```text
nn.values(result: RecurrentOutput) -> Tensor
```

Return detached task-shaped raw recurrent output values. Classification argmax belongs to predict(), not values().

## nn.vision

```text
nn.vision(architecture: String, classes: Int64 = 1000, seed: Int64 = 42) -> CNNModel
```

Build a native model-zoo architecture with a custom class count. Local weight import is explicit; construction downloads nothing.

## nn.with_state

```text
nn.with_state(model: RecurrentModel, state: RecurrentState) -> RecurrentModel
```

Return a model carrying validated detached recurrent state; cell, layers, directions, batch, dtype and device must agree.

## nn.xavier

```text
nn.xavier(rows: Int64, cols: Int64, seed: Int64) -> Tensor
```

Return detached CPU Float64 weights uniformly in ±sqrt(6/(rows+cols)), using the same SplitMix64 initializer as Xavier Dense. Time and storage O(rows×cols). Apply .place() before creating a parameter.

## nn.xlstm

```text
nn.xlstm(inputs: Int64, hidden: Int64, outputs: Int64 = 1, variant: String = "slstm", layers: Int64 = 1, seed: Int64 = 42) -> RecurrentModel
```

Build stabilized scalar-memory slstm or matrix-memory mlstm cells. One memory head; no claim of reproducing the full paper block stack.

## nn.zeros

```text
nn.zeros(rows: Int64, cols: Int64) -> Tensor
```

Create a rows × cols tensor filled with zero.
