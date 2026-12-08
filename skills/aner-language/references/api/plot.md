# plot in Aner 0.1.3

See the requirements of the selected operation.

`import aner.plot`

## plot.add_line

```text
plot.add_line(chart: Chart, x: Any, y: Any, name: String) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Add a named line to a line or scatter chart using supplied equal-length numeric pairs.

## plot.add_points

```text
plot.add_points(chart: Chart, positions: List, values: Any) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Return a geographic chart with a new typed point layer. Points share the chart projection and viewport, with colors and an independent legend from their supplied values. Boundaries use only the selected installed optional pack.

```text
plot.add_points(chart: Chart, positions: List, values: Any, labels: List) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Return a geographic chart with a typed point layer, value colors, and one optional String label per position. Lengths must match. Points and labels follow the existing projection and clipping; rendering is fully offline.

## plot.annotate

```text
plot.annotate(chart: Chart, x: Float64, y: Float64, text: String) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Add escaped text at a supplied data coordinate; on geographic maps x/y are WGS84 longitude/latitude and follow the chosen projection and viewport clipping. No statistical inference.

## plot.aspect

```text
plot.aspect(chart: Chart, mode: String) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Set 3D axis scaling: auto (default) normalizes each axis independently; equal preserves relative numeric units. Use equal when all axes represent comparable physical units.

## plot.bar

```text
plot.bar(labels: List, values: Any) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Show one supplied value per String category; group counts or means must be calculated explicitly.

## plot.boundaries

```text
plot.boundaries(region: String) -> String
```

Aner Plot; requires import aner.plot and an updated native runtime. Return the selected installed optional offline catalogue as GeoJSON text for inspection or an explicit custom choropleth join. Regional features have code, name, parent_code and kind properties; world/usa retain their original schema. No network request.

## plot.box

```text
plot.box(values: Any) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Summarize observed sample spread with quartiles, median, whiskers, and outliers; whiskers are not confidence intervals.

## plot.caption

```text
plot.caption(chart: Chart, text: String) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Return a chart with source, sample, aggregation, or uncertainty context.

## plot.categories

```text
plot.categories(report: DataReport, column: String) -> Chart
```

Build 1 through 250 category counts directly from retained profile values. Exactness and source coverage remain visible; missing values are separate observations, never a category inferred from a placeholder. Requires import aner.plot and aner.data. Time O(k); chart space O(k).

## plot.choropleth

```text
plot.choropleth(geojson: String, property: String, keys: List, values: Any) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Join supplied values to supplied GeoJSON polygons by String property; no bundled boundaries, online tiles, or inferred rates.

## plot.color_label

```text
plot.color_label(chart: Chart, text: String) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Name the quantitative color scale of a colored 3D scatter chart or surface. Uncolored 3D charts reject this modifier.

## plot.color_limits

```text
plot.color_limits(chart: Chart, minimum: Float64, maximum: Float64) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Fix the finite color domain of a colored 3D chart with minimum below maximum. Out-of-range values clamp to endpoint colors; rotation and zoom preserve this scale.

## plot.company

```text
plot.company(theme: ChartTheme, name: String, background: String, foreground: String, colors: List) -> ChartTheme
```

Aner Plot; requires import aner.plot and an updated native runtime. Return a named company theme with explicit background, foreground, and palette; no logo or brand certification.

## plot.distribution

```text
plot.distribution(report: DataReport, column: String) -> Chart
plot.distribution(report: DataReport, column: String, bins: Int64) -> Chart
```

Build a distribution chart directly from a retained numeric profile sample, with explicit sample coverage and units. Missing values are excluded; Int64 magnitudes outside [-2^53,2^53] and DateTime values reject rather than silently converting to numeric axes. At most 100000 sampled values can be plotted. Requires import aner.plot and aner.data. Time O(s + bins); chart space O(s + bins).

## plot.extent

```text
plot.extent(chart: Chart, west: Float64, south: Float64, east: Float64, north: Float64) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Set a geographic viewport, clip polygons before projection, and retain the full chart color range. WGS84 longitude/latitude degrees. Geographic charts only; enables regional auto projection unless explicitly selected.

```text
plot.extent(chart: Chart, bounds: GeoExtent) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Set the geographic viewport from an immutable GeoExtent; antimeridian crossing is explicit. Geographic charts only; enables regional auto projection unless explicitly selected.

## plot.focus

```text
plot.focus(chart: Chart, key: String, padding: Float64 = 0.15) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Fit a geographic viewport around the selected feature with fractional padding on each side. Surrounding boundaries remain visible; a missing value remains no data. Geographic charts only.

