# audio in Aner 0.1.3

See the requirements of the selected operation.

`import aner.audio`

## audio.available

```text
audio.available() -> Bool
```

Report installed FFmpeg decoding/resampling availability. WAV and synthetic sources remain available without it. Requires import aner.audio.

## audio.backend

```text
audio.backend(source: AudioSource) -> String
```

Read a bounded native source counter or status; payloads and credentials are excluded. Requires import aner.audio.

## audio.block_slot

```text
audio.block_slot(memory_mb: Int64 = 256) -> AudioBlock
```

Create a reusable Float32 interleaved audio buffer. Aliases share updates; freeze to retain a result. Requires import aner.audio.

## audio.captured

```text
audio.captured(source: AudioSource) -> Int64
```

Read a bounded native source counter or status; payloads and credentials are excluded. Requires import aner.audio.

## audio.channel

```text
audio.channel(clip: AudioClip, index: Int64) -> AudioClip
```

Select one zero-based channel explicitly. Requires import aner.audio.

## audio.channel_layout

```text
audio.channel_layout(value: AudioClip) -> String
audio.channel_layout(value: AudioBlock) -> String
```

Read audio metadata. Sample indices and PTS retain their documented clock; missing samples are never inferred as silence. Requires import aner.audio.

## audio.channels

```text
audio.channels(value: AudioClip) -> Int64
audio.channels(value: AudioBlock) -> Int64
```

Read audio metadata. Sample indices and PTS retain their documented clock; missing samples are never inferred as silence. Requires import aner.audio.

## audio.clock

```text
audio.clock(value: AudioClip) -> String
audio.clock(value: AudioBlock) -> String
```

Read audio metadata. Sample indices and PTS retain their documented clock; missing samples are never inferred as silence. Requires import aner.audio.

## audio.close

```text
audio.close(value: AudioSource) -> Unit
```

Close the source and join its capture worker deterministically. Requires import aner.audio.

```text
audio.close(value: AudioWriter) -> Unit
```

Finalize a native WAV recorder explicitly. Requires import aner.audio.

## audio.concat

```text
audio.concat(first: AudioClip, second: AudioClip) -> AudioClip
```

Native audio concat. Requires import aner.audio.

## audio.delivered

```text
audio.delivered(source: AudioSource) -> Int64
```

Read a bounded native source counter or status; payloads and credentials are excluded. Requires import aner.audio.

## audio.duration

```text
audio.duration(value: AudioClip) -> Float64
audio.duration(value: AudioBlock) -> Float64
```

Return valid sample frames divided by rate, in seconds. Requires import aner.audio.

## audio.error

```text
audio.error(source: AudioSource) -> String
```

Return the bounded sanitized source failure reason. Requires import aner.audio.

## audio.file

```text
audio.file(path: String, block_frames: Int64 = 1024, queue_blocks: Int64 = 16, memory_mb: Int64 = 256) -> AudioSource
```

Decode a local file incrementally with bounded buffering. Requires import aner.audio.

## audio.first_sample

```text
audio.first_sample(value: AudioClip) -> Int64
audio.first_sample(value: AudioBlock) -> Int64
```

Read audio metadata. Sample indices and PTS retain their documented clock; missing samples are never inferred as silence. Requires import aner.audio.

## audio.flush

```text
audio.flush(value: AudioResampler) -> AudioClip
```

Flush delayed samples at EOF or reset explicitly after a discontinuity. Requires import aner.audio.

## audio.frames

```text
audio.frames(value: AudioClip) -> Int64
audio.frames(value: AudioBlock) -> Int64
```

Read audio metadata. Sample indices and PTS retain their documented clock; missing samples are never inferred as silence. Requires import aner.audio.

## audio.frames_written

```text
audio.frames_written(value: AudioWriter) -> Int64
```

Return the number of sample frames recorded. Requires import aner.audio.

## audio.freeze

```text
audio.freeze(block: AudioBlock) -> AudioClip
```

Copy a reusable slot into an immutable audio snapshot. Requires import aner.audio.

## audio.from_tensor

```text
audio.from_tensor(samples: Tensor, rate: Int64, channels: Int64 = 1) -> AudioClip
```

Copy a finite CPU Tensor into immutable Float32 interleaved audio. Shape is [frames,channels] or rank-one mono. Requires import aner.audio.

## audio.gap_before

```text
audio.gap_before(value: AudioClip) -> Bool
audio.gap_before(value: AudioBlock) -> Bool
```

