# Case — Geospatial Digital Twin

## Problem hypothesis
A field or facility team may need a shared spatial view of assets, observations, and change over time. Select a bounded site and decision workflow.

## MVP outcome
An interactive map showing a small set of spatial layers and timestamped observations, with a clear indication of data source and freshness.

## Build sequence
1. Choose a site and decision question.
2. Gather permitted boundary, asset, and environmental data.
3. Validate coordinate systems and geometry quality in QGIS.
4. Store spatial features in PostGIS.
5. Expose filtered spatial data through an API.
6. Build an interactive map with time filters.
7. Add a simple 3D scene only if it clarifies the target workflow.
8. Integrate IoT readings or satellite-derived indicators as a later milestone.

## Candidate stack
QGIS, PostGIS, GeoPandas, GDAL, Python, a web map library, and optionally Three.js.

## Evaluation
Check spatial accuracy, data freshness, layer provenance, query performance, and whether users can answer the target operational question.

## Constraints
Satellite products have resolution, revisit, cloud, and processing limitations. A digital twin is not automatically a real-time or physically accurate simulation; describe exactly what is represented and how often it updates.
