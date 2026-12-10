# Conditional construction envelopes for four representative sections

**Status:** construction *screening* on exploratory BKC-area–Yelahanka-area spines; not a selected alignment or allocation of structure types. The figure is `representative_construction_envelopes.png`, machine-readable results `representative_construction_envelopes.json`, and reproducible script `work/compare_representative_construction.py`.

## Section selection

We took two 30 km sections on each exact-waypoint search spine: the high-relief Western Ghat approach around chainage 45–75 km and a low-relief inland comparison window (western 515–545 km; inland 315–345 km). These were selected from the same 1 km DEM profiles used in the prior vertical study. They are **illustrative stress tests**, not representative averages for the whole corridor. The Mumbai coastal crossing (around km 9–15) is deliberately excluded because its ground and environmental boundary remain unresolved.

| Section | Approximate centre (°E, °N) | 1 km sampled ground relief |
|---|---|---:|
| Western Ghat, km 45–75 | 73.38514, 18.89057 | 736.5 m |
| Western low relief, km 515–545 | 75.20962, 15.29773 | 35.9 m |
| Inland Ghat, km 45–75 | 73.36498, 18.85095 | 752.0 m |
| Inland low relief, km 315–345 | 75.67654, 17.94960 | 34.0 m |

The steep-section relief is not only a 1 km-gridding artifact: sampling the locally downloaded ~90 m Copernicus GLO-90 tile along the same km 45–75 curves at 0.1 km spacing gives 787.3 m (western) and 835.5 m (inland) ranges; see `ghat_native_dem_check.json` and `work/validate_ghat_dem.py`. The source is still a **digital surface model**, not surveyed bare-earth ground.

## Common profile and assumptions

The tube *centreline* is the prior Gaussian σ=5 km, +10 m-offset sensitivity profile. For a rough tube/works envelope, **assume** 2.0 m outer radius. This is a study envelope, not a verified external tube dimension. Compare three whole-section experiments without changing the horizontal path or profile shape:

1. **Surface/low-support baseline:** retain centreline; measure where the assumed tube bottom would need at least 1 m ground margin. Positive difference is support/embankment demand; negative difference is required *vertical cut depth proxy* at that sample. No side slopes, formation width or drainage design is included.
2. **All-elevated:** raise the entire 30 km centreline until its underside is ≥5 m above every sampled ground point. Record the required lift and resulting support heights. A single lift at the section boundary would violate continuity; transition design is not included.
3. **All-tunnel:** lower the entire centreline until the roof has ≥10 m of sampled ground above every point. Record the required lowering and cover. This **does not** prove a tunnel is possible: geology, groundwater, portals, emergency access and transition design are absent.

The 1 m, 5 m and 10 m values are **screening assumptions**. They are not quoted from Delft or Hardt and are not final design standards. We vary the outer radius from 1.8 to 2.5 m, the elevated underside clearance from 3 to 10 m, and tunnel cover from 5 to 20 m to show sensitivity.

## Results

| Section | Baseline maximum cut-depth proxy | Lift for all-elevated option | Lowering for all-tunnel option |
|---|---:|---:|---:|
| Western Ghat | 201.4 m | 205.4 m | 178.5 m |
| Western low relief | 9.5 m | 13.5 m | 36.1 m |
| Inland Ghat | 200.8 m | 204.8 m | 225.4 m |
| Inland low relief | 7.4 m | 11.4 m | 36.9 m |

Sensitivity ranges for whole-section translation: Ghat all-elevated lift remains **202.6–210.9 m** and Ghat all-tunnel lowering **173.3–235.9 m** across the specified envelope assumptions. Low-relief all-elevated lift is **9.2–19.0 m**. These are *profile translations*, not proposed pier heights or tunnel depths at every point. The Ghat values are so large that neither uniform structure option is a sensible recommendation from this simplistic test. A viable route would need **local route/profile changes and mixed works**, then checks on continuous transitions, foundations, land and subsurface conditions.

The profile in the low-relief windows still sits above and below individual DEM samples. Low regional relief does not mean a tube can simply be laid on the ground: drainage, crossings, local cut/fill and supports may still be required. The inland family is longer, so a section comparison cannot alone pick a corridor winner.

## How railway evidence is used

The nearby [MRVC Panvel–Karjat executive summary](https://mrvc.indianrailways.gov.in/uploads/1_%20MRVC-PK-Ex%20Sum-261017MG%28JP%29%20-%20Modified.pdf) describes a 29.5 km conventional railway project with a mix of tunnels and bridges. Its later [2023–24 annual report](https://mrvc.indianrailways.gov.in/uploads/MRVC%20AR%202023-24%20%5BBilingual%5D%281%29.pdf) gives three tunnel lengths totalling 3,164 m. This corroborates the **need to study a mix of structures in complex Indian terrain**. It does *not* validate our candidate path, tube dimensions, construction proportions or cost.

## Remaining engineering work

- Map and screen the whole candidate paths for settlements, rivers/floodplain, protected areas and land, including the unresolved Mumbai crossing.
- Replace single whole-section translations with a continuous **mixed-section profile optimization**. Calculate joins/portals and vertical acceleration at transitions, not only within the smoothed baseline.
- Use finer bare-earth survey/ground data and geotechnical information before claiming cut volumes, pier/foundation designs or tunnel methods.
- Derive cost and embodied-material ranges only after physical quantities and assumptions are defined.

## Sources

- [Copernicus DEM collection](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM).
- [Hardt published tube internal diameter and reference parameters](https://docs.hardt.global/what-is-hyperloop/hyperloop-product-specifications). The 2.0 m *outer envelope radius* used here is our assumption.
- [Delft Hyperloop vertical-alignment comparison](https://www.becking.dev/research/hyperloop-vertical-alignments.pdf) for the framework of comparing surface, pillars and underground options; our envelope experiment is a new implementation, not Delft's case-study result.
