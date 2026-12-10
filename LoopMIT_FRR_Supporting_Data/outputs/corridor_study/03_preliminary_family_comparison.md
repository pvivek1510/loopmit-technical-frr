# First Mumbai–Bengaluru corridor-family terrain comparison

**Purpose:** decide which geographic families deserve proper route engineering. These numbers are *not* candidate Hyperloop alignments.

| Broad family | Straight links between city-centre waypoints | Sampled elevation range | Sum of absolute 1 km ground-elevation changes |
|---|---:|---:|---:|
| Western: Panvel–Pune–Satara–Kolhapur–Belagavi–Hubballi–Tumakuru | 887.6 km | 0–1,000 m | 12,479 m |
| Inland: Panvel–Pune–Solapur–Vijayapura–Hubballi–Tumakuru | 1,002.5 km | 0–955 m | 9,209 m |

The inland place-centre polyline is **114.9 km (12.9%) longer** than the western one, but has **26.2% less summed sampled elevation change**. This is a terrain-screening trade-off, **not** an earthworks, energy, speed, cost, or sustainability result. Both share the difficult Mumbai–Panvel–Pune approach in this schematic comparison. A lower sum of raw ground changes does not imply a cheaper tube; the tube can bridge, cut, tunnel or change its route.

## How it was calculated

`work/find_corridor_centers.py` extracted OSM `place=city` points and OSM IDs from the downloaded national India PBF. `work/compare_corridor_families.py` joined named city points by straight lines, sampled them approximately every 1 km, and read the project's 0.01° Copernicus terrain grid. Raw outputs, waypoint lists and segment distances are in `osm_place_centers.json` and `corridor_family_terrain_comparison.json`.

Mumbai and Bengaluru *city centres* are temporary common numerical anchors because a defensible BKC/Yelahanka station parcel and approach are not yet fixed. Places between them are **search-region markers**, not required stops or proposed stations. Straight links can cross water, cities, buildings or protected areas. The sampled DEM is a digital surface model; the minimum near 0 m is coastal and should not be read as a surveyed ground level. The absolute-change sum is sensitive to sample spacing and DEM artifacts. No curvature or land feasibility check has been applied to these place-centre lines.

## Decision from this comparison

Carry **both** families forward. The shorter western family is the primary length benchmark; the inland family tests whether smoother broad terrain can compensate for extra length after geometry, supports/tunnels, exclusions and terminal access are evaluated. Neither is selected as a winner.

## Next computation

For each family, create a broad corridor envelope around its waypoints, then optimize multiple curves under explicit radius and exclusion checks. Compare common terminal areas. The final report should use quantities from those designed candidate paths rather than the city-centre links above.

## Source links

- [Copernicus DEM](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM)
- [Geofabrik India OSM extract](https://download.geofabrik.de/asia/india.html)
- [NICDC Bengaluru–Mumbai Industrial Corridor executive summary](https://www.nicdc.in/images/documents/BMIC_Executive_Summary_Report..pdf)
