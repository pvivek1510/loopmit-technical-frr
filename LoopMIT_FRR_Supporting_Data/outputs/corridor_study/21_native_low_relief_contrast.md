# Native-resolution low-relief construction contrast

**Status:** conditional tube-profile screening on two exploratory Mumbai–Bengaluru corridor windows, 1 December 2026. These are not surveyed alignments or selected structure types.

## Why this check matters

The first Ghat analysis was reversed when the 1 km overview was checked against native Copernicus GLO-90 samples. To test whether the construction method only produces failures, we applied the same profile constraints to two 30 km sections previously identified as lower-relief: western exploratory spine km 515–545 and inland exploratory spine km 315–345. The windows are chosen for methodological contrast, not as optimized or environmentally cleared route segments.

## Data and method

The western section uses source tile `N15_00_E075_00`; the inland section crosses `N17_00_E075_00` and `N18_00_E075_00`. The downloaded source rasters are native GLO-90 digital surface models, sampled at 100 m and again at 50 m chainage spacing. The 50 m check oversamples the ~90 m raster; it does not add independent terrain detail. Tube geometry uses the same reference 700 km/h, 10% grade and +0.06/−0.12 g vertical-acceleration screen as the Ghat analysis. Ordinary-work bounds are a study assumption: up to 10 m cut and up to 40 m support, with a 2 m outer envelope radius. Endpoints are ordinary and tube centreline elevation is nonnegative. We explicitly force *all* nodes to ordinary mode; thus no tunnel/covered-ground node is needed for a geometrically feasible profile under this scenario. Source and result code: `work/screen_low_relief_native.py` and `low_relief_native_feasibility.json`.

| Exploratory window | Native sampled ground relief at 100 m | Ordinary-only profile, 100 m | Ordinary-only profile, 50 m |
|---|---:|---|---|
| Western km 515–545 | 39.17 m | Feasible | Feasible |
| Inland km 315–345 | 44.59 m | Feasible | Feasible |

Every successful profile passed the solver's independent checks of node envelopes, sampled grade and finite-difference acceleration. Feasibility does **not** establish whether an at-grade, cut, embankment, or supported structure is preferable at individual locations. The solver's current objective minimizes covered flags and switches; with all flags ordinary, many different vertical profiles have the same objective. Its incidental cut/support values should not be used as quantities or costs. Flood levels, watercourses, roads, land, foundation conditions and local environmental constraints are not modeled.

## Boundary error found and corrected

An initial inland run returned approximately 498 m of relief and infeasibility because one sample at km 318.8 had a zero raster value. Its coordinates were about 75.58666°E, 18.00002°N. Selecting a source tile by the integer latitude placed that point in the northern tile even though the actual raster boundary at this longitude is 18.0004167°N. The sample was outside that tile's bounds; `rasterio.sample` returned zero, not a measured valley. Selecting tiles by each raster's true bounds removed the false cliff. The corrected inland relief is 44.59 m and both spacing checks solve. The final script selects by raster bounds and asserts exactly one matching tile per point.

## Construction-study implication

The same constraints reject the original high-relief Ghat spines under a 200 m cover ceiling but admit all-ordinary profiles in these two lower-relief windows. This supports **selective structure analysis** rather than assigning one construction type to the whole Mumbai–Bengaluru line. It does not prove that the chosen ordinary work is cheap, environmentally acceptable, or buildable. Terrain resolution and tile-boundary validation are both necessary before interpreting a model result.
