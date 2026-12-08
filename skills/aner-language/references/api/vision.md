# vision in Aner 0.1.3

See the requirements of the selected operation.

`import aner.vision`

## vision.class_id

```text
vision.class_id(detections: DetectionSet, index: Int64) -> Int64
```

Read the checked class_id for one retained detection; coordinates are original source-frame pixel corners. Requires import aner.vision.

## vision.count

```text
vision.count(detections: DetectionSet) -> Int64
```

Return retained detection count. Requires import aner.vision.

## vision.detections

```text
vision.detections(max_detections: Int64 = 300) -> DetectionSet
```

Create a reusable bounded native detection output slot. This does not load or execute a detector. Requires import aner.vision.

## vision.features

```text
vision.features(input: VisionInput) -> Tensor
```

Return flattened [1,3*H*W] CPU Float32 features for compatible classical or dense models; preprocessing must match training. Requires import aner.vision.

## vision.height

```text
vision.height(value: VisionPlan) -> Int64
```

Return model input height. Requires import aner.vision.

```text
vision.height(value: VisionInput) -> Int64
```

Return original source frame height. Requires import aner.vision.

## vision.input_slot

```text
vision.input_slot(plan: VisionPlan) -> VisionInput
```

Allocate one reusable native preprocessing slot. Copies alias its updates; previously returned Tensor values remain valid snapshots. Requires import aner.vision.

## vision.normalize

```text
vision.normalize(plan: VisionPlan, mean_r: Float64, mean_g: Float64, mean_b: Float64, std_r: Float64, std_g: Float64, std_b: Float64) -> VisionPlan
```

Return a plan with explicit finite per-channel RGB mean and positive standard deviation. Retain the returned immutable plan. Requires import aner.vision.

## vision.postprocess_into

```text
vision.postprocess_into(rows: Tensor, input: VisionInput, output: DetectionSet, score_threshold: Float64 = 0.25, iou_threshold: Float64 = 0.45, max_candidates: Int64 = 10000) -> Unit
```

Validate CPU Nx6 xyxy/score/class rows in model-input pixels, undo preprocessing, clip and run deterministic class-aware greedy NMS. It consumes decoded detections, not arbitrary raw model output. Requires import aner.vision.

## vision.prepare_into

```text
vision.prepare_into(plan: VisionPlan, frame: VideoFrameSlot, input: VisionInput) -> Unit
vision.prepare_into(plan: VisionPlan, frame: VideoFrame, input: VisionInput) -> Unit
```

Prepare RGB8 pixels into a reusable native slot and retain exact source/frame geometry for coordinate recovery. Requires import aner.vision.

```text
vision.prepare_into(plan: VisionPlan, frame: Image, input: VisionInput) -> Unit
```

Prepare a typed three-channel Image directly; use explicit RGB conversion and model normalization. Requires import aner.image.

## vision.preprocess

```text
vision.preprocess(width: Int64, height: Int64, resize: String = "letterbox", filter: String = "bilinear", scale: Float64 = 0.00392156862745098, pad: Float64 = 114.0) -> VisionPlan
```

Create an immutable RGB8 preprocessing plan for detached CPU Float32 NCHW output. Resize is letterbox, stretch or crop; filter is nearest or bilinear; normalization uses (pixel*scale-mean)/std. Requires import aner.vision.

## vision.ready

```text
vision.ready(input: VisionInput) -> Bool
```

Report whether the input slot contains a prepared frame. Requires import aner.vision.

## vision.score

```text
vision.score(detections: DetectionSet, index: Int64) -> Float64
```

Read the checked score for one retained detection; coordinates are original source-frame pixel corners. Requires import aner.vision.

## vision.sequence

```text
vision.sequence(value: VisionInput) -> Int64
vision.sequence(value: DetectionSet) -> Int64
```

Return the originating frame sequence. Requires import aner.vision.

## vision.session_id

```text
vision.session_id(value: VisionInput) -> Int64
vision.session_id(value: DetectionSet) -> Int64
```

Return the originating frame session id. Requires import aner.vision.

## vision.source_id

```text
vision.source_id(value: VisionInput) -> Int64
vision.source_id(value: DetectionSet) -> Int64
```

Return the originating frame source id. Requires import aner.vision.

## vision.summary

```text
vision.summary(value: VisionPlan) -> String
vision.summary(value: VisionInput) -> String
```

Return a bounded native descriptor without retaining pixel or tensor copies. Requires import aner.vision.

```text
vision.summary(value: DetectionSet) -> String
```

Return a bounded descriptor containing the retained detection count and configured capacity. Requires import aner.vision.

## vision.tensor

```text
vision.tensor(input: VisionInput) -> Tensor
```

Return a detached CPU Float32 Tensor [1,3,H,W]. For explicit accelerator transfer, import aner.nn and use the Tensor.to method or nn.to; this operation performs no automatic transfer. Requires import aner.vision.

## vision.width

```text
vision.width(value: VisionPlan) -> Int64
```

Return model input width. Requires import aner.vision.

```text
vision.width(value: VisionInput) -> Int64
```

Return original source frame width. Requires import aner.vision.

## vision.x1

```text
vision.x1(detections: DetectionSet, index: Int64) -> Float64
```

Read the checked x1 for one retained detection; coordinates are original source-frame pixel corners. Requires import aner.vision.

## vision.x2

```text
vision.x2(detections: DetectionSet, index: Int64) -> Float64
```

Read the checked x2 for one retained detection; coordinates are original source-frame pixel corners. Requires import aner.vision.

## vision.y1

```text
vision.y1(detections: DetectionSet, index: Int64) -> Float64
```

Read the checked y1 for one retained detection; coordinates are original source-frame pixel corners. Requires import aner.vision.

## vision.y2

```text
vision.y2(detections: DetectionSet, index: Int64) -> Float64
```

Read the checked y2 for one retained detection; coordinates are original source-frame pixel corners. Requires import aner.vision.
