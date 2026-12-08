# geo in Aner 0.1.3

See the requirements of the selected operation.

`import aner.geo`

## geo.contains

```text
geo.contains(extent: GeoExtent, position: GeoPosition) -> Bool
```

Aner Geography; requires import aner.geo and an updated native runtime. Test inclusive geographic rectangle membership with explicit antimeridian wrapping. This is not a point-in-polygon or administrative-area lookup.

## geo.east

```text
geo.east(extent: GeoExtent) -> Float64
```

Aner Geography; requires import aner.geo and an updated native runtime. Extract the eastern longitude bound in decimal degrees.

## geo.extent

```text
geo.extent(west: Float64, south: Float64, east: Float64, north: Float64) -> GeoExtent
```

Aner Geography; requires import aner.geo and an updated native runtime. Construct a checked longitude/latitude rectangle; west greater than east wraps across the antimeridian. Bounds use degrees and retain a geographic rather than projected meaning.

## geo.geojson

```text
geo.geojson(position: GeoPosition) -> String
```

Aner Geography; requires import aner.geo and an updated native runtime. Serialize a GeoJSON Point geometry in longitude,latitude order, preserving Float64 precision. A geometry is not a choropleth FeatureCollection.

## geo.great_circle_distance

```text
geo.great_circle_distance(a: GeoPosition, b: GeoPosition) -> Quantity<m>
```

Aner Geography; requires import aner.geo and an updated native runtime. Approximate surface distance on a sphere with radius 6371008.8 meters, returned as Quantity<m>. This is not an ellipsoidal geodesic, route, altitude-aware distance or uncertainty estimate. Import aner.units for explicit Quantity annotations or conversions.

## geo.latitude

```text
geo.latitude(position: GeoPosition) -> Float64
```

Aner Geography; requires import aner.geo and an updated native runtime. Extract latitude in decimal degrees; this is an explicit raw numeric boundary.

## geo.longitude

```text
geo.longitude(position: GeoPosition) -> Float64
```

Aner Geography; requires import aner.geo and an updated native runtime. Extract longitude in decimal degrees; this is an explicit raw numeric boundary.

## geo.north

```text
geo.north(extent: GeoExtent) -> Float64
```

Aner Geography; requires import aner.geo and an updated native runtime. Extract the northern latitude bound in decimal degrees.

## geo.position

```text
geo.position(longitude: Float64, latitude: Float64) -> GeoPosition
```

Aner Geography; requires import aner.geo and an updated native runtime. Construct a checked immutable WGS84 longitude/latitude location. Int64 is not implicitly promoted. No altitude, datum transformation or geocoding.

## geo.south

```text
geo.south(extent: GeoExtent) -> Float64
```

Aner Geography; requires import aner.geo and an updated native runtime. Extract the southern latitude bound in decimal degrees.

## geo.west

```text
geo.west(extent: GeoExtent) -> Float64
```

Aner Geography; requires import aner.geo and an updated native runtime. Extract the western longitude bound in decimal degrees.
