# gen in Aner 0.1.3

Requirements vary by model and operation. Pretrained training requires the appropriate optional build and local weights.

`import aner.gen`

## gen.averaged_parameter

```text
gen.averaged_parameter(model: ScientificModel, name: String) -> Tensor
```

Inspect detached inference EMA parameters on a trained EMA-configured scientific model. The ordinary parameter getter retains raw optimizer weights; predict_noise(training:true) also uses the raw weights.

## gen.baseline

```text
gen.baseline(model: LanguageModel) -> String
```

Describe the uniform-token baseline using this model's actual tokenizer vocabulary.

```text
gen.baseline() -> String
```

Native gen.baseline accessor; see the generative workflow reference for bounds and contracts.

## gen.calibrate_diffusion

```text
gen.calibrate_diffusion(model: ScientificModel, training: ScientificData, samples_per_timestep: Int64, seed: Int64, ridge: Float64) -> ScientificModel
```

Fit a bounded affine epsilon residual correction and reverse covariance on independent forward-noise folds from exact bound training records, sampling clean records independently with replacement. Preserves NN weights/optimizer; effective prediction and sampling use the correction while loss remains the raw NN objective.

## gen.calibrate_diffusion_gaussian

```text
gen.calibrate_diffusion_gaussian(model: ScientificModel, training: ScientificData) -> ScientificModel
```

Fit an explicit affine conditional-Gaussian closure from bound clean training moments. Exact Gaussian DDPM score, reverse covariance and terminal prior bypass the nonlinear noisy-field NN. Preserves raw NN weights/objective for resume; fitted moments and assumptions are checkpointed.

## gen.calibrate_diffusion_neural

```text
gen.calibrate_diffusion_neural(model: ScientificModel, training: ScientificData, draws: Int64, seed: Int64) -> ScientificModel
```

Fit a terminal affine moment transport from bound training fields and independent generated probes. The neural denoiser remains active at every diffusion step; clean covariance support and the mass tangent constrain the transport. Draws repeat the complete training condition design. Calibrates first and second moments; nonlinear distribution shape remains learned by the neural chain.

```text
gen.calibrate_diffusion_neural(model: ScientificModel, training: ScientificData, draws: Int64, seed: Int64, strength: Float64) -> ScientificModel
```

Blend the terminal covariance correction within the learned clean support. Strength must be finite in [0,1]: zero projects into clean support; one retains full moment matching. Smaller values regularize finite-data variance correction while retaining mean correction and mass conservation. No general variance-improvement guarantee.

## gen.calibrate_diffusion_variance

```text
gen.calibrate_diffusion_variance(model: ScientificModel, training: ScientificData, samples_per_timestep: Int64, seed: Int64) -> ScientificModel
```

Fit bounded reverse Gaussian covariance from frozen-denoiser errors on the exact bound training data only; preserves weights and optimizer, stores seed/budget/provenance and is invalidated by further updates.

## gen.causal_text