## plot.geo_scatter

```text
plot.geo_scatter(positions: List, values: Any) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Plot typed geographic observations with colors from their finite numeric values and an independent point color legend. Fits a viewport to supplied positions. Fully offline; no map packs are required.

```text
plot.geo_scatter(positions: List, values: Any, labels: List) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Plot typed geographic observations with numeric value colors and one optional String label per position. Labels and values must match positions in length. Fully offline; no map packs are required.

## plot.geojson

```text
plot.geojson(path: String) -> String
```

Aner Plot; requires import aner.plot and an updated native runtime. Read a bounded local GeoJSON text file for explicit use by choropleth; no network request.

## plot.heatmap

```text
plot.heatmap(values: Any, rows: Int64, columns: Int64) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Display row-major numeric cells with explicit dimensions; no correlation or standardization is inferred.

## plot.histogram

```text
plot.histogram(values: Any, bins: Int64 = 10) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Display equal-width bin counts; one-argument calls use ten bins.

## plot.html

```text
plot.html(chart: Chart) -> String
```

Aner Plot; requires import aner.plot and an updated native runtime. Render a self-contained offline HTML String. Site dashboards and Cartesian 3D charts retain their local renderer and snapshot data; ordinary charts embed static SVG. Native data bridge provenance is embedded in the exported snapshot. No CDN, map pack or native runtime is required to view the saved page.

## plot.labels

```text
plot.labels(chart: Chart, x: String, y: String) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Return a chart with explicit axis labels; include scientific units where applicable.

```text
plot.labels(chart: Chart, x: String, y: String, z: String) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Set the three axis labels of a Cartesian 3D scatter, line or surface chart. Include units when available.

## plot.lidar_grid

```text
plot.lidar_grid(grid: LidarGrid) -> Chart
```

Plot exact return counts on the selected grid’s source XY edges. Accepts at most 1000 cells per axis and 10000 cells total. Requires import aner.plot. Requires import aner.lidar.

## plot.line

```text
plot.line(x: Any, y: Any) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Connect equal-length numeric observations in supplied order; no sorting, fitting, or aggregation.

## plot.line3d

```text
plot.line3d(x: Any, y: Any, z: Any) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Connect 1..10000 supplied finite Cartesian x/y/z observations in input order. No sorting or interpolation is inferred. Interactive rotation and zoom remain offline, with SVG fallback.

## plot.link

```text
plot.link(chart: Chart, group: String, ids: List) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Return an immutable chart with explicit stable record IDs for linked offline notebook selection. Select a site in a geographic point, bar or line view to highlight the same ID across every view in that group. Clear or Escape restores all sites. Scales remain fixed. The static SVG and ordinary unlinked plots retain their existing behavior; no network or kernel communication is needed.

## plot.map

```text
plot.map(region: String, keys: List, values: Any) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Join values to an installed optional offline boundary catalogue by its declared String key. South American country maps, Mexico and Canada use source subdivision keys (Mexico City retains legacy MX-DIF), Europe and south.america use Natural Earth ADM0_A3 keys, and all 50 states/DC counties and places Census GEOID Strings. Missing coverage is distinct from zero.

## plot.missingness

```text
plot.missingness(report: DataReport) -> Chart
```

Build an owned chart of exact per-column missing counts from the cached report; no source or table scan occurs. Chart captions and provenance preserve population size, source coverage and digests. Requires import aner.plot and aner.data. Time O(c); chart space O(c).

## plot.palette

```text
plot.palette(theme: ChartTheme, colors: List) -> ChartTheme
```

Aner Plot; requires import aner.plot and an updated native runtime. Return a theme with an explicit hexadecimal palette.

## plot.point_cloud

```text
plot.point_cloud(selection: LidarSelection, color: String = "z", max_points: Int64 = 5000, seed: Int64 = 42) -> Chart
```

Create an offline rotatable 3D preview with a deterministic sample of up to 10000 returns. Color by source elevation ("z") or recorded intensity ("intensity"). Requires import aner.plot. Requires import aner.lidar.

## plot.point_labels

```text
plot.point_labels(chart: Chart, mode: String) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Return a geographic chart with avoid (default), all, or none point label placement. Avoid hides text that cannot fit without collisions; points retain tooltips and value colors. Can be set before adding points to a map. Fully offline.

## plot.point_size

```text
plot.point_size(chart: Chart, radius: Float64) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Return a geographic chart with one uniform point radius and clear value-based sizes. Can be set before adding points to a map. Fully offline.

## plot.point_sizes

