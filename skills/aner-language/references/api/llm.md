# llm in Aner 0.1.3

Provider calls need a configured service. Native model inference needs an engine-enabled build and local weights.

`import aner.llm`

## llm.cache_write_input_tokens

```text
llm.cache_write_input_tokens(response: LLMResponse) -> Int64
```

Read reported cache-write input tokens; this is a subset of input_tokens, not an additional count. -1 means unavailable and zero means a reported zero. Does not request cache creation. Time and auxiliary space O(1).

## llm.cached_input_tokens

```text
llm.cached_input_tokens(response: LLMResponse) -> Int64
```

Read reported cache-read input tokens; this is a subset of input_tokens, not an additional count. -1 means unavailable and zero means a reported zero. Does not enable caching. Time and auxiliary space O(1).

## llm.chat

```text
llm.chat(model: LLMModel, messages: List) -> LLMResponse
llm.chat(model: LLMModel, messages: List, max_tokens: Int64) -> LLMResponse
llm.chat(model: LLMModel, messages: List, max_tokens: Int64, temperature: Float64) -> LLMResponse
llm.chat(model: LLMModel, messages: List, max_tokens: Int64, temperature: Float64, seed: Int64) -> LLMResponse
```

Run native inference locally or on the model's explicitly connected worker. Ordinary models are stateless; supported explicit sessions retain KV. Default output budget is 512, temperature 0.0 and seed 0. Uses the model template and strict context admission; supply full history. Remote inference and sampling stay on the worker; failures do not replay or fall back.

```text
llm.chat(client: LLMClient, messages: List) -> LLMResponse
```

Send a nonempty List containing only LLMMessage values, in supplied order. Default maximum output is 512 tokens and temperature is omitted. No implicit conversation history. Client work and temporary space O(q + r); inference/network time are backend dependent.

```text
llm.chat(client: LLMClient, messages: List, max_tokens: Int64) -> LLMResponse
```

Chat with explicit ordered typed messages and positive output-token budget. Payloads are bounded to 1 MiB request and 8 MiB response; provider context limits still apply. Client work and temporary space O(q + r), excluding provider inference and network wait.

```text
llm.chat(client: LLMClient, messages: List, max_tokens: Int64, temperature: Float64) -> LLMResponse
```

Chat with explicit typed messages, output-token budget and sampling temperature. Synchronous result; no streaming, tools or automatic retry. Client work and temporary space O(q + r), excluding provider inference and network wait.

## llm.client

```text
llm.client(provider: String, model: String) -> LLMClient
```

Create an immutable native LLM client without a key for Ollama or vLLM only. Ollama uses http://127.0.0.1:11434; vLLM uses http://127.0.0.1:8000/v1. OpenAI, OpenRouter, Anthropic and Gemini require a key: SecretRef overload at construction. No network request occurs. Time and descriptor space O(b) for configuration bytes b.

```text
llm.client(provider: String, model: String, endpoint: String) -> LLMClient
```

Create an Ollama or vLLM client with an explicit provider base URL and no credential reference. OpenAI, OpenRouter, Anthropic and Gemini require a key overload. HTTP permits loopback only; nonlocal endpoints require verified HTTPS. Does not follow redirects or silently select another provider. Time and descriptor space O(b).

```text
llm.client(provider: String, model: String, key: SecretRef) -> LLMClient
```

Create a client using the provider default endpoint and an opaque credential reference. OpenAI uses https://api.openai.com/v1 (Responses); OpenRouter uses https://openrouter.ai/api/v1 (chat completions); Anthropic uses https://api.anthropic.com/v1 (Messages); Gemini uses https://generativelanguage.googleapis.com/v1 (Interactions, store:false). The key is resolved only when executing a request; construction performs no inference or credential export. Time and descriptor space O(b).

```text
llm.client(provider: String, model: String, endpoint: String, key: SecretRef) -> LLMClient
```

