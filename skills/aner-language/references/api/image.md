# image in Aner 0.1.3

See the requirements of the selected operation.

`import aner.image`

## image.area

```text
image.area(value: ImageRegions, index: Int64) -> Int64
```

Read one checked native region measurement; region indices are zero based. Requires import aner.image.

## image.available

```text
image.available(format: String) -> Bool
```

Report a compiled native format capability; does not open files. Requires import aner.image.

## image.bin

```text
image.bin(value: ImageHistogram, index: Int64) -> Int64
```

Read an exact bin count. Requires import aner.image.

## image.calibrate

```text
image.calibrate(value: Image, spacing_x: Float64, spacing_y: Float64, units: String = "pixel") -> Image
```

Metadata-only view with positive pixel spacing. Unit labels are descriptive and are not automatically converted. Requires import aner.image.

## image.capabilities

```text
image.capabilities() -> String
```

Report native format capabilities; configuration and execution never download codecs. Requires import aner.image.

## image.cast

```text
image.cast(value: Image, dtype: String, conversion: String = "exact") -> Image
```

Explicit sample conversion. Exact conversion rejects precision loss; clipping requires an explicit policy. Requires import aner.image.

## image.centroid_x

```text
image.centroid_x(value: ImageRegions, index: Int64) -> Float64
```

Read one checked native region measurement; region indices are zero based. Requires import aner.image.

## image.centroid_y

```text
image.centroid_y(value: ImageRegions, index: Int64) -> Float64
```

Read one checked native region measurement; region indices are zero based. Requires import aner.image.

## image.channel

```text
image.channel(value: Image, index: Int64) -> Image
image.channel(value: ImagePlan, index: Int64) -> ImagePlan
```

Select one channel; Image selection is a strided immutable view. Requires import aner.image.

## image.channels

```text
image.channels(value: Image) -> Int64
image.channels(value: ImageInfo) -> Int64
```

Read the exact stored sample dtype or channel count. Requires import aner.image.

## image.close

```text
image.close(value: ImageMask, radius: Int64 = 1) -> ImageMask
```

Native binary morphology with declared zero-background borders. Requires import aner.image.

## image.components

```text
image.components(value: ImageMask, connectivity: Int64 = 8) -> ImageLabels
image.components(value: ImagePlan, connectivity: Int64 = 8) -> ImagePlan
```

Exact UInt32 connected-component labels, background zero; stable first-pixel ordering with four or eight connectivity. Requires import aner.image.

## image.context

```text
image.context(memory_mb: Int64 = 512, workers: Int64 = 0, tile_rows: Int64 = 32, max_components: Int64 = 1000000) -> ImageContext
```

Create one persistent native executor and shared image-buffer byte ledger. Zero workers uses CPU admission policy; reuse this context. Requires import aner.image.

## image.context_with

```text
image.context_with(execution: ParallelContext, memory_mb: Int64 = 512, tile_rows: Int64 = 32, max_components: Int64 = 1000000) -> ImageContext
```

Borrow an existing local CPU executor. Nested/concurrent use follows aner.parallel admission rules. Requires import aner.image.

## image.contiguous

```text
image.contiguous(value: Image) -> Bool
```

Report whether the image view is contiguous. Requires import aner.image.

## image.copy

```text
image.copy(value: Image) -> Image
```

Make an explicit owned copy under the image context budget. Requires import aner.image.

## image.count

```text
image.count(value: ImageLabels) -> Int64
image.count(value: ImageRegions) -> Int64
image.count(value: ImageStatistics) -> Int64
image.count(value: ImageHistogram) -> Int64
```

Read component/region/valid-sample count. Requires import aner.image.

## image.create

```text
image.create(context: ImageContext, width: Int64, height: Int64, channels: Int64 = 1, dtype: String = "UInt8", value: Float64 = 0.0) -> Image
```

Create a typed constant image. Integer values must be exactly representable. Requires import aner.image.

## image.crop