```text
plot.point_sizes(chart: Chart, values: Any, max_radius: Float64 = 14.0) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Return a geographic chart with point areas proportional to explicit finite nonnegative values, independent of point colors. Exactly one value per existing point in append order. Apply after adding all points; reset with point_size before appending again. Fully offline with optional map packs.

## plot.projection

```text
plot.projection(chart: Chart, name: String) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Select a spherical display projection: auto, equirectangular, mercator, albers, or lambert_azimuthal_equal_area. Regional parameters derive from the viewport. This changes drawing, not source coordinates or an analysis CRS. Geographic charts only.

## plot.provenance

```text
plot.provenance(chart: Chart) -> String
```

Return retained structured data bridge lineage, including source coverage, digests, selected columns, units and sampling policy where present. A title or caption edit does not erase lineage. Requires import aner.plot. Time and returned space O(lineage bytes).

## plot.rotation

```text
plot.rotation(chart: Chart, x: Float64, y: Float64, z: Float64) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Set immutable authored X/Y/Z rotations in finite degrees from -180 to 180, applied in that order around the scaled plot center. Native SVG, notebooks and saved HTML share this startup view. Interactive edits remain local and do not change this Chart.

## plot.save

```text
plot.save(chart: Chart, path: String) -> Unit
```

Aner Plot; requires import aner.plot and an updated native runtime. Export any chart to a new .svg or self-contained offline .html file. Site dashboards and Cartesian 3D charts retain their local renderer; ordinary HTML charts embed static SVG. Data bridge provenance survives both exports. Existing files are not replaced.

## plot.scatter

```text
plot.scatter(x: Any, y: Any) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Show equal-length numeric observation pairs as points; no implicit regression.

```text
plot.scatter(table: DataTable, x: String, y: String) -> Chart
plot.scatter(table: DataTable, x: String, y: String, max_points: Int64) -> Chart
```

Build a native scatter chart from paired table columns without constructing Lists or tensors in the interpreter. Pairwise missing observations are skipped within an explicit source-row prefix, units label axes, row pairing is preserved and output owns its bounded snapshot. A prefix is not a representative sample. A separately capped 64 MiB native row workspace rejects larger individual rows. Source and prefix lineage survive chart modifiers. Requires import aner.plot and aner.data. Time O(r); chart space O(max_points).

## plot.scatter3d

```text
plot.scatter3d(x: Any, y: Any, z: Any) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Plot 1..10000 finite, matching Cartesian x/y/z vectors as an immutable 3D scatter chart. Numeric Lists, arrays and vector Tensors are accepted. Rotation and zoom work offline in notebooks and saved HTML, with static SVG fallback. No map pack is required.

```text
plot.scatter3d(x: Any, y: Any, z: Any, values: Any) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Encode a fourth finite numeric variable as marker color on a fixed quantitative scale, independent of the three spatial coordinates. One value per point, at most 10000 points. Fully offline.

## plot.scatter3d_frames

```text
plot.scatter3d_frames(times: List, x: Any, y: Any, z: Any, values: Any) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Snapshot a discrete 3D time sequence with one row per time label in each of four numeric matrices. Supply nested numeric vectors or exact rank-two Tensor/NDArray matrices; every row has the same nonzero site count and all frames together contain at most 10000 observations. XYZ coordinates may move. Axis and color scales use every frame, camera and observation identity stay fixed, and no interpolation is inferred. Offline notebook/HTML controls include a time slider and Play/Pause; initially paused, one second per frame, stopping at the final frame. Static SVG shows frame zero. No map packs are required.

## plot.scatter3d_frames_table

```text
plot.scatter3d_frames_table(table: DataTable) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Snapshot a complete long-format table into the same paused offline 3D time chart. Required columns are time, site, x, y, z and value. Distinct time labels retain supplied first-seen order; stable site IDs join observations across frames regardless of CSV row order. All time/site pairs and numeric observations are required, with at most 120 frames and 10000 total records; duplicates, missing values and incomplete previews reject. Site IDs establish stable observation indices rather than visible point labels. CSV is read only during explicit aner.data collection. The resulting chart supports the same notebook, SVG and standalone HTML output without map packs or further file reads.

## plot.show

```text
plot.show(chart: Chart) -> Unit
```

Aner Plot; requires import aner.plot and an updated native runtime. Emit a chart output at this execution position; notebook output belongs to the producing cell in production and development mode.

## plot.site_dashboard