Create a client with explicit provider, model, endpoint and opaque credential reference. Verified TLS is required for nonlocal transport. Time and descriptor space O(b).

```text
llm.client(provider: String, model: String, timeout_ms: Int64) -> LLMClient
```

Create an Ollama or vLLM client using its provider default endpoint and an explicit total timeout without a credential reference. OpenAI, OpenRouter, Anthropic and Gemini require a key overload. No request is sent. Time and descriptor space O(b).

```text
llm.client(provider: String, model: String, key: SecretRef, timeout_ms: Int64) -> LLMClient
```

Create a client with its provider default endpoint, opaque credential reference and explicit total timeout. No request is sent. Time and descriptor space O(b).

```text
llm.client(provider: String, model: String, endpoint: String, timeout_ms: Int64) -> LLMClient
```

Create an Ollama or vLLM client with an explicit endpoint and bounded request timeout without a credential reference. OpenAI, OpenRouter, Anthropic and Gemini require a key overload. Default timeout is 120000 ms; maximum is 600000 ms. No request is sent. Time and descriptor space O(b).

```text
llm.client(provider: String, model: String, endpoint: String, key: SecretRef, timeout_ms: Int64) -> LLMClient
```

Create a fully configured immutable client with an opaque credential reference and bounded total request timeout. No network request is sent. Time and descriptor space O(b).

## llm.close

```text
llm.close(model: LLMModel) -> Unit
```

Idempotently close this model lease and aliases to new requests without a network request. Active work retains resources until safe completion. A remote worker connection remains owned until remote_disconnect, which invalidates all its model handles.

## llm.complete

```text
llm.complete(model: LLMModel, prompt: String) -> LLMResponse
llm.complete(model: LLMModel, prompt: String, max_tokens: Int64) -> LLMResponse
llm.complete(model: LLMModel, prompt: String, max_tokens: Int64, temperature: Float64) -> LLMResponse
llm.complete(model: LLMModel, prompt: String, max_tokens: Int64, temperature: Float64, seed: Int64) -> LLMResponse
```

Run raw native completion without a chat template, locally or on the model's explicitly connected worker. Defaults are 512 output tokens, temperature 0.0 and seed 0. Prompt and output budget must fit context. Continuous batching does not support this operation; remote failure is not replayed.

## llm.context

```text
llm.context(model: LLMModel) -> Int64
```

Read admitted context capacity. Does not send a network request.

## llm.device

```text
llm.device(model: LLMModel) -> String
```

Read actual resolved device placement. Does not send a network request.

## llm.devices

```text
llm.devices() -> String
```

Read local devices and the inventory retained from an explicitly connected remote worker handshake as JSON. No network discovery, request or weight loading occurs.

## llm.fetch_artifact

```text
llm.fetch_artifact(url: String, path: String, sha256: String, bytes: Int64) -> String
```

Acquire an explicit HTTPS artifact pinned by its SHA-256 and size. Verify an existing local copy in place or publish a new file after validation. Returns a JSON receipt.

## llm.fingerprint

```text
llm.fingerprint(model: LLMModel) -> String
```

Read the effective model fingerprint, including adapter identity. Does not send a network request.

## llm.finish_reason

```text
llm.finish_reason(response: LLMResponse) -> String
```

Read the provider completion reason. An output budget or provider policy may end generation before the intended answer is complete. Time and bounded output space O(n).

## llm.generate

```text
llm.generate(model: LLMModel, prompt: String) -> LLMResponse
llm.generate(model: LLMModel, prompt: String, max_tokens: Int64) -> LLMResponse
llm.generate(model: LLMModel, prompt: String, max_tokens: Int64, temperature: Float64) -> LLMResponse
llm.generate(model: LLMModel, prompt: String, max_tokens: Int64, temperature: Float64, seed: Int64) -> LLMResponse
```

