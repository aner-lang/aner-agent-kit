# agent in Aner 0.1.3

See the requirements of the selected operation.

`import aner.agent`

## agent.approve

```text
agent.approve(run: PredictionRun) -> String
```

Authorize a pending prediction for a later step.

```text
agent.approve(review: PredictionReview) -> ContextPrediction
```

Approve a pending review and perform its single prediction.

## agent.call_tool

```text
agent.call_tool(tool: AgentTool, response: LLMResponse, scope: String, model: FittedRidge, observations: AdaptiveFrame) -> ContextPrediction
agent.call_tool(tool: AgentTool, response: LLMResponse, scope: String, model: FittedHistogramBoost, observations: AdaptiveFrame) -> ContextPrediction
```

Verify the native proposal and invoke the registered function on the feature-only validation or test view.

## agent.cancel

```text
agent.cancel(run: PredictionRun) -> String
```

Stop this run and retain any committed scientific receipt.

```text
agent.cancel(review: PredictionReview) -> Unit
```

Cancel a pending review and close it without making a prediction.

## agent.delegate_prediction

```text
agent.delegate_prediction(run: PredictionRun, recipient: String) -> PredictionDelegation
```

Hand one approved prediction to a named agent. Redelivery to the same recipient reuses the handoff.

```text
agent.delegate_prediction(run: PredictionRun, recipient: String, max_calls: Int64) -> PredictionDelegation
```

Set the total call limit when handing one prediction to a named agent.

## agent.delegation_id

```text
agent.delegation_id(delegation: PredictionDelegation) -> String
```

Read the handoff ID to give to the specialist.

## agent.deny

```text
agent.deny(run: PredictionRun) -> String
```

Permanently deny the pending prediction.

```text
agent.deny(review: PredictionReview) -> Unit
```

Deny a pending review and close it without making a prediction.

## agent.export_run

```text
agent.export_run(run: PredictionRun, directory: String) -> String
```

Export a portable snapshot of this run and its recorded MCP decisions. Returns the SHA-256 digest of manifest.json.

## agent.mcp_prediction

```text
agent.mcp_prediction(service: String, row: Int64) -> String
```

Discover the prediction tool over stdio and return its checked MCP result or denial.

## agent.open_delegation

```text
agent.open_delegation(path: String, recipient: String, delegation_id: String) -> PredictionDelegation
```

Reopen the matching handoff on the original journal.

## agent.open_run

```text
agent.open_run(path: String) -> PredictionRun
```

Reopen an existing prediction journal in a new process.

## agent.pause

```text
agent.pause(run: PredictionRun) -> String
```

Suspend further dispatch until a scientist resumes this run.

## agent.predict_delegated

```text
agent.predict_delegated(delegation: PredictionDelegation, proposal: LLMResponse, model: ContextLinearModel, scaler: FeatureLedger, observations: AdaptiveFrame) -> String
```

Check the specialist’s native tool call and return the approved receipt as JSON.

## agent.prediction_report

```text
agent.prediction_report(delegation: PredictionDelegation, quantity: String) -> String
```

Return a cited point measurement or the reason an interval is unavailable.

## agent.ready

```text
agent.ready(task: PredictionStepTask) -> Bool
```

Check whether the background step has returned or raised an error.

## agent.register_tool

```text
agent.register_tool(function: AgentTool, effect: String) -> AgentTool
```

Register a named read-only Aner prediction function.

## agent.remaining_calls

```text
agent.remaining_calls(delegation: PredictionDelegation) -> Int64
```

Read the unspent allowance on the original grant.

## agent.replay

```text
agent.replay(run: PredictionRun) -> String
```

Read the saved run timeline as JSON without invoking the models.

## agent.replay_delegation

```text
agent.replay_delegation(delegation: PredictionDelegation) -> String
```

Read a completed prediction receipt without executing either model.

## agent.result

```text
agent.result(review: PredictionReview) -> ContextPrediction
```

Retrieve the prediction cached by a successful approval.

## agent.resume

```text
agent.resume(run: PredictionRun) -> String
```

Unpause a run or reconcile a persisted operation.

## agent.review_prediction

```text
agent.review_prediction(response: LLMResponse, allowed_row: Int64, model: ContextLinearModel, scaler: FeatureLedger, observations: AdaptiveFrame) -> PredictionReview
```

Verify the proposed tool and row, and hold the fitted model and selected features for a decision.

## agent.row_id

```text
agent.row_id(run: PredictionRun) -> Int64
```

Read the exact reviewed observation identity.

```text
agent.row_id(review: PredictionReview) -> Int64
```

Inspect the granted observation ID.

## agent.serve_delegation

```text
agent.serve_delegation(delegation: PredictionDelegation, model: ContextLinearModel, scaler: FeatureLedger, observations: AdaptiveFrame) -> Unit
```

Expose this handoff to a stdio MCP client under its shared call budget.

## agent.serve_mcp

```text
agent.serve_mcp(run: PredictionRun, model: ContextLinearModel, scaler: FeatureLedger, observations: AdaptiveFrame) -> Unit
```

Serve the approved prediction on standard input and output until the external MCP client disconnects.

```text
agent.serve_mcp(run: PredictionRun, model: ContextLinearModel, scaler: FeatureLedger, observations: AdaptiveFrame, telemetry: Bool) -> Unit
```

Serve the approved prediction and optionally record MCP decisions for offline verification.

## agent.start_run

```text
agent.start_run(path: String, proposal: LLMResponse, allowed_row: Int64, model: ContextLinearModel, scaler: FeatureLedger, observations: AdaptiveFrame) -> PredictionRun
```

Create a new private run that binds a native proposal and the selected scientific data.

## agent.state

```text
agent.state(run: PredictionRun) -> String
```

Inspect the current durable run state.

```text
agent.state(review: PredictionReview) -> String
```

Inspect the decision state, including awaiting_approval, completed, denied, cancelled, or failed.

## agent.step

```text
agent.step(run: PredictionRun, model: ContextLinearModel, scaler: FeatureLedger, observations: AdaptiveFrame) -> String
```

Verify the bound fit and inputs and dispatch the approved prediction once.

## agent.step_async

```text
agent.step_async(run: PredictionRun, model: ContextLinearModel, scaler: FeatureLedger, observations: AdaptiveFrame) -> PredictionStepTask
```

Schedule one step of the durable run with the same approval, input checks and receipt as step.

## agent.unit

```text
agent.unit(run: PredictionRun) -> String
```

Read the scientific unit from the durable receipt.

## agent.value

```text
agent.value(run: PredictionRun) -> Float64
```

Read the scalar from the durable scientific receipt.

## agent.verify_run

```text
agent.verify_run(directory: String, manifest_sha256: String, approved_row: Int64, denied_row: Int64, expected_value: Float64, expected_unit: String) -> String
agent.verify_run(directory: String, manifest_sha256: String, approved_row: Int64, denied_row: Int64, expected_value: Float64, expected_unit: String, recipient: String) -> String
agent.verify_run(directory: String, manifest_sha256: String, approved_row: Int64, denied_row: Int64, expected_value: Float64, expected_unit: String, recipient: String, report: String) -> String
```

Verify the pinned manifest, journal and decisions offline, optionally including the specialist and report.

## agent.wait

```text
agent.wait(task: PredictionStepTask) -> String
```

Wait for the step and return its journal state, or raise its recorded error.
