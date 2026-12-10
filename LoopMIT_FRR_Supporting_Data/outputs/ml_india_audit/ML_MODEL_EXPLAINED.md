# Indian railway-tag ML experiment — explanation and file map

**Current experiment:** `work/evaluate_india_rail_ml.py`, run 1 December 2026. This is a supporting test of whether public rail tags generalize geographically. It is not a Hyperloop construction-type selector.

## What is predicted

Each row is one OpenStreetMap `railway=rail` **way** with valid coordinates, excluding service yards, sidings, spurs and crossovers. Its target label is derived from its own tags:

- `tunnel`: a positive tunnel tag;
- `bridge_tagged`: otherwise, a positive bridge tag;
- `surface_proxy`: neither tag is present.

If both tunnel and bridge tags appear, the code gives `tunnel` precedence. `surface_proxy` is untagged, not verified surface construction. `bridge_tagged` includes ordinary bridges and is not a viaduct class. There are 55,950 ways: 711 tunnel, 19,350 bridge-tagged and 35,889 surface proxies. Only 108 have explicit `bridge=viaduct`; the model does not train a separate viaduct class.

## Inputs and training

The six base numeric features are midpoint elevation, midpoint 5 km local relief, midpoint slope, absolute source-raster elevation change between way endpoints, that change divided by OSM way length as a mean-grade proxy, and absolute bearing change across the way. The first three come from the project's 0.01° Copernicus-derived rasters. The second run adds OSM way length as a seventh feature to test sensitivity to mapping segmentation. Latitude and longitude are used for geographic splitting, **not given to the classifiers**.

For each of three experiments, one longitude band is held out entirely: west (≤76°E), central (>76°E to ≤83°E), or east (>83°E). The model trains on the other two and predicts the held-out band. This is more demanding than a random row split, although it does not establish independently verified ground truth. Missing feature values are filled with training-band medians; nonfinite values are replaced before prediction.

Two algorithms are compared. Logistic regression standardizes the features and fits class-balanced linear decision boundaries (`max_iter=2000`). Random forest combines 150 decision trees (`min_samples_leaf=3`, class-balanced training, fixed seed 42). These are separate fits for every band and feature set: 3 holdouts × 2 feature sets × 2 algorithms = 12 fitted evaluations. The script saves scores, not fitted `.pkl` models.

## Results and interpretation

For the forest without way length, balanced accuracy is 0.616 west, 0.605 central and 0.667 east. Tunnel precision/recall are 0.308/0.171 west, 0.093/0.111 central and 0.201/0.336 east. The central result means only about 9% of predicted tunnel-tagged ways were tunnel-tagged in OSM, and only about 11% of ways tagged as tunnels in OSM were found. Logistic regression finds more tunnel tags in west/east but produces many false positives. Adding way length improves some scores, but way length may encode where OSM mappers split ways, rather than a physical construction relationship.

Therefore, the model provides **no defensible national tunnel or viaduct allocation for a new Hyperloop tube**. Its useful result is evidence that public tags are too incomplete and geographically unstable for that role. The construction study uses measured terrain and explicit tube-profile constraints instead.

## Exact files

| File, relative to project root | Role |
|---|---|
| `work/data/india-latest.osm.pbf` | Raw Geofabrik India OSM extract, about 1.6 GB. Original source input. |
| `work/export_rail_ways_india.py` | Extracts non-service rail ways, geometry, OSM tags and length. |
| `outputs/rail_ways_india.geojsonl.gz` | Filtered rail geometries and tags, about 6.8 MB. |
| `work/audit_india_rail_labels.py` | Counts proxy labels and records export hash. |
| `outputs/ml_india_audit/national_label_audit.json` | Counts, tag values and SHA-256 of filtered rail export. |
| `outputs/ml_india_audit/national_label_counts.csv` | Band-by-class counts and mapped kilometres. |
| `outputs/india_terrain/elevation_m.tif` | 0.01° elevation feature raster. |
| `outputs/india_terrain/local_relief_5km_m.tif` | 0.01° local-relief feature raster. |
| `outputs/india_terrain/slope_percent_1km.tif` | 0.01° slope feature raster. |
| `work/evaluate_india_rail_ml.py` | Feature extraction, three geographic train/test splits, logistic/forest fits and evaluation. |
| `outputs/ml_india_audit/national_features.csv` | Saved 55,950-row numeric ML table, about 15 MB. |
| `outputs/ml_india_audit/geographic_holdout_metrics.csv` | Precision, recall, F1, support and balanced accuracy for each fit. |
| `outputs/ml_india_audit/20_national_rail_label_and_ml_audit.md` | Research interpretation, numerical tables and limits. |
| `outputs/ml_india_audit/evaluation_stdout.txt` | Console output from the evaluation run. |

To rerun from the saved feature table, install the listed Python dependencies and run `python work/evaluate_india_rail_ml.py` from the support folder. The raw PBF, filtered geometry export and feature rasters in the table are external inputs needed only for an upstream rebuild. Preserve the archived feature table when rerunning the model. The old `work/train_indian_rail_ml.py` and `outputs/ml_pilot/` are a western-India pilot and should not be confused with this national experiment.
