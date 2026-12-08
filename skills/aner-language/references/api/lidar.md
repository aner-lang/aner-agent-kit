# lidar in Aner 0.1.3

See the requirements of the selected operation.

`import aner.lidar`

## lidar.cell_count

```text
lidar.cell_count(grid: LidarGrid, column: Int64, row: Int64) -> Int64
```

Get an exact count at zero-based column and row indices. Empty cells have a count of zero. Requires import aner.lidar.

## lidar.cell_max

```text
lidar.cell_max(grid: LidarGrid, column: Int64, row: Int64) -> Float64
```

Return maximum source Z in an occupied cell. Check cell_count before reading elevation. Requires import aner.lidar.

## lidar.cell_mean

```text
lidar.cell_mean(grid: LidarGrid, column: Int64, row: Int64) -> Float64
```

Return mean source Z in an occupied cell. Check cell_count before reading elevation. Requires import aner.lidar.

## lidar.cell_min

```text
lidar.cell_min(grid: LidarGrid, column: Int64, row: Int64) -> Float64
```

Return minimum source Z in an occupied cell. Check cell_count before reading elevation. Requires import aner.lidar.

## lidar.columns

```text
lidar.columns(grid: LidarGrid) -> Int64
```

Return the number of horizontal grid cells. Requires import aner.lidar.

## lidar.context

```text
lidar.context(memory_mb: Int64 = 256) -> LidarContext
```

Create a serial LiDAR context with a working memory budget in MiB. Requires import aner.lidar.

## lidar.context_with

```text
lidar.context_with(execution: ParallelContext, memory_mb: Int64 = 256) -> LidarContext
```

Reuse a local CPU executor and set a working memory budget in MiB. Requires import aner.lidar.

## lidar.count

```text
lidar.count(grid: LidarGrid) -> Int64
```

Return the exact number of selected returns in the analytical grid. Requires import aner.lidar.

## lidar.counts

```text
lidar.counts(grid: LidarGrid) -> List
```

Copy at most 10000 exact Int64 cell counts in row-major order from the lowest Y interval. Requires import aner.lidar.

## lidar.crs_wkt

```text
lidar.crs_wkt(selection: LidarSelection) -> String
```

Read the source coordinate system description as WKT, or an empty String when unavailable. Requires import aner.lidar.

## lidar.grid

```text
lidar.grid(selection: LidarSelection, cell_size: Float64) -> LidarGrid
```

Scan the full selection into cells anchored at the window origin. Each occupied cell records its count and minimum, maximum, and mean source Z. Requires import aner.lidar.

## lidar.metadata

```text
lidar.metadata(selection: LidarSelection) -> String
```

Describe source point count, point format, source-space bounds, scale, offset, and CRS availability. Requires import aner.lidar.

## lidar.open

```text
lidar.open(context: LidarContext, path: String) -> LidarSelection
```

Inspect and open a regular local uncompressed LAS 1.4 file with point format 6, 7, or 8. Requires import aner.lidar.

## lidar.peak_workers

```text
lidar.peak_workers(grid: LidarGrid) -> Int64
```

Return the actual peak number of local workers recorded for the grid. Requires import aner.lidar.

## lidar.rows

```text
lidar.rows(grid: LidarGrid) -> Int64
```

Return the number of vertical grid cells. Requires import aner.lidar.

## lidar.source_count

```text
lidar.source_count(selection: LidarSelection) -> Int64
```

Read the LAS header count before selection. Requires import aner.lidar.

## lidar.summary

```text
lidar.summary(grid: LidarGrid) -> String
```

Describe the completed analytical grid. Requires import aner.lidar.

## lidar.where_class

```text
lidar.where_class(selection: LidarSelection, classification: Int64, include_withheld: Bool = false) -> LidarSelection
```

Choose a LAS classification code from 0 through 255 and an explicit withheld flag policy. Requires import aner.lidar.

## lidar.window

```text
lidar.window(selection: LidarSelection, xmin: Float64, ymin: Float64, xmax: Float64, ymax: Float64) -> LidarSelection
```

Choose an XY window in source units. Lower edges are inclusive and upper edges exclusive. Requires import aner.lidar.