```text
gen.causal_text(model: PretrainedModel, documents: List, role: String, context: Int64) -> TrainingData
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.checkpoint

```text
gen.checkpoint(job: TrainingJob, path: String) -> Unit
```

Publish training state at a committed safe boundary. A checkpoint includes optimizer/data/random continuation state, unlike adapter export.

## gen.checkpoints

```text
gen.checkpoints(plan: TrainingPlan, directory: String, every: Int64) -> TrainingPlan
```

Return an independent plan with checkpoint output and cadence. Checkpoints publish only at committed optimizer-update boundaries; existing files are not replaced.

## gen.completed

```text
gen.completed(result: TrainingResult) -> Bool
```

Whether all planned updates completed.

## gen.completed_steps

```text
gen.completed_steps(job: TrainingJob) -> Int64
```

Read the global committed optimizer-update count; a resumed job includes its saved update history.

## gen.conserve_mass

```text
gen.conserve_mass(fields: Tensor, target_mass: Tensor, dx: Float64, dy: Float64) -> Tensor
```

Differentiable least-norm interior correction to per-field [batch,1] mass targets; all existing boundary values are preserved. Exactness follows device precision.

## gen.decoder

```text
gen.decoder(codec: Tokenizer, context: Int64, width: Int64, heads: Int64, layers: Int64, seed: Int64) -> LanguageModel
gen.decoder(codec: Tokenizer, context: Int64, width: Int64, heads: Int64, layers: Int64, seed: Int64, dropout: Float64) -> LanguageModel
```

Create a configurable pre-norm decoder using the selected native execution profile with learned positions, multihead attention, GELU and tied embeddings. Optional dropout defaults to zero.

## gen.device

```text
gen.device(model: ScientificModel) -> String
```

Return actual native scientific parameter placement or precision.

```text
gen.device(model: LanguageModel) -> String
```

Return the actual native parameter device.

## gen.device_supported

```text
gen.device_supported(device: String, dtype: String) -> Bool
```

Check availability of the complete native sequence operation suite. CPU Float64/Float32 and Metal Float32; no hidden CPU fallback.

## gen.diffusion_covariance

```text
gen.diffusion_covariance(model: ScientificModel) -> Tensor
```

Inspect detached CPU Float64 [steps,interior_sites,interior_sites] reverse covariance, including the mass tangent projection when constrained; bounded to 65 physical interior coordinates and one million elements.

## gen.diffusion_model

```text
gen.diffusion_model(rows: Int64, cols: Int64, condition_size: Int64, width: Int64, diffusion_steps: Int64, beta_start: Float64, beta_end: Float64, seed: Int64) -> ScientificModel
```

Create a conditional small-field epsilon denoiser and DDPM schedule with hard zero Dirichlet boundaries.

## gen.diffusion_noise

```text
gen.diffusion_noise(clean: Tensor, noise: Tensor, schedule: Tensor, timesteps: List) -> Tensor
```

Apply the exact forward DDPM reparameterization on the input device with explicit supplied noise.

## gen.diffusion_reverse

```text
gen.diffusion_reverse(noisy: Tensor, predicted_epsilon: Tensor, innovation: Tensor, schedule: Tensor, timesteps: List) -> Tensor
```

Apply the DDPM posterior mean and variance with explicit innovation; timestep zero has no innovation contribution.

```text
gen.diffusion_reverse(noisy: Tensor, predicted_epsilon: Tensor, innovation: Tensor, schedule: Tensor, timesteps: List, variance_table: Tensor) -> Tensor
```

Native DDPM reverse step with detached CPU Float64 [steps,1] variances, including optional positive final-step variance. Gradients flow through state, epsilon and innovation.

## gen.diffusion_schedule

```text
gen.diffusion_schedule(steps: Int64, beta_start: Float64, beta_end: Float64) -> Tensor
```

Construct canonical CPU Float64 beta, alpha, cumulative-alpha columns for a linear DDPM schedule.

## gen.diffusion_variance

```text
gen.diffusion_variance(model: ScientificModel) -> Tensor
```

Return detached CPU Float64 [steps,1] mean effective reverse variances: posterior defaults or the trace of the fitted covariance divided by stochastic degrees of freedom.

## gen.dtype

```text
gen.dtype(model: ScientificModel) -> String
```

Return actual native scientific parameter placement or precision.

```text
gen.dtype(model: LanguageModel) -> String
```

Return the actual native parameter precision.

## gen.field_data

```text
gen.field_data(values: Tensor, conditions: Tensor, role: String) -> ScientificData
```

Snapshot small [records,rows,cols] fields and conditions; field models require exact zero Dirichlet edges.

## gen.field_elliptic_residual

```text
gen.field_elliptic_residual(fields: Tensor, forcing: Tensor, kx_faces: Tensor, ky_faces: Tensor, reaction: Tensor, dx: Float64, dy: Float64) -> Tensor
```

Native interior -div(K grad fields)+reaction*fields-forcing. Full nodal fields/forcing/reaction and staggered face coefficients; coefficient batch1 may broadcast. Same resident device/dtype, differentiable all operands; coefficient signs are algebraic inputs.

## gen.field_laplacian

```text
gen.field_laplacian(fields: Tensor, dx: Float64, dy: Float64) -> Tensor
```

Differentiable anisotropic five-point interior Laplacian [batch,rows-2,cols-2], with native gradients through every neighboring field value including boundaries.

## gen.field_mass

```text
gen.field_mass(fields: Tensor, dx: Float64, dy: Float64) -> Tensor
```

Differentiable trapezoidal field integral, returning [batch,1] on the same device and dtype.

## gen.field_statistics

```text
gen.field_statistics(fields: Tensor, dx: Float64, dy: Float64) -> Dictionary
```

Observe field mass, edge gradient energy, boundary errors and interior Laplacian RMS; these metrics do not guarantee conservation.

## gen.fine_tune

```text
gen.fine_tune(model: LanguageModel, corpus: TokenCorpus, steps: Int64, batch: Int64, rate: Float64, seed: Int64) -> LanguageModel
```

Start a fresh optimizer run on new training data, preserving weights, trainable selection and cumulative lineage. Resume continues the same run.

```text
gen.fine_tune(model: LanguageModel, corpus: TokenCorpus, steps: Int64, batch: Int64, rate: Float64, seed: Int64, clip_norm: Float64, warmup_steps: Int64, weight_decay: Float64) -> LanguageModel
```

Fine-tune with a fresh Adam optimizer and explicit clipping, warmup and decay policy; preserve prior document provenance.

## gen.fine_tune_plan

```text
gen.fine_tune_plan(model: LanguageModel, training: TokenCorpus, validation: TokenCorpus, steps: Int64, batch: Int64, rate: Float64, seed: Int64) -> TrainingPlan
gen.fine_tune_plan(model: LanguageModel, training: TokenCorpus, validation: TokenCorpus, steps: Int64, batch: Int64, rate: Float64, seed: Int64, clip_norm: Float64, warmup_steps: Int64, weight_decay: Float64) -> TrainingPlan
```

Prepare bounded native training on immutable corpora without starting a worker. Fine-tuning begins a fresh optimizer run and retains parent/model/data lineage. Resource estimates are admission information, not total process-memory guarantees.

## gen.fingerprint

```text
gen.fingerprint(model: ScientificModel) -> String
gen.fingerprint(model: ScientificData) -> String
```

Inspect bounded scientific state or its complete canonical SHA256 identity.

```text
gen.fingerprint(model: LanguageModel) -> String
```

Return a SHA256 identity covering complete model and continuation state.

## gen.freeze

```text
gen.freeze(model: LanguageModel, names: List) -> LanguageModel
```

Freeze exact registered names and begin a new run with reset optimizer/counters. Frozen tensors receive no gradients, updates or decay.

## gen.generate

```text
gen.generate(model: LanguageModel, prompt: List, max_new_tokens: Int64, temperature: Float64, top_k: Int64, top_p: Float64, seed: Int64, use_cache: Bool = true) -> List
```

Return new Int64 IDs, including EOS on termination. Native inference prefills the prompt and reuses call-local layer keys/values by default. Set use_cache=false to recompute prefixes. Identical sampling policy and strict context bound; cache state is never saved or shared between requests.

## gen.generate_batch

```text
gen.generate_batch(model: LanguageModel, prompts: List, max_new_tokens: List, temperature: Float64, top_k: Int64, top_p: Float64, seeds: List, use_cache: Bool = true, cuda_graph: Bool = false) -> List
gen.generate_batch(model: LanguageModel, prompts: List, max_new_tokens: Int64, temperature: Float64, top_k: Int64, top_p: Float64, seeds: List, use_cache: Bool = true, cuda_graph: Bool = false) -> List
```

Return one List of new Int64 IDs per prompt, in input order. Prompts are Lists of Int64; budgets are one per row or a shared Int64; seeds always contain one Int64 per row. Empty prompts use BOS; EOS and each output budget independently stop a row. CUDA cached execution packs active rows with shared weights; CPU/Metal use a portable reference. use_cache=false recomputes prefixes. cuda_graph=true requests bounded CUDA decode replay and requires cached CUDA execution; capture/setup remains part of each request and short decode windows may run eagerly. Strict row context and bounded aggregate KV/work apply.

## gen.import_gpt2

```text
gen.import_gpt2(directory: String, context: Int64) -> LanguageModel
```

Import the supported bounded GPT2LMHeadModel from local config.json, model.safetensors, vocab.json and merges.txt. Retain a declared position prefix; reject unsupported architecture variants.

## gen.import_model

```text
gen.import_model(path: String) -> PretrainedModel
gen.import_model(path: String, device: String) -> PretrainedModel
gen.import_model(path: String, device: String, max_memory_bytes: Int64) -> PretrainedModel
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.import_nf4