Read audio metadata. Sample indices and PTS retain their documented clock; missing samples are never inferred as silence. Requires import aner.audio.

## audio.has_pts

```text
audio.has_pts(value: AudioClip) -> Bool
audio.has_pts(value: AudioBlock) -> Bool
```

Read audio metadata. Sample indices and PTS retain their documented clock; missing samples are never inferred as silence. Requires import aner.audio.

## audio.load

```text
audio.load(path: String, memory_mb: Int64 = 256, max_seconds: Float64 = 3600.0) -> AudioClip
```

Decode a bounded local recording. Use audio.file for recordings that should not be collected into memory. Requires import aner.audio.

## audio.lost

```text
audio.lost(source: AudioSource) -> Int64
```

Read a bounded native source counter or status; payloads and credentials are excluded. Requires import aner.audio.

## audio.lost_frames

```text
audio.lost_frames(value: AudioClip) -> Int64
audio.lost_frames(value: AudioBlock) -> Int64
```

Read audio metadata. Sample indices and PTS retain their documented clock; missing samples are never inferred as silence. Requires import aner.audio.

## audio.microphone

```text
audio.microphone(device: String = "default", block_frames: Int64 = 1024, queue_blocks: Int64 = 16, memory_mb: Int64 = 256) -> AudioSource
```

Capture analysis blocks using the compiled native OS adapter. Capture overload fails explicitly. Requires import aner.audio.

## audio.microphone_backend

```text
audio.microphone_backend() -> String
```

Return the compiled capture adapter; this analysis capture API does not promise duplex callback latency. Requires import aner.audio.

## audio.process

```text
audio.process(value: AudioResampler, clip: AudioClip) -> AudioClip
```

Native audio process. Requires import aner.audio.

## audio.pts_ns

```text
audio.pts_ns(value: AudioClip) -> Int64
audio.pts_ns(value: AudioBlock) -> Int64
```

Read audio metadata. Sample indices and PTS retain their documented clock; missing samples are never inferred as silence. Requires import aner.audio.

## audio.queued_blocks

```text
audio.queued_blocks(source: AudioSource) -> Int64
```

Read a bounded native source counter or status; payloads and credentials are excluded. Requires import aner.audio.

## audio.queued_bytes

```text
audio.queued_bytes(source: AudioSource) -> Int64
```

Read a bounded native source counter or status; payloads and credentials are excluded. Requires import aner.audio.

## audio.rate

```text
audio.rate(value: AudioClip) -> Int64
audio.rate(value: AudioBlock) -> Int64
```

Read audio metadata. Sample indices and PTS retain their documented clock; missing samples are never inferred as silence. Requires import aner.audio.

## audio.read_into

```text
audio.read_into(source: AudioSource, block: AudioBlock, timeout_ms: Int64 = 1000) -> String
```

Read into a reusable slot. Return ready, timeout, end, cancelled, closed or failed; inspect error on failed. Requires import aner.audio.

## audio.ready

```text
audio.ready(value: AudioClip) -> Bool
audio.ready(value: AudioBlock) -> Bool
```

Report whether this audio value contains initialized sample storage. Requires import aner.audio.

## audio.received_ns

```text
audio.received_ns(value: AudioClip) -> Int64
audio.received_ns(value: AudioBlock) -> Int64
```

Read audio metadata. Sample indices and PTS retain their documented clock; missing samples are never inferred as silence. Requires import aner.audio.

## audio.record

```text
audio.record(path: String, rate: Int64, channels: Int64 = 1, format: String = "float32") -> AudioWriter
```

Create a new incremental WAV recording with exclusive creation; close explicitly to finalize RIFF sizes. Requires import aner.audio.

## audio.resample

```text
audio.resample(clip: AudioClip, rate: Int64, channels: Int64 = 0) -> AudioClip
```

Offline antialiased conversion. Zero channels preserves the input channel count; streaming callers retain a Resampler. Requires import aner.audio.

## audio.resampler

```text
audio.resampler(in_rate: Int64, in_channels: Int64, out_rate: Int64, out_channels: Int64, memory_mb: Int64 = 256) -> AudioResampler
```

Create persistent resampling delay and channel conversion state; process contiguous clips then flush once. Requires import aner.audio.

## audio.reset

```text
audio.reset(value: AudioResampler) -> Unit
```

