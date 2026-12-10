# Vertical tube-profile sensitivity on exploratory search curves

**Status: DEM-derived sensitivity calculation. No tube profile, tunnel, viaduct or surface section is selected.** Reproduce with `work/screen_vertical_profiles.py`. Full results are in `vertical_profile_screen.json`; sampled ground and tube elevations in `vertical_profile_geometries.json`; figure in `vertical_profile_screen.png`.

## Method

For each BKC-area-to-Yelahanka-area *search spine*, sample the 0.01° (~1 km) Copernicus digital surface model at 1 km chainage. Interpolate only to bridge missing coastal samples for the **mathematical profile calculation**; exclude those samples from clearance summaries. Apply Gaussian smoothing to the ground with assumed length scales `σ = 5, 10, 20, 40, 80 km`. Add an assumed tube-centreline offset of 10 or 25 m, then apply a linear endpoint correction so both area anchors equal sampled ground plus that offset. This is a deliberately simple profile family for sensitivity testing. Neither the smoothing scale nor offset is a published Hyperloop design rule.

Calculate `grade = dz/ds` and approximate vertical curvature `κ = z''/(1+z'²)^(3/2)`. At 700 km/h, calculate geometric vertical acceleration `a = v²κ`. Compare with [Hardt's published reference values](https://docs.hardt.global/what-is-hyperloop/hyperloop-product-specifications): maximum gradient 10%, upward acceleration 0.06g and downward acceleration 0.12g. This is a *screen*, not a complete ride-comfort or transition-curve design; the meaning of the published acceleration definitions needs checking before design claims.

Define `clearance = tube-centreline elevation – sampled DSM elevation`. This is **not** underside clearance, foundation height, cover above a tunnel, or cut depth. For a quick sensitivity signal only, count 1 km samples with centreline >25 m above the DSM and >5 m below it. These thresholds are **study assumptions**, not construction rules. Positive or negative values do not directly decide viaduct or tunnel.

## Representative results: exact-waypoint spines, +10 m offset

| Family | Smoothing σ | Maximum absolute grade | Maximum upward / downward geometric acceleration | Samples >25 m above DSM | Samples >5 m below DSM |
|---|---:|---:|---:|---:|---:|
| Western | 5 km | 4.22% | 0.0164g / 0.0216g | 163 | 185 |
| Western | 20 km | 1.12% | 0.0011g / 0.0014g | 357 | 304 |
| Inland | 5 km | 4.49% | 0.0188g / 0.0246g | 123 | 105 |
| Inland | 20 km | 1.15% | 0.0011g / 0.0014g | 386 | 263 |

All 40 tested profiles (4 search spines × 5 smoothing scales × 2 offsets) pass these *numerical reference screens*. This is unsurprising because long smoothing lengths suppress variation. It is **not** evidence of buildability: the profiles may demand extensive structures, deep cuts, tunnels, property acquisition, or impossible foundations.

For the western exact-waypoint curve at σ=5 km, increasing assumed offset from 10 to 25 m changes >25 m-above-DSM samples from 163 to 436 and >5 m-below-DSM samples from 185 to 91. This demonstrates the sensitivity of apparent structure demand to a single assumed elevation offset. The alternative offsets cannot be ranked without a structural and land model.

## What the results mean

The western curve is shorter but its sampled ground is rougher. At σ=5 km and +10 m, it has more large positive and negative centreline-ground differences than the longer inland curve. At σ=20 km, both routes show many such samples. **The technically important result is the trade-off**: making the tube smoother can reduce geometric acceleration while forcing more separation from the terrain. It is not enough to say a route satisfies a speed or grade limit.

## Limits and next gate

The input is a ~1 km **digital surface model**, not bare earth or a geotechnical survey. It includes possible vegetation/building artifacts. Missing coastal samples are excluded from clearance statistics; the crossing remains unresolved. The 1 km derivative calculation cannot certify short vertical curves, portal transitions, foundations or drainage. There is no land, settlement, protected-area, geology or groundwater check along the spines. The tube is represented by its *centreline* only; external tube diameter and structure section are not included. The Gaussian profile is an explanatory model, not an optimization of construction quantities.

Next, evaluate construction alternatives only on **defined representative sections** where ground and route context can be inspected. Use a common tube profile and explicit section geometry to derive conditional support heights, cut/fill envelopes and tunnel cover; report uncertainties and exclude the Mumbai special crossing until it has its own hydrology/environmental review. Only then consider cost/material/carbon proxies.

## Sources

- [Copernicus DEM collection](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM).
- [Hardt Hyperloop product specifications](https://docs.hardt.global/what-is-hyperloop/hyperloop-product-specifications).
- [Delft Hyperloop, Comparison of Hyperloop Vertical Alignments (2021)](https://www.becking.dev/research/hyperloop-vertical-alignments.pdf).