Run native inference locally or on the model's explicitly connected worker. Ordinary models are stateless; supported explicit sessions retain KV. Default output budget is 512, temperature 0.0 and seed 0. Uses the model template and strict context admission; supply full history. Remote inference and sampling stay on the worker; failures do not replay or fall back.

```text
llm.generate(client: LLMClient, prompt: String) -> LLMResponse
```

Send one user prompt and return a detached native response. Default output budget is 512 tokens; temperature is omitted. Synchronous request, no streaming, redirects, automatic retry, tools or conversation memory. Client request assembly/parse work O(q + r), temporary space O(q + r) for bounded request/response bytes; inference and network time depend on the provider.

```text
llm.generate(client: LLMClient, prompt: String, max_tokens: Int64) -> LLMResponse
```

Generate with an explicit positive maximum output-token budget. The provider tokenizer and context window remain authoritative. One bounded synchronous request; no automatic retry. Client work and temporary space O(q + r), excluding provider inference and network wait.

```text
llm.generate(client: LLMClient, prompt: String, max_tokens: Int64, temperature: Float64) -> LLMResponse
```

Generate with explicit output-token budget and sampling temperature. Unsupported provider settings fail without switching providers. One synchronous request; no automatic retry. Client work and temporary space O(q + r), excluding provider inference and network wait.

## llm.input_tokens

```text
llm.input_tokens(response: LLMResponse) -> Int64
```

Read normalized provider input usage, including cache-read and cache-write tokens when reported separately by Anthropic; all three Anthropic categories must be reported or this normalized count is unavailable. Token accounting belongs to the selected provider tokenizer; -1 means unavailable; missing usage is not zero. Time and auxiliary space O(1).

## llm.inspect

```text
llm.inspect(path: String) -> String
```

Inspect a local supported model artifact without allocating resident model weights. Does not download a model or contact a service. Artifact validation and identity work depend on file size.

## llm.load

```text
llm.load(path: String) -> LLMModel
llm.load(path: String, context: Int64) -> LLMModel
llm.load(path: String, context: Int64, device: String) -> LLMModel
```

Load a supported local model with a private native inference engine. Default context is 4096 and device is auto; report resolved placement with model.device(). No network fetch or provider fallback. Weight loading, memory and time depend on the artifact and backend.

```text
llm.load(path: String, context: Int64, device: String, kv_cache_type: String) -> LLMModel
```

Load with an explicit f16 or q8_0 KV cache type and automatic Flash Attention. Quantized KV requires compatible backend support. No model download or service fallback.

```text
llm.load(path: String, context: Int64, device: String, kv_cache_type: String, flash_attention: String) -> LLMModel
```

Load with an explicit f16 or q8_0 KV type and Flash Attention policy auto, on or off. Configuration is fixed for the model and its sessions; incompatible settings fail.

## llm.load_fitted

```text
llm.load_fitted(path: String) -> LLMModel
llm.load_fitted(path: String, context: Int64) -> LLMModel
llm.load_fitted(path: String, context: Int64, device: String) -> LLMModel
llm.load_fitted(path: String, context: Int64, device: String, kv_cache_type: String) -> LLMModel
llm.load_fitted(path: String, context: Int64, device: String, kv_cache_type: String, flash_attention: String) -> LLMModel
llm.load_fitted(path: String, context: Int64, device: String, kv_cache_type: String, flash_attention: String, gpu_budget_mib: Int64) -> LLMModel
llm.load_fitted(path: String, context: Int64, device: String, kv_cache_type: String, flash_attention: String, gpu_budget_mib: Int64, ram_budget_mib: Int64) -> LLMModel
llm.load_fitted(path: String, context: Int64, device: String, kv_cache_type: String, flash_attention: String, gpu_budget_mib: Int64, ram_budget_mib: Int64, reserve_mib: Int64) -> LLMModel
```

Load a supported GGUF with planned placement and one validated shared context. Local devices use this machine; a connected remote selector verifies a persistent cache hit or uploads local bytes and loads the complete engine on its worker. Fixed profiles reject memory-expanding builders. auto may select CPU; unavailable explicit devices fail. No cross-host layer sharding.