```text
plot.site_dashboard(dates: List, sites: List, positions: List, counts: List) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Build an offline interactive dashboard linking a map, daily trends, period totals, site/date coverage heatmap and summary table. Inclusive date filters and multiple site selection update every view locally. Show it inside an Aner notebook or export a self-contained HTML page. No map pack is needed for a point-only map.

```text
plot.site_dashboard(dates: List, sites: List, positions: List, counts: List, map: Chart) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Build an offline site dashboard using explicit optional boundary geometry, extent and projection from a geographic chart. Only construction of the supplied map reads its installed pack; saved output and exported HTML need neither a kernel nor packs.

## plot.site_dashboard_table

```text
plot.site_dashboard_table(table: DataTable) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Snapshot complete long-format observations into the same offline site dashboard. The inclusive daily calendar between source endpoints is expanded; site order follows first appearance. Missing counts and omitted observations become gaps, never zero. Incomplete totals and comparisons show N/A with observed subtotals and coverage. A site/date availability heatmap distinguishes measured zero from missing counts; selecting a cell focuses its site and day across every view. Mouse-drag a rectangle to select a date range and site rows; modifier-drag adds sites. Preview commits on release and Escape cancels. Duplicate keys, missing identity/coordinates and invalid numeric values still reject. Read CSV explicitly with aner.data before calling. No map pack is required.

```text
plot.site_dashboard_table(table: DataTable, map: Chart) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Create the same offline dashboard from a complete DataTable with optional explicit geographic context. Only constructing the supplied map reads its pack; exported HTML embeds the data and geometry and never rereads the CSV.

## plot.size

```text
plot.size(chart: Chart, width: Int64, height: Int64) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Return a chart with bounded explicit SVG dimensions.

## plot.subtitle

```text
plot.subtitle(chart: Chart, text: String) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Add a subtitle rendered with the shared theme subtitle typography role.

## plot.summary

```text
plot.summary(value: Chart) -> String
```

Aner Plot; requires import aner.plot and an updated native runtime. Describe the chart in plain text.

```text
plot.summary(value: ChartTheme) -> String
```

Aner Plot; requires import aner.plot and an updated native runtime. Describe the immutable chart theme in plain text.

## plot.surface3d

```text
plot.surface3d(x: Any, y: Any, z: Any) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Plot a gridded Cartesian surface with at most 10000 vertices. Supply strictly increasing x and y axis vectors, each with at least two values, and row-major z values with y rows and x columns. Genuine rank-two Tensor/NDArray shape must match. Color represents z; no interpolation or map data is inferred.

## plot.svg

```text
plot.svg(chart: Chart) -> String
```

Aner Plot; requires import aner.plot and an updated native runtime. Render a portable, self-contained SVG String.

## plot.theme

```text
plot.theme(chart: Chart, theme: Theme) -> Chart
```

Explicitly override a chart with a shared native Theme snapshot.

```text
plot.theme(name: String) -> ChartTheme
```

Aner Plot; requires import aner.plot and an updated native runtime. Create an immutable light, dark, or auto theme; no global plotting state.

```text
plot.theme(chart: Chart, theme: ChartTheme) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Return a chart with an explicit immutable theme snapshot.

## plot.time_frame

```text
plot.time_frame(chart: Chart, frame: Int64) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Select an authored zero-based captured frame for a 3D time chart. Native SVG and notebook/HTML startup use that frame; playback starts paused, global domains stay fixed, and all recorded data remains embedded. Static 3D charts reject this modifier.

## plot.title

```text
plot.title(chart: Chart, text: String) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Return a chart with a supported takeaway as its title.

## plot.usa

```text
plot.usa(keys: List, values: Any) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Join values to offline United States regions from the installed optional usa pack using postal String keys, such as CO or CA. Preserve the supplied statistic and units; missing regions remain distinct from zero.

## plot.view

```text
plot.view(chart: Chart, azimuth: Float64, elevation: Float64) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Set the initial orthographic 3D camera. Azimuth is -180..180 degrees; elevation is -90..90. Saved SVG and interactive output use the same initial view.

## plot.view_zoom

```text
plot.view_zoom(chart: Chart, zoom: Float64) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Set the immutable initial 3D zoom from 0.5 to 3.0. Source-authored zoom is shared by native SVG, notebooks and HTML; interactive current-view exports capture subsequent local edits separately.

## plot.world

```text
plot.world(keys: List, values: Any) -> Chart
```

Aner Plot; requires import aner.plot and an updated native runtime. Join values to offline world polygons from the installed optional world pack using Natural Earth ADM0_A3 String keys, such as USA or FRA. Preserve the supplied statistic and units; missing regions remain distinct from zero.
