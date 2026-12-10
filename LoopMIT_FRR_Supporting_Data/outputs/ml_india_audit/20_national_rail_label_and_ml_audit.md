# India-wide rail labels and geographic ML audit

**Status:** completed exploratory national proxy-label experiment, 1 December 2026. This is not a validated India-wide Hyperloop construction classifier.

## Research question

Can terrain and simple rail-way geometry from public data reliably predict the *observed OSM tags* for Indian railways in regions excluded from training? This tests whether ML contributes a defensible screening signal. It does not test which construction type a new Hyperloop line should use.

## Source and reproducible data

The local Geofabrik India OSM extract (`work/data/india-latest.osm.pbf`) was filtered to `railway=rail`, excluding service sidings, yards, spurs and crossovers. `work/export_rail_ways_india.py` exported 55,950 ways with valid geometry to `outputs/rail_ways_india.geojsonl.gz`. The exported archive SHA-256 and counts are in `national_label_audit.json`. The terrain inputs are the project's Copernicus GLO-90-derived 0.01° India rasters; this overview resolution is about 1 km, not native 90 m. Features are midpoint elevation, local relief and slope; endpoint elevation change, mean grade proxy and bearing change; and, in a separate run, OSM way length. Raw feature table: `national_features.csv`.

The labels are *proxy OSM tags*: `tunnel`, `bridge_tagged`, and `surface_proxy` when neither tag is present. Untagged is **not confirmed surface construction**. Bridge-tagged includes bridges and does **not mean viaduct**. Among all 55,950 ways, 711 are tunnel-tagged, 19,350 bridge-tagged, and 35,889 surface proxies. Only 108 ways explicitly use `bridge=viaduct`; this is too sparse and geographically uncertain for a robust standalone nationwide viaduct class. Ways are OSM mapping units rather than independent built structures.

| Longitude test band | Tunnel-tagged ways | Bridge-tagged ways | Surface proxies |
|---|---:|---:|---:|
| West, ≤76°E | 374 | 4,623 | 8,321 |
| Central, >76°E to ≤83°E | 126 | 9,077 | 16,230 |
| East, >83°E | 211 | 5,650 | 11,338 |

## Evaluation

Each band is held out in turn; the other two train the model. This is a geographic test, avoiding a random split across adjacent ways. We compare a class-balanced logistic regression with a class-balanced random forest. Every model is run with terrain/geometry features only and again with OSM way length. No latitude/longitude is given to the model, though region-related terrain patterns can still be learned. Code: `work/evaluate_india_rail_ml.py`; full class-wise results: `geographic_holdout_metrics.csv`.

| Holdout | Forest balanced accuracy, without length | Forest tunnel precision / recall, without length | Logistic tunnel precision / recall, without length |
|---|---:|---:|---:|
| West | 0.616 | 0.308 / 0.171 | 0.151 / 0.711 |
| Central | 0.605 | 0.093 / 0.111 | 0.027 / 0.183 |
| East | 0.667 | 0.201 / 0.336 | 0.080 / 0.773 |

The forest's bridge-tagged recall without length is 0.858–0.878 across bands, and surface-proxy recall is 0.793–0.827. These are evaluations against OSM tags, **not verified built-structure truth**. Tunnel performance is weak, especially in central India: with that band held out, forest tunnel precision is 0.093 and recall is 0.111. Logistic regression improves tunnel recall in the west and east at the cost of many false alarms. Adding way length raises some balanced-accuracy scores (for logistic regression: 0.685→0.788 west, 0.553→0.642 central, 0.720→0.802 east), but way length can reflect OSM segmentation, not a terrain mechanism. A high overall accuracy would be misleading given the few tunnel tags; class-wise precision and recall govern interpretation.

## Decision for Innoquest

Do **not** show this as an India-wide map of where Hyperloop viaducts or tunnels should go, or claim the model can assign construction types. The model is a small supporting experiment: public Indian rail tags contain some learnable geographic pattern, but the rare and uncertain labels prevent a reliable national construction recommendation. The main study remains the measured terrain atlas and the physics-based route/profile/structure analysis. An optional slide may show the national label counts and geographic holdout failure, explaining why the engineering model and site evidence are necessary. The FRR can include the negative result because it is reproducible and relevant to method selection.

## Limits and next evidence gate

The OSM extract has no independent field or imagery audit of the labels, no systematic mapping-completeness estimate, and no grouping of multiple ways belonging to the same structure. The terrain overview has approximately 1 km cells, which cannot resolve portals, short bridges, or local slopes. OSM tag conventions and coverage may differ across states. A stronger classifier would require verified structure inventory, class definitions, and structure-level geographic validation. Those data are not present, so model output must not drive the construction allocation or animation.
