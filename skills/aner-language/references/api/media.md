# media in Aner 0.1.3

See the requirements of the selected operation.

`import aner.media`

## media.audio_blocks

```text
media.audio_blocks(value: MediaSession) -> Int64
```

Read bounded common-session decode counters or state. Requires import aner.media.

## media.audio_frames

```text
media.audio_frames(value: MediaSession) -> Int64
```

Read bounded common-session decode counters or state. Requires import aner.media.

## media.audio_stream

```text
media.audio_stream(value: MediaSession) -> Int64
```

Read the selected common-session identity and original PTS origin. Requires import aner.media.

## media.available

```text
media.available() -> Bool
```

Native media available. Requires import aner.media.

## media.close

```text
media.close(value: MediaSession) -> Unit
```

Close or inspect a common native demux session. Requires import aner.media.

## media.error

```text
media.error(value: MediaSession) -> String
```

Close or inspect a common native demux session. Requires import aner.media.

## media.freeze_video

```text
media.freeze_video(frame: VideoFrameSlot, memory_mb: Int64 = 64) -> VideoFrame
```

Retain an immutable bounded video snapshot from the shared session. Outstanding snapshots share a per-slot aggregate byte quota. Requires import aner.media.

## media.has_origin

```text
media.has_origin(value: MediaSession) -> Bool
```

Read the selected common-session identity and original PTS origin. Requires import aner.media.

## media.open

```text
media.open(path: String, audio_stream: Int64 = -1, video_stream: Int64 = -1, normalize_pts: Bool = true, memory_mb: Int64 = 256) -> MediaSession
```

Open one native demux session for both selected tracks. -1 selects best; -2 disables a track. Normalize one shared PTS origin, preserving track offsets. Requires import aner.media.

## media.origin_pts_ns

```text
media.origin_pts_ns(value: MediaSession) -> Int64
```

Read the selected common-session identity and original PTS origin. Requires import aner.media.

## media.read_into

```text
media.read_into(value: MediaSession, audio: AudioBlock, video: VideoFrameSlot, timeout_ms: Int64 = 1000) -> String
```

Read one audio or video event into the corresponding reusable slot. Other statuses are timeout/end/cancelled/closed/failed; one demux prevents split-track queue deadlock. Requires import aner.media.

## media.session_id

```text
media.session_id(value: MediaSession) -> Int64
```

Read the selected common-session identity and original PTS origin. Requires import aner.media.

## media.source_id

```text
media.source_id(value: MediaSession) -> Int64
```

Read the selected common-session identity and original PTS origin. Requires import aner.media.

## media.state

```text
media.state(value: MediaSession) -> String
```

Read bounded common-session decode counters or state. Requires import aner.media.

## media.video_frames

```text
media.video_frames(value: MediaSession) -> Int64
```

Read bounded common-session decode counters or state. Requires import aner.media.

## media.video_stream

```text
media.video_stream(value: MediaSession) -> Int64
```

Read the selected common-session identity and original PTS origin. Requires import aner.media.