```text
gen.import_nf4(path: String, double_quant: Bool, max_memory_bytes: Int64, device: String) -> PretrainedModel
gen.import_nf4(path: String) -> PretrainedModel
gen.import_nf4(path: String, double_quant: Bool) -> PretrainedModel
gen.import_nf4(path: String, double_quant: Bool, max_memory_bytes: Int64) -> PretrainedModel
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.last_checkpoint

```text
gen.last_checkpoint(job: TrainingJob) -> String
```

Read the most recently completed checkpoint path, or an empty String.

## gen.last_loss

```text
gen.last_loss(model: ScientificModel) -> Float64
```

Return the last scientific training batch loss before its update.

```text
gen.last_loss(model: LanguageModel) -> Float64
```

Return the final training batch loss evaluated before its parameter update.

## gen.load

```text
gen.load(path: String, device: String) -> LanguageModel
```

Load complete native checkpoints directly onto a supported requested device. Exact resume requires recorded precision, backend and implementation.

```text
gen.load(path: String) -> LanguageModel
```

Load a validated bounded native checkpoint onto CPU using its saved precision; resume checks the saved CPU backend identity.

## gen.load_adapter

```text
gen.load_adapter(base: LanguageModel, path: String) -> LanguageModel
```

Attach a validated adapter to its exact matching native base. A full model checkpoint is required for exact optimizer resume.

## gen.load_pretrained_checkpoint

```text
gen.load_pretrained_checkpoint(directory: String) -> PretrainedModel
gen.load_pretrained_checkpoint(directory: String, device: String) -> PretrainedModel
gen.load_pretrained_checkpoint(directory: String, device: String, max_memory_bytes: Int64) -> PretrainedModel
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.load_scientific