Flush delayed samples at EOF or reset explicitly after a discontinuity. Requires import aner.audio.

## audio.sample

```text
audio.sample(value: AudioClip, frame: Int64, channel: Int64 = 0) -> Float64
audio.sample(value: AudioBlock, frame: Int64, channel: Int64 = 0) -> Float64
```

Read a single normalized sample by frame and channel; values are not silently clipped. Requires import aner.audio.

## audio.sequence

```text
audio.sequence(value: AudioClip) -> Int64
audio.sequence(value: AudioBlock) -> Int64
```

Read audio metadata. Sample indices and PTS retain their documented clock; missing samples are never inferred as silence. Requires import aner.audio.

## audio.session_id

```text
audio.session_id(value: AudioClip) -> Int64
audio.session_id(value: AudioBlock) -> Int64
```

Read audio metadata. Sample indices and PTS retain their documented clock; missing samples are never inferred as silence. Requires import aner.audio.

## audio.slice

```text
audio.slice(clip: AudioClip, begin: Int64, end: Int64) -> AudioClip
```

Slice the half-open sample-frame range, preserving source sample origin. Requires import aner.audio.

## audio.source_id

```text
audio.source_id(value: AudioClip) -> Int64
audio.source_id(value: AudioBlock) -> Int64
```

Read audio metadata. Sample indices and PTS retain their documented clock; missing samples are never inferred as silence. Requires import aner.audio.

## audio.state

```text
audio.state(source: AudioSource) -> String
```

Read a bounded native source counter or status; payloads and credentials are excluded. Requires import aner.audio.

## audio.stream

```text
audio.stream(url: String, block_frames: Int64 = 1024, queue_blocks: Int64 = 16, memory_mb: Int64 = 256) -> AudioSource
```

Open a native remote stream under the documented protocol and timeout restrictions. Requires import aner.audio.

## audio.synthetic

```text
audio.synthetic(frames: Int64 = 48000, rate: Int64 = 48000, channels: Int64 = 1, frequency: Float64 = 440.0, amplitude: Float64 = 0.5, realtime: Bool = false, block_frames: Int64 = 1024, queue_blocks: Int64 = 16, memory_mb: Int64 = 256) -> AudioSource
```

Open a bounded deterministic source. Offline mode backpressures instead of silently losing blocks. Requires import aner.audio.

## audio.tensor

```text
audio.tensor(value: AudioClip) -> Tensor
audio.tensor(value: AudioBlock) -> Tensor
```

Create an owned detached CPU Float32 Tensor [frames,channels]. Transfer or cast explicitly for a model. Requires import aner.audio.

## audio.time

```text
audio.time(value: AudioClip, frame: Int64 = 0) -> Float64
audio.time(value: AudioBlock, frame: Int64 = 0) -> Float64
```

Return presentation seconds for a sample-frame position when PTS is known, otherwise source-sample seconds; the endpoint frame is allowed. Requires import aner.audio.

## audio.timeline

```text
audio.timeline(value: AudioClip, seconds: Float64) -> Float64
audio.timeline(value: AudioBlock, seconds: Float64) -> Float64
```

Map source-sample seconds from signal/speech onto this audio anchor’s presentation clock. Retain the matching source/session anchor before reusing a block; clocks are not inferred across devices. Requires import aner.audio.

## audio.tone

```text
audio.tone(seconds: Float64 = 1.0, rate: Int64 = 48000, channels: Int64 = 1, frequency: Float64 = 440.0, amplitude: Float64 = 0.5) -> AudioClip
```

Create a deterministic finite sine clip without a hardware or codec dependency. Requires import aner.audio.

## audio.waveform

```text
audio.waveform(value: AudioClip, channel: Int64 = 0, max_points: Int64 = 2048) -> Chart
```

Snapshot a bounded sample-order min/max waveform envelope with seconds and amplitude axes, preserving peaks and source provenance. Requires import aner.audio.

## audio.write

```text
audio.write(value: AudioWriter, audio: AudioClip) -> Unit
audio.write(value: AudioWriter, audio: AudioBlock) -> Unit
```

Append contiguous samples without collecting the recording in memory. Rate, channels and source continuity must match. Requires import aner.audio.

## audio.write_wav

```text
audio.write_wav(path: String, clip: AudioClip, format: String = "float32") -> Unit
```

Write an immutable clip as native WAV: float32 or pcm16. Conversion and clipping are explicit format choices. Requires import aner.audio.
