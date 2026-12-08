# speech in Aner 0.1.3

See the requirements of the selected operation.

`import aner.speech`

## speech.activity

```text
speech.activity(max_segments: Int64 = 1024) -> SpeechActivity
```

Native speech activity. Requires import aner.speech.

## speech.activity_session_id

```text
speech.activity_session_id(value: SpeechActivity, index: Int64) -> Int64
```

Read speech activity intervals on the original source sample clock; forced ends are explicit. Requires import aner.speech.

## speech.activity_source_id

```text
speech.activity_source_id(value: SpeechActivity, index: Int64) -> Int64
```

Read speech activity intervals on the original source sample clock; forced ends are explicit. Requires import aner.speech.

## speech.available

```text
speech.available() -> Bool
```

Report whether this binary includes the pinned native Whisper inference engine; this does not imply any model is loaded. Requires import aner.speech.

## speech.backend

```text
speech.backend(value: SpeechTranscript) -> String
```

Native speech backend. Requires import aner.speech.

## speech.backend_identity

```text
speech.backend_identity() -> String
```

Native speech backend identity. Requires import aner.speech.

## speech.cer

```text
speech.cer(reference: String, hypothesis: String, casefold: Bool = false, include_spaces: Bool = true) -> Float64
```

Compute character error rate over Unicode scalars, with explicit case and space policy; grapheme clusters are not inferred. Requires import aner.speech.

## speech.clock

```text
speech.clock(value: SpeechTranscript) -> String
```

Native speech clock. Requires import aner.speech.

## speech.close

```text
speech.close(value: SpeechModel) -> Unit
```

Native speech close. Requires import aner.speech.

## speech.corpus

```text
speech.corpus(value: SpeechTranscript, id: String = "transcript", role: String = "inference") -> TextCorpus
```

Bridge transcript text into an immutable aner.nlp corpus with explicit document ID and role. This does not refit an analyzer or tokenizer. Requires import aner.speech.

## speech.count

```text
speech.count(value: SpeechActivity) -> Int64
```

Read speech activity intervals on the original source sample clock; forced ends are explicit. Requires import aner.speech.

```text
speech.count(value: SpeechTranscript) -> Int64
```

Native speech count. Requires import aner.speech.

## speech.ctc_greedy

```text
speech.ctc_greedy(logits: Tensor, vocabulary: List, blank: Int64 = 0, frame_seconds: Float64 = 0.02, origin_seconds: Float64 = 0.0, language: String = "und", model: String = "ctc-external") -> SpeechTranscript
```

Greedily decode finite CPU [T,V] logits with an explicit vocabulary/blank. Collapse repeats separated by blanks; concatenate pieces literally. Requires import aner.speech.

## speech.end

```text
speech.end(value: SpeechActivity, index: Int64) -> Float64
```

Read speech activity intervals on the original source sample clock; forced ends are explicit. Requires import aner.speech.

```text
speech.end(value: SpeechTranscript, index: Int64) -> Float64
```

Read a validated transcript field. Scores are mean token probabilities where supplied, not calibrated confidence. Requires import aner.speech.

## speech.flush_into

```text
speech.flush_into(value: SpeechVAD, output: SpeechActivity) -> Unit
```

Native speech flush into. Requires import aner.speech.

## speech.forced

```text
speech.forced(value: SpeechActivity, index: Int64) -> Bool
```

Read speech activity intervals on the original source sample clock; forced ends are explicit. Requires import aner.speech.

## speech.language

```text
speech.language(value: SpeechTranscript) -> String
```

Native speech language. Requires import aner.speech.

## speech.load

```text
speech.load(path: String, device: String = "cpu", threads: Int64 = 4, max_seconds: Float64 = 300.0) -> SpeechModel
```

Load local user-supplied compatible weights into one bounded native CPU model context. No network, shell or automatic download. Requires import aner.speech.

## speech.loaded

```text
speech.loaded(value: SpeechModel) -> Bool
```

Native speech loaded. Requires import aner.speech.

## speech.model

```text
speech.model(value: SpeechTranscript) -> String
speech.model(value: SpeechModel) -> String
```

Native speech model. Requires import aner.speech.

## speech.process_into

```text
speech.process_into(value: SpeechVAD, audio: AudioClip, output: SpeechActivity) -> Unit
speech.process_into(value: SpeechVAD, audio: AudioBlock, output: SpeechActivity) -> Unit
```

Process matching-rate multichannel audio with channel-averaged RMS energy, retaining partial windows and hysteresis without copying source samples; gaps cannot extend pre-roll across sources. Requires import aner.speech.