```text
gen.load_scientific(path: String) -> ScientificModel
gen.load_scientific(path: String, device: String) -> ScientificModel
```

Load a validated bounded scientific checkpoint onto CPU or an explicitly supported device.

## gen.logits

```text
gen.logits(model: LanguageModel, ids: List, batch: Int64, length: Int64, training: Bool) -> Tensor
```

Return native decoder logits; training=true exposes connected parameter gradients for custom objectives, false creates no gradient graph.

## gen.lora

```text
gen.lora(model: LanguageModel, targets: List, rank: Int64, alpha: Float64, seed: Int64) -> LanguageModel
```

Attach native LoRA factors to named block projections. Freeze the base; effective weight is W + (alpha/rank) A B, initially identical to the base.

## gen.loss

```text
gen.loss(model: ScientificModel, corpus: ScientificData) -> Float64
gen.loss(model: ScientificModel, corpus: ScientificData, seed: Int64) -> Float64
```

Evaluate teacher-forced Gaussian NLL or explicit-seed diffusion denoising loss on the declared partition.

```text
gen.loss(model: LanguageModel, corpus: TokenCorpus) -> Float64
```

Compute token-weighted next-token loss, scoring each document transition once. Reject overlap with training documents for held-out roles.

## gen.memory_estimate

```text
gen.memory_estimate(model: LanguageModel, batch: Int64, length: Int64, training: Bool) -> Dictionary
```

Return conservative numeric-buffer components, total_bytes, graph_elements, fits and reason. fits checks native tensor/work/graph limits, not physical RAM.

## gen.memory_summary

```text
gen.memory_summary(model: LanguageModel, batch: Int64, length: Int64, training: Bool) -> String
```

Explain native weight/gradient/Adam/activation/attention/index/temporary estimates and checked limits.

```text
gen.memory_summary(plan: TrainingPlan) -> String
```

Describe native numeric-buffer memory estimates and excluded overhead.

## gen.merge_lora

```text
gen.merge_lora(model: LanguageModel) -> LanguageModel
```

Merge adapter deltas into detached inference weights. Use fine_tune for an explicit new training run.

## gen.model

```text
gen.model(result: TrainingResult) -> LanguageModel
```

Read the completed or safely stopped model snapshot.

## gen.parameter

```text
gen.parameter(model: ScientificModel, name: String) -> Tensor
```

Inspect a named native scientific parameter for custom objectives and gradient checks.

```text
gen.parameter(model: LanguageModel, name: String) -> Tensor
```

Get a named parameter handle for inspection or custom objectives; frozen weights are detached constants. Tied embeddings have one registered identity.

## gen.parameter_names

```text
gen.parameter_names(model: ScientificModel) -> List
```

List native scientific parameter identities.

```text
gen.parameter_names(model: LanguageModel) -> List
```

Native gen.parameter_names accessor; see the generative workflow reference for bounds and contracts.

## gen.perplexity

```text
gen.perplexity(model: LanguageModel, corpus: TokenCorpus) -> Float64
```

Native gen.perplexity accessor; see the generative workflow reference for bounds and contracts.

## gen.poisson_residual

```text
gen.poisson_residual(fields: Tensor, forcing: Tensor, dx: Float64, dy: Float64) -> Float64
```

Measure interior RMS of minus the five-point Laplacian minus supplied forcing with declared grid spacing.

## gen.predict_noise

```text
gen.predict_noise(model: ScientificModel, noisy: Tensor, conditions: Tensor, timesteps: List, training: Bool) -> Tensor
```

Predict epsilon for per-record diffusion timesteps 0..steps-1; preserve the native differentiation graph in training mode.

## gen.predict_series

```text
gen.predict_series(model: ScientificModel, history: Tensor, conditions: Tensor, training: Bool) -> Tensor
```

Predict next-step conditional means; training=true exposes native parameter gradients.

## gen.pretrained_checkpoint

```text
gen.pretrained_checkpoint(model: PretrainedModel, directory: String) -> Unit
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_completed

```text
gen.pretrained_completed(model: PretrainedModel) -> Bool
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_device

