# video in Aner 0.1.3

See the requirements of the selected operation.

`import aner.video`

## video.available

```text
video.available() -> Bool
```

Report whether this build includes the installed FFmpeg video backend. Synthetic sources remain available without it. Requires import aner.video.

## video.backend

```text
video.backend(source: VideoSource) -> String
```

Inspect the source backend without retaining frame data. Requires import aner.video.

## video.camera

```text
video.camera(device: String = "default", width: Int64 = 640, height: Int64 = 480, fps: Float64 = 30.0, queue_frames: Int64 = 2, memory_mb: Int64 = 128) -> VideoSource
```

Open an OS camera locator with bounded latest-frame delivery. Requested modes must be supported; inspect received frame geometry. Requires import aner.video.

## video.camera_backend

```text
video.camera_backend() -> String
```

Return the compiled OS camera adapter name without opening a camera. Requires import aner.video.

## video.captured

```text
video.captured(source: VideoSource) -> Int64
```

Inspect the source captured without retaining frame data. Requires import aner.video.

## video.close

```text
video.close(value: VideoSource) -> Unit
```

Idempotently close this source and all aliases; join its worker and wake readers. Requires import aner.video.

```text
video.close(value: VideoWriter) -> Unit
```

Finalize the recording container. All aliases share writer closure; errors remain visible. Requires import aner.video.

## video.delivered

```text
video.delivered(source: VideoSource) -> Int64
```

Inspect the source delivered without retaining frame data. Requires import aner.video.

## video.devices

```text
video.devices() -> String
```

Return bounded device-enumeration JSON; unsupported enumeration is explicit. Requires import aner.video.

## video.dropped

```text
video.dropped(source: VideoSource) -> Int64
```

Inspect the source dropped without retaining frame data. Requires import aner.video.

## video.error

```text
video.error(source: VideoSource) -> String
```

Return the source failure description with credentials redacted. Requires import aner.video.

## video.file

```text
video.file(path: String, queue_frames: Int64 = 2, memory_mb: Int64 = 128) -> VideoSource
```

Decode a local recording in order using bounded buffering. Requires the optional FFmpeg backend. Requires import aner.video.

## video.frame_slot

```text
video.frame_slot(memory_mb: Int64 = 64) -> VideoFrameSlot
```

Create a reusable native RGB8 frame slot; aliases share updates, with an explicit MiB payload limit. Requires import aner.video.

## video.frames_written

```text
video.frames_written(writer: VideoWriter) -> Int64
```

Return successfully written frames. Requires import aner.video.

## video.has_pts

```text
video.has_pts(frame: VideoFrameSlot) -> Bool
video.has_pts(frame: VideoFrame) -> Bool
```

Inspect frame has pts. Timestamps retain their stated origin; receipt time is host monotonic nanoseconds. Requires import aner.video.

## video.height

```text
video.height(frame: VideoFrameSlot) -> Int64
video.height(frame: VideoFrame) -> Int64
```

Inspect frame height. Timestamps retain their stated origin; receipt time is host monotonic nanoseconds. Requires import aner.video.

## video.memory

```text
video.memory(frame: VideoFrameSlot) -> String
video.memory(frame: VideoFrame) -> String
```

Inspect frame memory. Timestamps retain their stated origin; receipt time is host monotonic nanoseconds. Requires import aner.video.

## video.pixel

```text
video.pixel(frame: VideoFrameSlot, x: Int64, y: Int64, channel: Int64) -> Int64
video.pixel(frame: VideoFrame, x: Int64, y: Int64, channel: Int64) -> Int64
```

Read a checked RGB8 channel value at zero-based x,y and channel 0,1,2. Intended for inspection, not pixel-by-pixel inference. Requires import aner.video.

## video.pixel_format

```text
video.pixel_format(frame: VideoFrameSlot) -> String
video.pixel_format(frame: VideoFrame) -> String
```

Inspect frame pixel format. Timestamps retain their stated origin; receipt time is host monotonic nanoseconds. Requires import aner.video.

## video.pts_ns

```text
video.pts_ns(frame: VideoFrameSlot) -> Int64
video.pts_ns(frame: VideoFrame) -> Int64
```

Inspect frame pts ns. Timestamps retain their stated origin; receipt time is host monotonic nanoseconds. Requires import aner.video.

## video.queued_bytes

```text
video.queued_bytes(source: VideoSource) -> Int64
```

Inspect the source queued bytes without retaining frame data. Requires import aner.video.

## video.queued_frames

```text
video.queued_frames(source: VideoSource) -> Int64
```

Inspect the source queued frames without retaining frame data. Requires import aner.video.

## video.read_into

```text
video.read_into(source: VideoSource, frame: VideoFrameSlot, timeout_ms: Int64 = 1000) -> String
```

Replace the reusable frame slot on ready. Return ready, timeout, end, cancelled, closed or failed as a scalar String. Timeout is not end-of-stream; inspect error on failed. Requires import aner.video.

## video.ready