## speech.reset

```text
speech.reset(value: SpeechVAD) -> Unit
```

Native speech reset. Requires import aner.speech.

## speech.score

```text
speech.score(value: SpeechTranscript, index: Int64) -> Float64
```

Read a validated transcript field. Scores are mean token probabilities where supplied, not calibrated confidence. Requires import aner.speech.

## speech.segment_text

```text
speech.segment_text(value: SpeechTranscript, index: Int64) -> String
```

Read a validated transcript field. Scores are mean token probabilities where supplied, not calibrated confidence. Requires import aner.speech.

## speech.session_id

```text
speech.session_id(value: SpeechTranscript) -> Int64
```

Native speech session id. Requires import aner.speech.

## speech.source_id

```text
speech.source_id(value: SpeechTranscript) -> Int64
```

Native speech source id. Requires import aner.speech.

## speech.speaking

```text
speech.speaking(value: SpeechVAD) -> Bool
```

Native speech speaking. Requires import aner.speech.

## speech.start

```text
speech.start(value: SpeechActivity, index: Int64) -> Float64
```

Read speech activity intervals on the original source sample clock; forced ends are explicit. Requires import aner.speech.

```text
speech.start(value: SpeechTranscript, index: Int64) -> Float64
```

Read a validated transcript field. Scores are mean token probabilities where supplied, not calibrated confidence. Requires import aner.speech.

## speech.summary

```text
speech.summary(value: SpeechModel) -> String
speech.summary(value: SpeechTranscript) -> String
speech.summary(value: SpeechVAD) -> String
speech.summary(value: SpeechActivity) -> String
```

Native speech summary. Requires import aner.speech.

## speech.text

```text
speech.text(value: SpeechTranscript) -> String
```

Native speech text. Requires import aner.speech.

## speech.token_count

```text
speech.token_count(value: SpeechTranscript) -> Int64
```

Native speech token count. Requires import aner.speech.

## speech.token_end

```text
speech.token_end(value: SpeechTranscript, index: Int64) -> Float64
```

Read a validated transcript field. Scores are mean token probabilities where supplied, not calibrated confidence. Requires import aner.speech.

## speech.token_id

```text
speech.token_id(value: SpeechTranscript, index: Int64) -> Int64
```

Read a validated transcript field. Scores are mean token probabilities where supplied, not calibrated confidence. Requires import aner.speech.

## speech.token_score

```text
speech.token_score(value: SpeechTranscript, index: Int64) -> Float64
```

Read a validated transcript field. Scores are mean token probabilities where supplied, not calibrated confidence. Requires import aner.speech.

## speech.token_start

```text
speech.token_start(value: SpeechTranscript, index: Int64) -> Float64
```

Read a validated transcript field. Scores are mean token probabilities where supplied, not calibrated confidence. Requires import aner.speech.

## speech.token_timed

```text
speech.token_timed(value: SpeechTranscript, index: Int64) -> Bool
```

Read a validated transcript field. Scores are mean token probabilities where supplied, not calibrated confidence. Requires import aner.speech.

## speech.transcribe

```text
speech.transcribe(value: SpeechModel, audio: AudioClip, language: String = "en", translate: Bool = false, token_timestamps: Bool = true) -> SpeechTranscript
```

Transcribe one bounded clip natively. Downmix/resample once to 16 kHz; preserve source origin and model identity. Token timing is an estimate. Requires import aner.speech.

## speech.transcript

```text
speech.transcript(texts: List, intervals: Tensor, language: String = "und", model: String = "imported", source_id: Int64 = 0, session_id: Int64 = 0) -> SpeechTranscript
```

Import explicit UTF-8 segment texts and CPU Nx2 second intervals, preserving provenance and validation. Requires import aner.speech.

## speech.vad

```text
speech.vad(rate: Int64 = 16000, onset: Float64 = 0.02, offset: Float64 = 0.01, min_speech_ms: Int64 = 100, silence_ms: Int64 = 200, pre_roll_ms: Int64 = 100, max_speech_ms: Int64 = 30000, window_ms: Int64 = 20) -> SpeechVAD
```

Create bounded windowed RMS hysteresis speech activity state. This energy detector does not identify speech semantically. Requires import aner.speech.

## speech.wer

```text
speech.wer(reference: String, hypothesis: String, casefold: Bool = false) -> Float64
```

Compute Unicode-aware word error rate; punctuation is retained and case folding is opt-in. Empty-reference/nonempty-hypothesis is undefined and rejected. Requires import aner.speech.