```text
gen.pretrained_device(model: PretrainedModel) -> String
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_fine_tune

```text
gen.pretrained_fine_tune(model: PretrainedModel, training: TrainingData, validation: TrainingData, steps: Int64, micro_batch: Int64, accumulation: Int64, rate: Float64, seed: Int64) -> PretrainedModel
gen.pretrained_fine_tune(model: PretrainedModel, training: TrainingData, validation: TrainingData, steps: Int64, micro_batch: Int64, accumulation: Int64, rate: Float64, seed: Int64, clip_norm: Float64, weight_decay: Float64) -> PretrainedModel
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_fine_tune_plan

```text
gen.pretrained_fine_tune_plan(model: PretrainedModel, training: TrainingData, validation: TrainingData, steps: Int64, micro_batch: Int64, accumulation: Int64, rate: Float64, seed: Int64) -> PretrainedPlan
gen.pretrained_fine_tune_plan(model: PretrainedModel, training: TrainingData, validation: TrainingData, steps: Int64, micro_batch: Int64, accumulation: Int64, rate: Float64, seed: Int64, clip_norm: Float64, weight_decay: Float64) -> PretrainedPlan
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_fingerprint

```text
gen.pretrained_fingerprint(model: PretrainedModel) -> String
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_job_checkpoint

```text
gen.pretrained_job_checkpoint(job: PretrainedJob, directory: String) -> Unit
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_job_last_checkpoint

```text
gen.pretrained_job_last_checkpoint(job: PretrainedJob) -> String
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_job_status

```text
gen.pretrained_job_status(job: PretrainedJob) -> String
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_job_steps

```text
gen.pretrained_job_steps(job: PretrainedJob) -> Int64
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_job_stop

```text
gen.pretrained_job_stop(job: PretrainedJob) -> Unit
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_job_trained_tokens

```text
gen.pretrained_job_trained_tokens(job: PretrainedJob) -> Int64
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_job_wait

```text
gen.pretrained_job_wait(job: PretrainedJob) -> PretrainedResult
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_lora

```text
gen.pretrained_lora(model: PretrainedModel, targets: List) -> PretrainedModel
gen.pretrained_lora(model: PretrainedModel, targets: List, rank: Int64, alpha: Float64, seed: Int64) -> PretrainedModel
gen.pretrained_lora(model: PretrainedModel) -> PretrainedModel
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_lora_fa

```text
gen.pretrained_lora_fa(model: PretrainedModel) -> PretrainedModel
gen.pretrained_lora_fa(model: PretrainedModel, targets: List) -> PretrainedModel
gen.pretrained_lora_fa(model: PretrainedModel, targets: List, rank: Int64, alpha: Float64, seed: Int64) -> PretrainedModel
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_loss

```text
gen.pretrained_loss(model: PretrainedModel, data: TrainingData) -> Float64
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_memory_summary

```text
gen.pretrained_memory_summary(model: PretrainedModel) -> String
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_method

```text
gen.pretrained_method(model: PretrainedModel) -> String
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_nf4

```text
gen.pretrained_nf4(model: PretrainedModel) -> PretrainedModel
gen.pretrained_nf4(model: PretrainedModel, double_quant: Bool) -> PretrainedModel
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_parameter_names

```text
gen.pretrained_parameter_names(model: PretrainedModel) -> List
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_plan_checkpoints

```text
gen.pretrained_plan_checkpoints(plan: PretrainedPlan, directory: String, every: Int64) -> PretrainedPlan
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_plan_memory_summary

```text
gen.pretrained_plan_memory_summary(plan: PretrainedPlan) -> String
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_plan_start

```text
gen.pretrained_plan_start(plan: PretrainedPlan) -> PretrainedJob
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_plan_summary

```text
gen.pretrained_plan_summary(plan: PretrainedPlan) -> String
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_qlora

```text
gen.pretrained_qlora(model: PretrainedModel) -> PretrainedModel
gen.pretrained_qlora(model: PretrainedModel, targets: List) -> PretrainedModel
gen.pretrained_qlora(model: PretrainedModel, targets: List, rank: Int64, alpha: Float64, seed: Int64) -> PretrainedModel
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_result_completed

```text
gen.pretrained_result_completed(result: PretrainedResult) -> Bool
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_result_error

```text
gen.pretrained_result_error(result: PretrainedResult) -> String
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_result_model

```text
gen.pretrained_result_model(result: PretrainedResult) -> PretrainedModel
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_result_status

```text
gen.pretrained_result_status(result: PretrainedResult) -> String
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_result_steps

```text
gen.pretrained_result_steps(result: PretrainedResult) -> Int64
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_result_summary

```text
gen.pretrained_result_summary(result: PretrainedResult) -> String
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_result_trained_tokens

```text
gen.pretrained_result_trained_tokens(result: PretrainedResult) -> Int64
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_result_validation_loss

