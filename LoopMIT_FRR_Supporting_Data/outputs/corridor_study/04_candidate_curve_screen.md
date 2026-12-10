# Candidate curve geometry screen

**Status: exploratory centreline shapes, not proposed buildable alignments.** Source figure: [report copy](../../../LoopMIT_FRR_Overleaf_Expanded/candidate_curve_screen.jpg). Full sampled geometries: `candidate_curve_geometries.json`; metrics: `candidate_curve_screen.json`. Reproduce with `work/screen_candidate_curves.py`.

## What was tested

Two corridor families were represented by continuous weighted cubic splines through or near their mapped city-centre waypoints. The calculations use a local kilometre projection at 16°N and analytic spline derivatives for horizontal radius. The minimum reference radius is `R = v²/a = 25.69 km` at 700 km/h and 0.15 g unbanked lateral acceleration. This is a conservative *screening scenario* based on Hardt's published speed and passenger lateral-acceleration figures, not a certified standard or a claim about banked operation.

| Family and smoothing | Length | Minimum analytic radius | Maximum waypoint shift | India land-mask samples | Radius screen |
|---|---:|---:|---:|---:|---|
| Western, exact waypoints | 892.2 km | 67.22 km | 0 km | 99.52% | Pass |
| Western, modest smoothing | 885.9 km | 104.52 km | 7.6 km | 99.68% | Pass |
| Inland, exact waypoints | 1,024.9 km | 45.94 km | 0 km | 99.60% | Pass |
| Inland, modest smoothing | 1,018.2 km | 57.00 km | 9.5 km | 99.32% | Pass |

The older A* terrain path had a 3.36 km minimum sampled radius and failed the same scenario. The four new splines pass the *mathematical* radius check, but all include samples outside the India land mask, likely including the Mumbai coastal crossing. Land-mask samples alone do not classify water crossings or allow them; they flag a need for more detailed crossing analysis.

We also tested stronger smoothing. It can improve radius while shifting the line 20–59 km away from its defining waypoints; one inland case even fails the radius screen. Those shapes are **discarded**. The figure shows only exact and modest smoothing. This demonstrates why a large radius by itself is not a useful route-selection result.

## Interpretation

The western family remains about 130 km shorter than the inland family for these curve shapes. That distance difference is real *within this simplified waypoint method* but cannot yet be traded against tunnel or viaduct amounts. The splines are not optimized for land, settlements, water, geology, protected areas or construction quantities. City centres should eventually be search-region markers, not mandatory pass-through points. Station parcels at BKC and Yelahanka remain unresolved; the curves still use common Mumbai and Bengaluru city-centre anchors.

## Next gate

1. Replace city-centre anchors with justified terminal-area envelopes and model how the metropolitan approaches change length and structure needs.
2. Add waterway, settlement, protected-area and land constraints before selecting a horizontal candidate. No current spline passes this gate.
3. Fit a continuous tube vertical profile to each surviving curve, then calculate grade, vertical curvature, ground clearance, cut/fill, support height and potential tunnel cover. Only then compare construction types by section.

## Sources

- [Hardt Hyperloop product specifications](https://docs.hardt.global/what-is-hyperloop/hyperloop-product-specifications).
- [Delft Hyperloop, Comparison of Hyperloop Vertical Alignments (2021)](https://www.becking.dev/research/hyperloop-vertical-alignments.pdf), especially §17.1 on iterative corridor design and curve radius.
- [Copernicus DEM](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM).
- [Geofabrik India OSM extract](https://download.geofabrik.de/asia/india.html) for city-centre waypoints.
