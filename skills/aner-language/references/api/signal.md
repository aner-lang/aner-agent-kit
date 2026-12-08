# signal in Aner 0.1.3

See the requirements of the selected operation.

`import aner.signal`

## signal.bins

```text
signal.bins(value: SignalSpectrum) -> Int64
signal.bins(value: SignalSpectrogram) -> Int64
```

Native signal bins. Requires import aner.signal.

## signal.biquad

```text
signal.biquad(rate: Int64, channels: Int64, b0: Float64, b1: Float64, b2: Float64, a1: Float64, a2: Float64) -> SignalFilter
```

Supply normalized coefficients [b0,b1,b2,a1,a2] explicitly. Requires import aner.signal.

## signal.buffered_frames

```text
signal.buffered_frames(value: SignalStream) -> Int64
```

Inspect bounded native streaming overlap storage; no managed wrapper is allocated per call. Requires import aner.signal.

## signal.channels

```text
signal.channels(value: SignalSpectrum) -> Int64
signal.channels(value: SignalSpectrogram) -> Int64
```

Native signal channels. Requires import aner.signal.

## signal.coefficient

```text
signal.coefficient(value: SignalFilter, index: Int64) -> Float64
```

Native signal coefficient. Requires import aner.signal.

## signal.features

```text
signal.features(value: AudioClip) -> Tensor
```

Return [1,C*5] CPU Float32 features: mean,RMS,peak,population standard deviation,zero-crossing rate per channel. Requires import aner.signal.

## signal.fft

```text
signal.fft(value: AudioClip, n_fft: Int64 = 0, window: String = "rectangular") -> SignalSpectrum
signal.fft(value: AudioBlock, n_fft: Int64 = 0, window: String = "rectangular") -> SignalSpectrum
```

Compute native radix-2 FFT with explicit periodic window and optional larger power-of-two zero padding. No truncation. Requires import aner.signal.

## signal.fft_size

```text
signal.fft_size(value: SignalSpectrum) -> Int64
signal.fft_size(value: SignalSpectrogram) -> Int64
```

Native signal fft size. Requires import aner.signal.

## signal.fft_tensor

```text
signal.fft_tensor(value: Tensor, rate: Int64, n_fft: Int64 = 0, window: String = "rectangular") -> SignalSpectrum
```

Native signal fft tensor. Requires import aner.signal.

## signal.filter

```text
signal.filter(rate: Int64, channels: Int64, kind: String, frequency: Float64, q: Float64 = 0.7071067811865476) -> SignalFilter
```

Create a persistent lowpass, highpass, bandpass, notch or dcblock biquad with independent channel history. Requires import aner.signal.

## signal.flush_into

```text
signal.flush_into(value: SignalStream, output: SignalSpectrogram) -> Unit
```

Emit final supported hop starts according to pad_end. Call once at EOF. Requires import aner.signal.

## signal.frames

```text
signal.frames(value: SignalSpectrogram) -> Int64
```

Native signal frames. Requires import aner.signal.

## signal.frequency

```text
signal.frequency(value: SignalSpectrum, bin: Int64) -> Float64
signal.frequency(value: SignalSpectrogram, bin: Int64) -> Float64
```

Return the physical center frequency in Hz. MFCC coefficient axes reject a Hz interpretation. Requires import aner.signal.

## signal.history

```text
signal.history(value: SignalFilter, channel: Int64, index: Int64) -> Float64
```

Native signal history. Requires import aner.signal.

## signal.hop

```text
signal.hop(value: SignalSpectrogram) -> Int64
```

Native signal hop. Requires import aner.signal.

## signal.ifft

```text
signal.ifft(value: SignalSpectrum) -> Tensor
```

Invert the full conjugate-symmetric spectrum into CPU Float32 [n_fft,channels]; this reconstructs the windowed signal. Requires import aner.signal.

## signal.imag

```text
signal.imag(value: SignalSpectrum, bin: Int64, channel: Int64 = 0) -> Float64
```

Raw unnormalized DFT imaginary part. Requires import aner.signal.

## signal.log_mel_into

```text
signal.log_mel_into(value: SignalMelPlan, powers: SignalSpectrogram, output: SignalSpectrogram) -> Unit
```

Apply a compatible power spectrogram to a reusable output; incompatible scaling is rejected. Requires import aner.signal.

## signal.magnitude

```text
signal.magnitude(value: SignalSpectrum, bin: Int64, channel: Int64 = 0) -> Float64
```

One-sided coherent amplitude; DC/Nyquist are not doubled. Requires import aner.signal.

## signal.mel_plan

```text
signal.mel_plan(rate: Int64, n_fft: Int64, bands: Int64 = 40, min_hz: Float64 = 0.0, max_hz: Float64 = 0.0, scale: String = "htk", normalization: String = "none", floor: Float64 = 1e-10, log_base: String = "natural") -> SignalMelPlan
```

Create reusable explicit HTK/Slaney triangular log-Mel recipe; floor, area normalization and logarithm are recorded in summary. Requires import aner.signal.

## signal.mfcc_into

```text
signal.mfcc_into(value: SignalSpectrogram, output: SignalSpectrogram, coefficients: Int64 = 13) -> Unit
```

Apply orthonormal DCT-II to logged Mel features including coefficient zero, with no implicit lifter or energy replacement. Requires import aner.signal.

## signal.phase

```text
signal.phase(value: SignalSpectrum, bin: Int64, channel: Int64 = 0) -> Float64
```