```text
gen.pretrained_result_validation_loss(result: PretrainedResult) -> Float64
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_resume

```text
gen.pretrained_resume(model: PretrainedModel, training: TrainingData, validation: TrainingData, steps: Int64) -> PretrainedModel
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_resume_plan

```text
gen.pretrained_resume_plan(model: PretrainedModel, training: TrainingData, validation: TrainingData, steps: Int64) -> PretrainedPlan
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_rs_lora

```text
gen.pretrained_rs_lora(model: PretrainedModel) -> PretrainedModel
gen.pretrained_rs_lora(model: PretrainedModel, targets: List) -> PretrainedModel
gen.pretrained_rs_lora(model: PretrainedModel, targets: List, rank: Int64, alpha: Float64, seed: Int64) -> PretrainedModel
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_save_adapter

```text
gen.pretrained_save_adapter(model: PretrainedModel, directory: String) -> String
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_save_model

```text
gen.pretrained_save_model(model: PretrainedModel, path: String) -> Unit
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_steps

```text
gen.pretrained_steps(model: PretrainedModel) -> Int64
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_storage

```text
gen.pretrained_storage(model: PretrainedModel) -> String
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_summary

```text
gen.pretrained_summary(model: PretrainedModel) -> String
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_tinylora

```text
gen.pretrained_tinylora(model: PretrainedModel) -> PretrainedModel
gen.pretrained_tinylora(model: PretrainedModel, targets: List) -> PretrainedModel
gen.pretrained_tinylora(model: PretrainedModel, targets: List, rank: Int64, parameters: Int64, seed: Int64, sharing: String) -> PretrainedModel
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_to

```text
gen.pretrained_to(model: PretrainedModel, device: String) -> PretrainedModel
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_trainable_parameters

```text
gen.pretrained_trainable_parameters(model: PretrainedModel) -> List
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_trained_tokens

```text
gen.pretrained_trained_tokens(model: PretrainedModel) -> Int64
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_training_profile

```text
gen.pretrained_training_profile(model: PretrainedModel) -> String
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_validation_loss

```text
gen.pretrained_validation_loss(model: PretrainedModel) -> Float64
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.pretrained_with_training_profile

```text
gen.pretrained_with_training_profile(model: PretrainedModel, precision: String, optimizer: String, nf4_kernel: String) -> PretrainedModel
gen.pretrained_with_training_profile(model: PretrainedModel, precision: String, optimizer: String, nf4_kernel: String, page_bytes: Int64) -> PretrainedModel
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.quantize_model