## llm.load_summary

```text
llm.load_summary(model: LLMModel) -> String
```

Read the original base weight-owner load profile as JSON: metadata, both complete SHA256 passes, resident loading and total nanosecond durations. Derived leases retain this read-only record after closure; adapter admission is excluded. No model load or network request occurs.

## llm.memory_summary

```text
llm.memory_summary(model: LLMModel) -> String
```

Read cached native memory diagnostics and accounting scope without a network request. Remote diagnostics describe the worker-side snapshot from load or the last response; controller RAM and driver/unrelated allocations are separate.

## llm.message

```text
llm.message(role: String, content: String) -> LLMMessage
```

Create a typed system, user or assistant message. Display and development inspection hide content; explicit requests send it to the configured provider. Time and storage O(n) for message bytes n.

## llm.model

```text
llm.model(value: LLMModel) -> String
```

Read the artifact-backed model identifier. Does not send a network request.

```text
llm.model(value: LLMClient) -> String
```

Read the requested model identifier without contacting the provider. Time and output space O(n) for identifier bytes n.

```text
llm.model(value: LLMResponse) -> String
```

Read the model identifier reported by the completion response. Time and output space O(n) for identifier bytes n.

## llm.native_available

```text
llm.native_available() -> Bool
```

Return whether the optional embedded inference engine was built. No model is loaded and no request is sent. Time and space O(1).

## llm.output_tokens

```text
llm.output_tokens(response: LLMResponse) -> Int64
```

Read normalized provider output usage, including Gemini reasoning tokens; Gemini requires both ordinary output and thought counts to be reported or this normalized count is unavailable. -1 means unavailable and zero is meaningful. Cache/reasoning details are already included in their parent totals; do not add them again. Counts do not verify billing. Time and auxiliary space O(1).

## llm.plan

```text
llm.plan(path: String) -> String
llm.plan(path: String, context: Int64) -> String
llm.plan(path: String, context: Int64, device: String) -> String
llm.plan(path: String, context: Int64, device: String, kv_cache_type: String) -> String
llm.plan(path: String, context: Int64, device: String, kv_cache_type: String, flash_attention: String) -> String
llm.plan(path: String, context: Int64, device: String, kv_cache_type: String, flash_attention: String, gpu_budget_mib: Int64) -> String
llm.plan(path: String, context: Int64, device: String, kv_cache_type: String, flash_attention: String, gpu_budget_mib: Int64, ram_budget_mib: Int64) -> String
llm.plan(path: String, context: Int64, device: String, kv_cache_type: String, flash_attention: String, gpu_budget_mib: Int64, ram_budget_mib: Int64, reserve_mib: Int64) -> String
```

Plan CPU/GPU placement, fixed context and workspace within the selected machine's memory budgets. A connected remote selector verifies the artifact on its worker; persistent verified hits upload zero GGUF bytes, while cache misses or session policy upload local bytes. No resident model buffers are allocated; reported free memory is not reserved.

## llm.prediction_turn

```text
llm.prediction_turn(client: LLMClient, question: String) -> LLMResponse
```

Request a single native predict_observation tool call from a loopback Ollama or compatible chat-completions model with tool support. The returned proposal can be inspected with agent.review_prediction.

## llm.prediction_turn_async

```text
llm.prediction_turn_async(client: LLMClient, question: String) -> LLMTurnTask
```

Request the fixed observation proposal in the background on a supported loopback provider.

## llm.provider

```text
llm.provider(client: LLMClient) -> String
```

Read the configured provider name without contacting it. Time and bounded output space O(1).

## llm.ready

```text
llm.ready(task: LLMTurnTask) -> Bool
```

Check whether the background proposal returned or raised an error.

## llm.reasoning_tokens

```text
llm.reasoning_tokens(response: LLMResponse) -> Int64
```