```text
image.crop(value: Image, x: Int64, y: Int64, width: Int64, height: Int64) -> Image
```

Read-only ROI view; retains the parent allocation and updates physical origin. Requires import aner.image.

## image.cutoff

```text
image.cutoff(value: ImageHistogram) -> Float64
```

Return the deterministic Otsu threshold for this histogram. Requires import aner.image.

## image.dilate

```text
image.dilate(value: ImageMask, radius: Int64 = 1) -> ImageMask
```

Native binary morphology with declared zero-background borders. Requires import aner.image.

## image.dtype

```text
image.dtype(value: Image) -> String
image.dtype(value: ImageInfo) -> String
```

Read the exact stored sample dtype or channel count. Requires import aner.image.

## image.erode

```text
image.erode(value: ImageMask, radius: Int64 = 1) -> ImageMask
```

Native binary morphology with declared zero-background borders. Requires import aner.image.

## image.features

```text
image.features(value: Image, dtype: String = "Float64") -> Tensor
image.features(value: ImageRegions, dtype: String = "Float64") -> Tensor
```

Owned rank-two features: Image uses one HWC-order row; Regions uses area,physical_area,centroid_x,centroid_y,width,height,mean,minimum,maximum. Empty/undefined regions fail. Requires import aner.image.

## image.flip

```text
image.flip(value: Image, axis: String = "horizontal") -> Image
```

Flip pixels and physical coordinate mapping. Requires import aner.image.

## image.format

```text
image.format(value: ImageInfo) -> String
```

Read the detected format, independent of filename extension. Requires import aner.image.

## image.from_frame

```text
image.from_frame(context: ImageContext, frame: VideoFrame) -> Image
image.from_frame(context: ImageContext, frame: VideoFrameSlot) -> Image
```

Explicit immutable RGB8 frame copy retaining source/session/sequence/timestamps. Requires import aner.image.

## image.from_tensor

```text
image.from_tensor(context: ImageContext, samples: Tensor, dtype: String = "native", layout: String = "HW", scale: Float64 = 1.0, offset: Float64 = 0.0) -> Image
```

Owned CPU copy; native preserves Tensor dtype. Integer conversions must be exact. No hidden device readback. Requires import aner.image.

## image.gaussian

```text
image.gaussian(value: Image, sigma: Float64 = 1.0, border: String = "reflect", invalid: String = "reject") -> Image
image.gaussian(value: ImagePlan, sigma: Float64 = 1.0, border: String = "reflect", invalid: String = "reject") -> ImagePlan
```

Separable native Gaussian filter with explicit border and invalid-sample policy. Requires import aner.image.

## image.grayscale

```text
image.grayscale(value: Image, method: String = "mean") -> Image
```

Explicit channel reduction; no hidden gamma or ICC transformation. Requires import aner.image.

## image.height

```text
image.height(value: Image) -> Int64
image.height(value: ImageMask) -> Int64
image.height(value: ImageLabels) -> Int64
image.height(value: ImageInfo) -> Int64
```

Read image dimensions without copying pixels. Requires import aner.image.

## image.histogram

```text
image.histogram(value: Image, bins: Int64 = 256, minimum: Float64 = 0.0, maximum: Float64 = 255.0, channel: Int64 = 0, invalid: String = "reject") -> ImageHistogram
```

Exact integer bin counts in an explicit inclusive range; out-of-range finite samples fail. Requires import aner.image.

## image.image

```text
image.image(value: ImageMask) -> Image
image.image(value: ImageResult) -> Image
```

Return the immutable numeric image associated with this result. Requires import aner.image.

## image.inspect

```text
image.inspect(context: ImageContext, path: String, page: Int64 = 0) -> ImageInfo
```

Read a typed header without decoding pixel storage. Requires import aner.image.

## image.intensity_maximum

```text
image.intensity_maximum(value: ImageRegions, index: Int64) -> Float64
```

Read one checked native region measurement; region indices are zero based. Requires import aner.image.

## image.intensity_mean