DFT phase angle in radians. Requires import aner.signal.

## signal.power

```text
signal.power(value: SignalSpectrum, bin: Int64, channel: Int64 = 0) -> Float64
```

One-sided mean-square power per bin. Requires import aner.signal.

## signal.process_into

```text
signal.process_into(value: SignalFilter, audio: AudioClip, output: AudioBlock) -> Unit
signal.process_into(value: SignalFilter, audio: AudioBlock, output: AudioBlock) -> Unit
```

Filter contiguous audio into a reusable output without implicit clipping or gain normalization. Requires import aner.signal.

## signal.processor

```text
signal.processor(value: SignalPlan, max_frames: Int64 = 4096) -> SignalStream
```

Create bounded persistent overlap state for chunk-invariant streaming STFT. Requires import aner.signal.

## signal.psd

```text
signal.psd(value: SignalSpectrum, bin: Int64, channel: Int64 = 0) -> Float64
```

One-sided power spectral density per Hz. Requires import aner.signal.

## signal.push_into

```text
signal.push_into(value: SignalStream, audio: AudioClip, output: SignalSpectrogram) -> Unit
signal.push_into(value: SignalStream, audio: AudioBlock, output: SignalSpectrogram) -> Unit
```

Consume contiguous audio into the reusable output. Aliases share storage; source gaps require an explicit reset. Requires import aner.signal.

## signal.ready

```text
signal.ready(value: SignalSpectrogram) -> Bool
```

Native signal ready. Requires import aner.signal.

## signal.real

```text
signal.real(value: SignalSpectrum, bin: Int64, channel: Int64 = 0) -> Float64
```

Raw unnormalized DFT real part. Requires import aner.signal.

## signal.recipe

```text
signal.recipe(value: SignalSpectrum) -> String
signal.recipe(value: SignalSpectrogram) -> String
```

Return the exact bounded JSON analysis recipe, including window/scaling/padding and compatible derived-feature settings. Requires import aner.signal.

## signal.reset

```text
signal.reset(value: SignalStream) -> Unit
signal.reset(value: SignalFilter) -> Unit
```

Reset mutable history explicitly after a source, clock or gap discontinuity. Requires import aner.signal.

## signal.retained_bytes

```text
signal.retained_bytes(value: SignalStream) -> Int64
```

Inspect bounded native streaming overlap storage; no managed wrapper is allocated per call. Requires import aner.signal.

## signal.sample_rate

```text
signal.sample_rate(value: SignalSpectrum) -> Int64
signal.sample_rate(value: SignalSpectrogram) -> Int64
```

Native signal sample rate. Requires import aner.signal.

## signal.scaling

```text
signal.scaling(value: SignalSpectrogram) -> String
```

Native signal scaling. Requires import aner.signal.

## signal.spectrogram

```text
signal.spectrogram(audio: AudioClip, plan: SignalPlan, max_frames: Int64 = 4096) -> SignalSpectrogram
```

Analyze one bounded clip, including explicit final padding from the supplied plan. Requires import aner.signal.

## signal.spectrogram_plot

```text
signal.spectrogram_plot(value: SignalSpectrogram, channel: Int64 = 0, max_cells: Int64 = 10000) -> Chart
```

Snapshot a bounded numeric-axis spectrogram with source-clock seconds and physical frequency edges. Max tile reduction preserves peaks, not integrated power. Requires import aner.signal.

## signal.spectrogram_slot

```text
signal.spectrogram_slot() -> SignalSpectrogram
```

Native signal spectrogram slot. Requires import aner.signal.

## signal.spectrum_plot

```text
signal.spectrum_plot(value: SignalSpectrum, kind: String = "psd", channel: Int64 = 0, max_points: Int64 = 2048) -> Chart
```

Snapshot a bounded native spectrum plot with frequency in Hz and explicit amplitude/power/PSD units. Requires import aner.signal.

## signal.stft_plan

```text
signal.stft_plan(rate: Int64, n_fft: Int64 = 1024, hop: Int64 = 256, window: String = "hann", scaling: String = "power", pad_end: Bool = true) -> SignalPlan
```

Create an immutable causal uncentered periodic-window STFT recipe. EOF padding occurs only at explicit flush. Requires import aner.signal.

## signal.summary

```text
signal.summary(value: SignalSpectrum) -> String
signal.summary(value: SignalSpectrogram) -> String
signal.summary(value: SignalPlan) -> String
signal.summary(value: SignalMelPlan) -> String
signal.summary(value: SignalFilter) -> String
```

Native signal summary. Requires import aner.signal.

## signal.tensor

```text
signal.tensor(value: SignalSpectrogram, layout: String = "cnn") -> Tensor
```

Copy features to CPU Float32. cnn=[1,C,F,T], sequence=[1,T,C*F]; model transfer is explicit. Requires import aner.signal.

## signal.time

```text
signal.time(value: SignalSpectrogram, frame: Int64) -> Float64
```

Return the analysis window center on the source sample clock, in seconds. Requires import aner.signal.

## signal.valid_samples

```text
signal.valid_samples(value: SignalSpectrogram, frame: Int64) -> Int64
```

Return genuine input support in a padded analysis frame. Requires import aner.signal.

## signal.value

```text
signal.value(value: SignalSpectrogram, frame: Int64, bin: Int64, channel: Int64 = 0) -> Float64
```

Native signal value. Requires import aner.signal.