Read reported reasoning/thinking tokens; this is a subset of output_tokens, not an additional count. -1 means unavailable and zero means a reported zero. Does not reveal or enable reasoning content. Time and auxiliary space O(1).

## llm.remote_connect

```text
llm.remote_connect(config_path: String) -> String
```

Connect one explicitly configured native LLM worker using authenticated SSH or a local validation subprocess. Returns remote:<id>/<device>; one active connection per process. This executes a connection handshake; checking source does not connect.

## llm.remote_disconnect

```text
llm.remote_disconnect(device: String) -> Unit
```

Disconnect the explicitly connected remote device and invalidate its model handles. Cancellation, timeout or transport failure also poisons the connection; reconnect and reload explicitly. No stream replay or local fallback.

## llm.reset

```text
llm.reset(model: LLMModel) -> Unit
```

Clear retained KV in an idle explicit conversation session. A stateless model, closed lease or busy session fails. Weight ownership is retained; supply full conversation messages on the next request.

## llm.session

```text
llm.session(model: LLMModel) -> LLMModel
```

Create an independent persistent conversation lease sharing immutable model weights. Full messages remain explicit. Reuses exact token prefixes within this session; context and workspace remain resident until reset or close. Assignment aliases a session; separate session calls do not share KV.

## llm.supports

```text
llm.supports(model: LLMModel, capability: String) -> Bool
```

Query a native backend capability without executing it. Unsupported capabilities do not silently select another model or provider.

## llm.text

```text
llm.text(response: LLMResponse) -> String
```

Explicitly read generated text. Printing, saving or capturing this String exposes its content; response inspection itself hides it. Time and output space O(n) for text bytes n.

## llm.timings

```text
llm.timings(response: LLMResponse) -> String
```

Read a JSON telemetry record with nanosecond stage durations, cache reuse and backend measurement scope. Missing measurements remain unknown. Explicit access exposes model and rendered-prompt digests, not prompt text. Time and output space O(record bytes).

## llm.tokens_per_second

```text
llm.tokens_per_second(response: LLMResponse) -> Float64
```

Read measured decode throughput using the response telemetry counting scope. Returns -1.0 when unavailable or no timed decode work exists. This is distinct from complete-request throughput and time to first token. Time and space O(1).

## llm.tool_turn

```text
llm.tool_turn(client: LLMClient, tool: AgentTool, scope: String, question: String) -> LLMResponse
```

Ask a loopback Ollama model for one scoped, registered tool call. The scientist supplies the model and observations at dispatch.

## llm.tool_turn_async

```text
llm.tool_turn_async(client: LLMClient, tool: AgentTool, scope: String, question: String) -> LLMTurnTask
```

Request a registered tool proposal in the background on loopback Ollama.

## llm.total_tokens

```text
llm.total_tokens(response: LLMResponse) -> Int64
```

Read the authoritative provider total when available, otherwise a checked sum of known normalized input and output usage. -1 means unavailable. Counts use the selected provider tokenizer and are not a charge estimate. Time and auxiliary space O(1).

## llm.wait

```text
llm.wait(task: LLMTurnTask) -> LLMResponse
```

Wait for the checked proposal or raise its recorded provider error. Repeated waits share one request.

## llm.weight_apply

```text
llm.weight_apply(base: String, patch: String, out_dir: String) -> String
```

Validate the weight transaction, stage and verify a copied checkpoint and its inverse, then publish a new transaction directory. Returns a JSON receipt.

## llm.weight_check

```text
llm.weight_check(base: String, patch: String) -> String
```

Validate the complete proposed weight transaction against its pinned base checkpoint. Returns a JSON report without creating an output checkpoint.

## llm.weight_import_npz

```text
llm.weight_import_npz(base: String, archive: String, specification: String, out_path: String) -> String
```

Import numeric index and stored-bit arrays using a hash-pinned mapping. Validate the patch against the base checkpoint before writing a new patch file. Returns a JSON receipt.