```text
image.intensity_mean(value: ImageRegions, index: Int64) -> Float64
```

Read one checked native region measurement; region indices are zero based. Requires import aner.image.

## image.intensity_minimum

```text
image.intensity_minimum(value: ImageRegions, index: Int64) -> Float64
```

Read one checked native region measurement; region indices are zero based. Requires import aner.image.

## image.intensity_sum

```text
image.intensity_sum(value: ImageRegions, index: Int64) -> Float64
```

Read one checked native region measurement; region indices are zero based. Requires import aner.image.

## image.invalid

```text
image.invalid(value: ImageStatistics) -> Int64
image.invalid(value: ImageHistogram) -> Int64
```

Read invalid selected sample count. Requires import aner.image.

## image.invalid_count

```text
image.invalid_count(value: ImageRegions, index: Int64) -> Int64
```

Read one checked native region measurement; region indices are zero based. Requires import aner.image.

## image.label

```text
image.label(value: ImageRegions, index: Int64) -> Int64
```

Read one checked native region measurement; region indices are zero based. Requires import aner.image.

## image.label_plot

```text
image.label_plot(value: Image, labels: ImageLabels, minimum: Float64 = 0.0, maximum: Float64 = 255.0, max_pixels: Int64 = 65536) -> Chart
```

Bounded raster preview with coordinate-aligned typed overlay. Requires import aner.image.

## image.labels

```text
image.labels(value: ImageResult) -> ImageLabels
```

Return the immutable typed pipeline result. Requires import aner.image.

## image.load

```text
image.load(context: ImageContext, path: String, page: Int64 = 0) -> Image
```

Decode a local image under the context budget; preserve sample dtype and range. Optional codecs are explicit capabilities. Requires import aner.image.

## image.load_region

```text
image.load_region(context: ImageContext, path: String, x: Int64, y: Int64, width: Int64, height: Int64, page: Int64 = 0) -> Image
```

Read a pixel region. Decoder-specific source/workspace limits still apply; this is not a universal out-of-core guarantee. Requires import aner.image.

## image.mask

```text
image.mask(value: ImageResult) -> ImageMask
```

Return the immutable typed pipeline result. Requires import aner.image.

## image.mask_plot

```text
image.mask_plot(value: Image, mask: ImageMask, minimum: Float64 = 0.0, maximum: Float64 = 255.0, max_pixels: Int64 = 65536) -> Chart
```

Bounded raster preview with coordinate-aligned typed overlay. Requires import aner.image.

## image.masked_stats

```text
image.masked_stats(value: Image, mask: ImageMask, channel: Int64 = 0, invalid: String = "reject") -> ImageStatistics
```

Statistics on selected pixels with exact validity counts. Requires import aner.image.

## image.maximum

```text
image.maximum(value: ImageStatistics) -> Float64
image.maximum(value: ImageHistogram) -> Float64
```

Read a finite bound; undefined statistics fail explicitly. Requires import aner.image.

## image.mean

```text
image.mean(value: ImageStatistics) -> Float64
```

Read a checked statistic. Variance uses the documented population denominator. Requires import aner.image.

## image.metadata

```text
image.metadata(value: Image) -> String
```

Return bounded geometry/source metadata as JSON; contains no pixel payload. Requires import aner.image.

## image.minimum

```text
image.minimum(value: ImageStatistics) -> Float64
image.minimum(value: ImageHistogram) -> Float64
```

Read a finite bound; undefined statistics fail explicitly. Requires import aner.image.

## image.open

```text
image.open(value: ImageMask, radius: Int64 = 1) -> ImageMask
```

Native binary morphology with declared zero-background borders. Requires import aner.image.

## image.orientation

```text
image.orientation(value: ImageInfo) -> Int64
```

Read retained file/page header metadata. Requires import aner.image.

## image.otsu

```text
image.otsu(value: Image, bins: Int64 = 256, invalid: String = "reject") -> ImageMask
image.otsu(value: ImagePlan, bins: Int64 = 256, invalid: String = "reject") -> ImagePlan
```