```text
gen.quantize_model(source: String, output: String, format: String) -> Unit
gen.quantize_model(source: String, output: String, format: String, max_memory_bytes: Int64) -> Unit
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.request_stop

```text
gen.request_stop(job: TrainingJob) -> Unit
```

Request cooperative stop at a supported safe training boundary; this does not immediately interrupt every accelerator kernel.

## gen.resume

```text
gen.resume(model: ScientificModel, corpus: ScientificData, steps: Int64) -> ScientificModel
```

Resume identical scientific data, optimizer policy, sampling streams, execution backend and implementation.

```text
gen.resume(model: LanguageModel, corpus: TokenCorpus, steps: Int64) -> LanguageModel
```

Continue the saved optimizer, dropout and data cursor using the identical training corpus and CPU backend.

## gen.resume_plan

```text
gen.resume_plan(path: String, training: TokenCorpus, validation: TokenCorpus, steps: Int64) -> TrainingPlan
```

Prepare exact continuation from a compatible training checkpoint and immutable corpora. Data, numerical policy and implementation compatibility are validated; adapter files alone are not resumable checkpoints.

## gen.role

```text
gen.role(value: ScientificData) -> String
```

Return the scientific data partition role.

## gen.sample_fields

```text
gen.sample_fields(model: ScientificModel, conditions: Tensor, seed: Int64) -> Tensor
```

Run seeded DDPM sampling with posterior or fitted full reverse covariance and zero Dirichlet edges. A sufficiently noisy terminal schedule is required.

## gen.sample_series

```text
gen.sample_series(model: ScientificModel, conditions: Tensor, prefix: Tensor, new_steps: Int64, seed: Int64) -> Tensor
```

Generate native conditional Gaussian trajectories; returns only new steps, excluding the supplied lag prefix.

## gen.samples

```text
gen.samples(value: ScientificData) -> Int64
```

Return the number of independent trajectories or field records.

## gen.save

```text
gen.save(model: ScientificModel, path: String) -> Unit
```

Publish a checksummed scientific checkpoint including optimizer, data provenance and noise streams; destination must be new.

```text
gen.save(model: LanguageModel, path: String) -> Unit
```

Atomically publish a new checksummed checkpoint with architecture, weights, Adam moments, tokenizer identity, lineage, cursor and random-stream policy.

## gen.save_adapter

```text
gen.save_adapter(model: LanguageModel, path: String) -> Unit
```

Publish a new checksummed adapter artifact with factors, target shapes, scaling, tokenizer, lineage and exact base-weight identity.

```text
gen.save_adapter(result: TrainingResult, path: String) -> Unit
```

Publish adapter factors and exact compatible base identity to a new artifact path. Adapter publication requires an adapted model; it does not save optimizer continuation.

## gen.save_model

```text
gen.save_model(result: TrainingResult, path: String) -> Unit
```

Publish the resulting complete model checkpoint to a new artifact path. Adapter publication requires an adapted model; it does not save optimizer continuation.

## gen.scientific_memory

```text
gen.scientific_memory(model: ScientificModel, batch: Int64, training: Bool) -> Dictionary
```

Estimate scientific model numeric buffers and checked native resource admission for a training or prediction batch.

## gen.scored_tokens

```text
gen.scored_tokens(corpus: TokenCorpus) -> Int64
```

Native gen.scored_tokens accessor; see the generative workflow reference for bounds and contracts.

## gen.series_data

```text
gen.series_data(values: Tensor, conditions: Tensor, role: String) -> ScientificData
```

Snapshot nondimensional [records,time,channels] series and per-record conditions with explicit training/validation/test role.

## gen.series_model

```text
gen.series_model(channels: Int64, history: Int64, condition_size: Int64, width: Int64, innovation_sigma: Float64, seed: Int64) -> ScientificModel
```

Create a conditional native autoregressive MLP mean with explicit fixed Gaussian innovation scale.

## gen.series_spectrum

```text
gen.series_spectrum(values: Tensor) -> Tensor
```

Return averaged one-sided demeaned periodograms with Parseval normalization; explicit bounded CPU observation.

## gen.series_statistics

```text
gen.series_statistics(values: Tensor, lag: Int64) -> Dictionary
```

Observe population moments, per-trajectory demeaned biased autocorrelation and low-frequency power on detached numeric series.

## gen.start

```text
gen.start(plan: TrainingPlan) -> TrainingJob
```

Start a bounded local native training job. It never enrolls a computer or contacts a training network.

## gen.status

```text
gen.status(job: TrainingJob) -> String
```

Read job state.

## gen.steps

```text
gen.steps(model: ScientificModel) -> Int64
```

Return scientific optimizer updates or scored training objective rows.

```text
gen.steps(model: LanguageModel) -> Int64
```

Native gen.steps accessor; see the generative workflow reference for bounds and contracts.

## gen.summary

```text
gen.summary(model: ScientificModel) -> String
gen.summary(model: ScientificData) -> String
```

Inspect bounded scientific state or its complete canonical SHA256 identity.

```text
gen.summary(model: LanguageModel) -> String
```

Native gen.summary accessor; see the generative workflow reference for bounds and contracts.

```text
gen.summary(plan: TrainingPlan) -> String
```

Describe the immutable training plan.

```text
gen.summary(result: TrainingResult) -> String
```

Describe training outcome and lineage.

## gen.supervised_csv

```text
gen.supervised_csv(model: PretrainedModel, path: String, input: String, target: String, role: String, context: Int64) -> TrainingData
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.to

```text
gen.to(model: ScientificModel, device: String, dtype: String) -> ScientificModel
```

Return a scientific model on the declared supported device/dtype while retaining model and optimizer provenance; an identical profile is a no-op and does not reset training.

```text
gen.to(model: LanguageModel, device: String, dtype: String) -> LanguageModel
```

Explicitly transfer and/or convert a native model. A changed placement or precision starts a fresh optimizer run; matching requests retain state.

## gen.tokenizer

```text
gen.tokenizer(model: LanguageModel) -> Tokenizer
```

Recover the exact complete tokenizer stored in a model checkpoint.

## gen.train

```text
gen.train(model: ScientificModel, corpus: ScientificData, steps: Int64, batch: Int64, rate: Float64, seed: Int64) -> ScientificModel
gen.train(model: ScientificModel, corpus: ScientificData, steps: Int64, batch: Int64, rate: Float64, seed: Int64, clip_norm: Float64, warmup_steps: Int64, weight_decay: Float64) -> ScientificModel
```

Train native scientific objectives with deterministic data/noise streams and complete Adam continuation state.

```text
gen.train(model: LanguageModel, corpus: TokenCorpus, steps: Int64, batch: Int64, rate: Float64, seed: Int64) -> LanguageModel
```

Return a newly trained model with Adam moments and deterministic document-window schedule. Only training-role data is accepted. Save all state with gen.save.