```text
video.ready(frame: VideoFrameSlot) -> Bool
video.ready(frame: VideoFrame) -> Bool
```

Report whether this native frame contains pixels; non-ready read outcomes invalidate it while retaining allocated storage. Requires import aner.video.

## video.received_ns

```text
video.received_ns(frame: VideoFrameSlot) -> Int64
video.received_ns(frame: VideoFrame) -> Int64
```

Inspect frame received ns. Timestamps retain their stated origin; receipt time is host monotonic nanoseconds. Requires import aner.video.

## video.record

```text
video.record(path: String, width: Int64, height: Int64, fps: Float64 = 30.0) -> VideoWriter
```

Create a new .mkv Matroska/FFV1 lossless CPU RGB8 recorder. Writes are synchronous and preserve increasing source timestamps relative to the first timestamp; missing timestamps use the declared FPS. One source session per writer; existing paths are rejected. Requires import aner.video.

## video.sequence

```text
video.sequence(frame: VideoFrameSlot) -> Int64
video.sequence(frame: VideoFrame) -> Int64
```

Inspect frame sequence. Timestamps retain their stated origin; receipt time is host monotonic nanoseconds. Requires import aner.video.

## video.session_id

```text
video.session_id(frame: VideoFrameSlot) -> Int64
video.session_id(frame: VideoFrame) -> Int64
```

Inspect frame session id. Timestamps retain their stated origin; receipt time is host monotonic nanoseconds. Requires import aner.video.

## video.snapshot

```text
video.snapshot(value: VideoSource, frame: VideoFrameSlot) -> VideoFrame
```

Take an immutable retained frame copy under the source aggregate snapshot budget. Requires import aner.video.

```text
video.snapshot(value: VideoFrameSlot) -> VideoFrame
```

Take an immutable retained copy under the originating source snapshot budget; retained frames survive source close. Requires import aner.video.

## video.snapshot_bytes

```text
video.snapshot_bytes(source: VideoSource) -> Int64
```

Inspect the source snapshot bytes without retaining frame data. Requires import aner.video.

## video.snapshot_url

```text
video.snapshot_url(url: String, queue_frames: Int64 = 2, memory_mb: Int64 = 128, timeout_ms: Int64 = 3000, ca_file: String = "") -> VideoSource
video.snapshot_url(url: String, authorization: SecretRef, queue_frames: Int64 = 2, memory_mb: Int64 = 128, timeout_ms: Int64 = 3000, ca_file: String = "") -> VideoSource
```

Fetch one finite HTTP(S) camera snapshot through a bounded, verified request; no redirects. Authorization, when supplied, is an opaque SecretRef containing a raw bearer token; the adapter constructs the Authorization header and requires HTTPS. Requires import aner.video. An explicit trusted CA bundle can be provided without disabling certificate verification.

## video.source_id

```text
video.source_id(frame: VideoFrameSlot) -> Int64
video.source_id(frame: VideoFrame) -> Int64
```

Inspect frame source id. Timestamps retain their stated origin; receipt time is host monotonic nanoseconds. Requires import aner.video.

## video.state

```text
video.state(source: VideoSource) -> String
```

Inspect the source state without retaining frame data. Requires import aner.video.

## video.stream

```text
video.stream(url: String, queue_frames: Int64 = 2, memory_mb: Int64 = 128, timeout_ms: Int64 = 3000) -> VideoSource
```

Open an allowed remote media URL. Credentials embedded in URLs are rejected; timeout is an IO deadline, and read outcomes remain distinct. Requires import aner.video.

## video.stride

```text
video.stride(frame: VideoFrameSlot) -> Int64
video.stride(frame: VideoFrame) -> Int64
```

Inspect frame stride. Timestamps retain their stated origin; receipt time is host monotonic nanoseconds. Requires import aner.video.

## video.synthetic

```text
video.synthetic(width: Int64 = 320, height: Int64 = 240, frames: Int64 = 30, fps: Float64 = 30.0, realtime: Bool = false, queue_frames: Int64 = 2, memory_mb: Int64 = 128) -> VideoSource
```

Create a deterministic RGB8 source. Zero frames is unbounded. Offline sources preserve order; realtime sources use bounded latest-frame delivery. Requires import aner.video.

## video.timestamp_origin

```text
video.timestamp_origin(frame: VideoFrameSlot) -> String
video.timestamp_origin(frame: VideoFrame) -> String
```

Inspect frame timestamp origin. Timestamps retain their stated origin; receipt time is host monotonic nanoseconds. Requires import aner.video.

## video.width

```text
video.width(frame: VideoFrameSlot) -> Int64
video.width(frame: VideoFrame) -> Int64
```

Inspect frame width. Timestamps retain their stated origin; receipt time is host monotonic nanoseconds. Requires import aner.video.

## video.write

```text
video.write(writer: VideoWriter, frame: VideoFrameSlot) -> Unit
video.write(writer: VideoWriter, frame: VideoFrame) -> Unit
```

Synchronously encode one frame of the declared geometry. The caller owns scheduling; slow recording blocks this call. Requires import aner.video.