Otsu mask from the finite source range. Constant images produce empty strict-above foreground. Requires import aner.image.

## image.page

```text
image.page(value: ImageInfo) -> Int64
```

Read retained file/page header metadata. Requires import aner.image.

## image.pages

```text
image.pages(value: ImageInfo) -> Int64
```

Read retained file/page header metadata. Requires import aner.image.

## image.peak_bytes

```text
image.peak_bytes(value: ImageContext) -> Int64
```

Read context-owned allocation accounting; Tensor exports and external provider allocations have separate accounting. Requires import aner.image.

## image.physical_area

```text
image.physical_area(value: ImageRegions, index: Int64) -> Float64
```

Read one checked native region measurement; region indices are zero based. Requires import aner.image.

## image.physical_x

```text
image.physical_x(value: Image, x: Float64, y: Float64) -> Float64
```

Map a pixel-center coordinate into calibrated physical coordinates. Requires import aner.image.

## image.physical_y

```text
image.physical_y(value: Image, x: Float64, y: Float64) -> Float64
```

Map a pixel-center coordinate into calibrated physical coordinates. Requires import aner.image.

## image.pipeline

```text
image.pipeline(context: ImageContext) -> ImagePlan
```

Create an immutable reusable analysis plan using the supplied context. Requires import aner.image.

## image.plot

```text
image.plot(value: Image, minimum: Float64 = 0.0, maximum: Float64 = 255.0, max_pixels: Int64 = 65536) -> Chart
```

Bounded native PNG raster preview. Display mapping never changes analysis values. Requires import aner.image.

## image.region_height

```text
image.region_height(value: ImageRegions, index: Int64) -> Int64
```

Read one checked native region measurement; region indices are zero based. Requires import aner.image.

## image.region_width

```text
image.region_width(value: ImageRegions, index: Int64) -> Int64
```

Read one checked native region measurement; region indices are zero based. Requires import aner.image.

## image.regions

```text
image.regions(value: ImageLabels, source: Image, channel: Int64 = 0, invalid: String = "reject") -> ImageRegions
image.regions(value: ImageResult, source: Image, channel: Int64 = 0, invalid: String = "reject") -> ImageRegions
```

Measure components against the explicit original intensity image. Shape/geometry must match. Requires import aner.image.

## image.remaining_bytes

```text
image.remaining_bytes(value: ImageContext) -> Int64
```

Read context-owned allocation accounting; Tensor exports and external provider allocations have separate accounting. Requires import aner.image.

## image.resize

```text
image.resize(value: Image, width: Int64, height: Int64, filter: String = "nearest", invalid: String = "reject") -> Image
```

Resize with explicit nearest/bilinear sampling and calibrated geometry. Requires import aner.image.

## image.retained_bytes

```text
image.retained_bytes(value: Image) -> Int64
```

Read the full retained parent allocation, including pixels outside a crop. Requires import aner.image.

## image.rgb

```text
image.rgb(value: Image) -> Image
```

Explicit replication of one numeric channel into three RGB channels; alpha is not silently discarded. Requires import aner.image.

## image.rotate

```text
image.rotate(value: Image, turns: Int64 = 1) -> Image
```

Rotate by integer quarter turns without interpolation. Requires import aner.image.

## image.run

```text
image.run(value: ImagePlan, source: Image) -> ImageResult
image.run(value: ImagePlan, source: String) -> ImageResult
```

Execute the plan in order; source input and previous results remain immutable. Requires import aner.image.

## image.sample

```text
image.sample(value: Image, x: Int64, y: Int64, channel: Int64 = 0) -> Float64
image.sample(value: ImageMask, x: Int64, y: Int64, channel: Int64 = 0) -> Bool
image.sample(value: ImageLabels, x: Int64, y: Int64, channel: Int64 = 0) -> Int64
```

Read one checked scalar sample; bulk kernels avoid per-pixel language overhead. Requires import aner.image.