## llm.weight_inspect

```text
llm.weight_inspect(path: String) -> String
```

Inspect stored weights in a local Safetensors or supported GGUF file. Returns JSON with the file digest and each tensor's name, dtype, normalized shape, element count and payload digest.

## llm.weight_revert

```text
llm.weight_revert(transaction: String, out_dir: String) -> String
```

Verify a committed weight transaction and its inverse. Restore the original checkpoint bytes in a new directory and return a JSON receipt.

## llm.with_adapter

```text
llm.with_adapter(model: LLMModel, path: String) -> LLMModel
llm.with_adapter(model: LLMModel, path: String, scale: Float64) -> LLMModel
```

Create a distinct effective model lease with a validated compatible adapter. The source lease is unchanged and request KV state is never reused across an adapter change. Allocation and work depend on adapter size.

## llm.with_batching

```text
llm.with_batching(model: LLMModel, max_sequences: Int64) -> LLMModel
```

Create a shared token-step continuous scheduler for 1..4 stateless sequences and eight queued requests. The context/KV capacity multiplies by max_sequences. Each sequence has independent sampling, cancellation, positions and output. Configure optimizer first with prefix caching and speculation disabled. Named conversation sessions are unavailable on this lease; use a separate model lease for sessions.

## llm.with_context_pool

```text
llm.with_context_pool(model: LLMModel, max_idle: Int64) -> LLMModel
```

Create an independent stateless lease sharing immutable weights with a fresh private pool. max_idle is 0 through 4; ordinary loaded models retain at most one empty context. Zero disables retention. A configured prefix-cache policy is preserved in the fresh pool; otherwise allocation reuse retains no prompt tokens. Explicit persistent sessions and batching leases reject this builder.

## llm.with_optimizer

```text
llm.with_optimizer(model: LLMModel) -> LLMModel
llm.with_optimizer(model: LLMModel, threads: Int64) -> LLMModel
llm.with_optimizer(model: LLMModel, threads: Int64, prefill_threads: Int64) -> LLMModel
llm.with_optimizer(model: LLMModel, threads: Int64, prefill_threads: Int64, batch_tokens: Int64) -> LLMModel
llm.with_optimizer(model: LLMModel, threads: Int64, prefill_threads: Int64, batch_tokens: Int64, micro_batch_tokens: Int64) -> LLMModel
llm.with_optimizer(model: LLMModel, threads: Int64, prefill_threads: Int64, batch_tokens: Int64, micro_batch_tokens: Int64, prefix_cache_entries: Int64) -> LLMModel
llm.with_optimizer(model: LLMModel, threads: Int64, prefill_threads: Int64, batch_tokens: Int64, micro_batch_tokens: Int64, prefix_cache_entries: Int64, prefix_cache_tokens: Int64) -> LLMModel
llm.with_optimizer(model: LLMModel, threads: Int64, prefill_threads: Int64, batch_tokens: Int64, micro_batch_tokens: Int64, prefix_cache_entries: Int64, prefix_cache_tokens: Int64, speculative_tokens: Int64) -> LLMModel
```

Derive an immutable local inference profile sharing resident weights. Defaults are threads 0, prefill_threads 0, batch_tokens 512, micro_batch_tokens 128, prefix_cache_entries 0, prefix_cache_tokens 1024 and speculative_tokens 0. Zero threads chooses a bounded default. Exact prefix reuse is opt-in. Prompt lookup verifies greedy target-model tokens without a second model; positive temperature is rejected. Configure before with_batching. Provide preceding fields when setting a later field.

## llm.with_sampling

```text
llm.with_sampling(model: LLMModel, top_k: Int64, top_p: Float64, presence_penalty: Float64) -> LLMModel
```

Derive an independent sampling profile sharing the model weights. Configure a stateless model before creating sessions. With zero temperature only the presence penalty affects greedy selection. A continuous batching lease rejects this builder.