```text
gen.train(model: LanguageModel, corpus: TokenCorpus, steps: Int64, batch: Int64, rate: Float64, seed: Int64, clip_norm: Float64, warmup_steps: Int64, weight_decay: Float64) -> LanguageModel
```

Configure global gradient clipping (zero disables), linear warmup and decoupled matrix weight decay. Complete optimizer/data/schedule state is retained for exact resume.

## gen.trainable_parameters

```text
gen.trainable_parameters(model: LanguageModel) -> List
```

List exact trainable parameter names, including active LoRA factors.

## gen.trained_samples

```text
gen.trained_samples(model: ScientificModel) -> Int64
```

Return scientific optimizer updates or scored training objective rows.

## gen.trained_tokens

```text
gen.trained_tokens(model: LanguageModel) -> Int64
```

Native gen.trained_tokens accessor; see the generative workflow reference for bounds and contracts.

```text
gen.trained_tokens(job: TrainingJob) -> Int64
```

Read cumulative scored training tokens, including saved history when resuming.

## gen.training_available

```text
gen.training_available() -> Bool
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.training_backend

```text
gen.training_backend() -> String
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.training_data_examples

```text
gen.training_data_examples(data: TrainingData) -> Int64
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.training_data_fingerprint

```text
gen.training_data_fingerprint(data: TrainingData) -> String
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.training_data_scored_tokens

```text
gen.training_data_scored_tokens(data: TrainingData) -> Int64
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.training_data_summary

```text
gen.training_data_summary(data: TrainingData) -> String
```

Native optional dense-Llama model training and deployment. Explicit local artifacts and immutable source handles; no Python runtime or implicit network. See GEN_PRETRAINED.md for capabilities, resource limits and checkpoint/export semantics.

## gen.unfreeze

```text
gen.unfreeze(model: LanguageModel, names: List) -> LanguageModel
```

Unfreeze exact registered names and begin a new run with reset optimizer/counters. Retain cumulative data provenance.

## gen.validation_loss

```text
gen.validation_loss(result: TrainingResult) -> Float64
```

Read held-out token-weighted validation loss.

## gen.wait

```text
gen.wait(job: TrainingJob) -> TrainingResult
```

Wait for terminal state and obtain a result, or report the training failure.

## gen.with_diffusion_ema

```text
gen.with_diffusion_ema(model: ScientificModel, decay: Float64) -> ScientificModel
```

Configure exponential parameter averaging before diffusion training. Native resident updates average post-update weights; inference, generation, and calibration use the average, while optimizer weights and Adam state remain available for exact continuation. Decay must be finite in (0,1) and representable in model precision.

## gen.with_diffusion_schedule_features

```text
gen.with_diffusion_schedule_features(model: ScientificModel) -> ScientificModel
```

Configure native schedule-aware time inputs before diffusion training: sqrt cumulative alpha, sqrt one-minus-alpha, and endpoint-normalized log-SNR. Uses the same three input slots and initialization as legacy fraction/sin/cos features; checkpoints preserve the choice.

## gen.with_diffusion_sobolev_loss

```text
gen.with_diffusion_sobolev_loss(model: ScientificModel, dx: Float64, dy: Float64, laplacian_weight: Float64) -> ScientificModel
```

Configure native derivative-matching for an untrained diffusion model. A dimensionless Laplacian penalty matches the selected epsilon or velocity denoising errors; zero weight preserves its base loss. Mass and loss geometry must agree.

## gen.with_diffusion_velocity_prediction

```text
gen.with_diffusion_velocity_prediction(model: ScientificModel) -> ScientificModel
```

Configure a native velocity target on an untrained diffusion model. Public predict_noise, covariance calibration and sampling continue to use epsilon; supports optional mass conservation and derivative matching.

```text
gen.with_diffusion_velocity_prediction(model: ScientificModel, loss_weighting: String) -> ScientificModel
```

Select velocity prediction with explicit loss weighting: velocity uses uniform velocity error; epsilon scales velocity error by sqrt(cumulative alpha), retaining epsilon-equivalent timestep weighting and native epsilon inference/calibration.

## gen.with_mass_constraint

```text
gen.with_mass_constraint(model: ScientificModel, condition_index: Int64, scale: Float64, offset: Float64, dx: Float64, dy: Float64) -> ScientificModel
```

Configure an untrained diffusion model with total mass = scale * condition[index] + offset; train and sample in the zero-Dirichlet fixed-mass subspace.

## gen.with_parameter

```text
gen.with_parameter(model: ScientificModel, name: String, value: Tensor) -> ScientificModel
```

Replace a shape/device/precision-matching scientific initialization before training.

```text
gen.with_parameter(model: LanguageModel, name: String, value: Tensor) -> LanguageModel
```

Replace a matching CPU Float64 initialization tensor before training; trained optimizer state is never silently reset.