## image.save

```text
image.save(value: Image, path: String, format: String = "auto", quality: Int64 = 95) -> Unit
```

Write a new image file; existing files are preserved. JPEG encoding is explicitly lossy; unsupported dtype/format pairs fail. Requires import aner.image.

## image.scale

```text
image.scale(value: Image, factor: Float64, offset: Float64 = 0.0, dtype: String = "Float32") -> Image
```

Apply value*factor+offset into the explicit destination dtype. Requires import aner.image.

## image.spacing_x

```text
image.spacing_x(value: Image) -> Float64
```

Read calibrated sample spacing. Requires import aner.image.

## image.spacing_y

```text
image.spacing_y(value: Image) -> Float64
```

Read calibrated sample spacing. Requires import aner.image.

## image.stats

```text
image.stats(value: Image, channel: Int64 = 0, invalid: String = "reject") -> ImageStatistics
```

Deterministic statistics. Empty valid support has count zero and undefined moments; inspect count before moment access. Requires import aner.image.

## image.stddev

```text
image.stddev(value: ImageStatistics) -> Float64
```

Read a checked statistic. Variance uses the documented population denominator. Requires import aner.image.

## image.sum

```text
image.sum(value: ImageStatistics) -> Float64
```

Read a checked statistic. Variance uses the documented population denominator. Requires import aner.image.

## image.summary

```text
image.summary(value: Image) -> String
image.summary(value: ImageMask) -> String
image.summary(value: ImageLabels) -> String
image.summary(value: ImageRegions) -> String
```

Return a bounded native summary. Requires import aner.image.

## image.tensor

```text
image.tensor(value: Image, dtype: String = "Float32", layout: String = "NCHW", scale: Float64 = 1.0, offset: Float64 = 0.0) -> Tensor
```

Explicit detached owned CPU Tensor; supports HW/HWC/CHW/NCHW/FLAT. Scaling is explicit; invalid samples fail. Requires import aner.image.

## image.threshold

```text
image.threshold(value: Image, cutoff: Float64, above: Bool = true, invalid: String = "reject") -> ImageMask
image.threshold(value: ImagePlan, cutoff: Float64, above: Bool = true, invalid: String = "reject") -> ImagePlan
```

Create a strict threshold mask; ignored invalid samples are excluded. Requires import aner.image.

## image.units

```text
image.units(value: Image) -> String
```

Read the descriptive physical unit label. Requires import aner.image.

## image.used_bytes

```text
image.used_bytes(value: ImageContext) -> Int64
```

Read context-owned allocation accounting; Tensor exports and external provider allocations have separate accounting. Requires import aner.image.

## image.valid_count

```text
image.valid_count(value: ImageRegions, index: Int64) -> Int64
```

Read one checked native region measurement; region indices are zero based. Requires import aner.image.

## image.values

```text
image.values(value: ImageLabels) -> Tensor
image.values(value: ImageMask) -> Tensor
```

Owned HW Tensor; exact UInt32 labels use Float64, binary mask values use Float32. Requires import aner.image.

## image.variance

```text
image.variance(value: ImageStatistics) -> Float64
```

Read a checked statistic. Variance uses the documented population denominator. Requires import aner.image.

## image.width

```text
image.width(value: Image) -> Int64
image.width(value: ImageMask) -> Int64
image.width(value: ImageLabels) -> Int64
image.width(value: ImageInfo) -> Int64
```

Read image dimensions without copying pixels. Requires import aner.image.

## image.workers

```text
image.workers(value: ImageContext) -> Int64
```

Read configured native compute-worker count; this is not a claim about all provider/OS threads. Requires import aner.image.

## image.x

```text
image.x(value: ImageRegions, index: Int64) -> Int64
```

Read one checked native region measurement; region indices are zero based. Requires import aner.image.

## image.y

```text
image.y(value: ImageRegions, index: Int64) -> Int64
```

Read one checked native region measurement; region indices are zero based. Requires import aner.image.
