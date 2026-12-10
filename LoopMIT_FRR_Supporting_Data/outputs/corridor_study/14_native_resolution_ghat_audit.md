# Native-elevation audit: the 1 km Ghat result does not survive

**Status:** decisive correction to the preliminary 1 km analysis in `10_continuous_mixed_ghat.md` and `11_mixed_ghat_sensitivity.md`. Reproduce with `work/audit_native_dem_mixed_profile.py`, `work/native_resolution_ghat_optimization.py`, and `work/plot_native_ghat_audit.py`. Raw results are in `native_dem_mixed_profile_audit.json` and `native_resolution_ghat_optimization.json`.

## Test

The earlier mixed-profile optimization used a 0.01° India terrain grid, about 1 km in this region, made from Copernicus GLO-90 digital surface model data. We sampled the original GLO-90 tile `N18_00_E073_00.tif` along both km 45–75 Ghat search spines at 100 m intervals. First we interpolated the saved 1 km tube profile to those points and checked the assumed ordinary-work or covered-ground elevation envelope. Then we solved the mixed-profile problem anew at 500, 250 and 100 m spacing.

The same preliminary reference constraints remain: 700 km/h, ≤10% grade, vertical second-difference limits equivalent to +0.06/−0.12 g, 2 m tube outer-envelope radius, ≤10 m cut, ≤40 m support, and 10 m minimum roof cover in covered-ground mode. The maximum roof cover was varied from 200 to 500 m as a **mathematical stress test**. The 100 m rows also tested ordinary-work endpoints and a non-negative centreline elevation.

## Findings

| Check | Western Ghat | Inland Ghat |
|---|---:|---:|
| Native 100 m points outside their *assigned* 1 km mode envelope | 114 / 301 | 130 / 301 |
| Native points outside **both** allowed mode envelopes | 55 / 301 | 74 / 301 |
| Reoptimized with max 200 m roof cover, at 500, 250 and 100 m point spacing | Infeasible at all three | Infeasible at all three |
| Reoptimized at 100 m with max 300 m cover | Infeasible | Infeasible |
| First feasible tested 100 m maximum-cover scenario | 400 m | 500 m |

At the first feasible tested deep-cover scenarios, ordinary-work endpoints and non-negative centreline levels can be imposed. The west still flags **195 of 301** 100 m nodes as covered ground with a 400 m maximum-cover allowance; the inland line flags **204 of 301** with a 500 m allowance. These are *node counts*, not tunnel lengths. Their cover limits are reached by the mathematical solutions and are **not** endorsed design depths. The model also omits portal transitions, geology, groundwater, land, habitat, construction staging and capital cost.

[Report chart of the two sets of envelope violations](../../../LoopMIT_FRR_Overleaf_Expanded/figure_native_audit.pdf).

## What changes in the study

The 1 km model's 11 and 13 covered-node solutions must be withdrawn as evidence of feasible construction. Averaging erased ridges and valleys that determine whether a continuous tube can stay within the assumed work envelopes. The correct conclusion for the **two original search spines** is: under the stated 200 m maximum-cover scenario, no continuous profile satisfies the tested geometry when checked against finer GLO-90 samples. This does not prove Hyperloop cannot cross the region; it proves the current lines and envelopes are inadequate for that claim.

The 100 m sampling is close to the DEM's native scale but still uses a **digital surface model**, which can include canopy and structures, and a single path through each pixel. The 100 m difference approximation is a screening calculation, not a verified vertical-curve design. Fine terrain, bare-earth survey and geotechnical work remain necessary for any construction recommendation. The high sampled relief and resolution failure make route choice a first-order technical variable.

## Sources

- [Copernicus DEM GLO-90 description](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) identifies this product as a digital surface model; the local tile is listed in the project terrain manifest.
- [Hardt preliminary product specifications](https://docs.hardt.global/what-is-hyperloop/hyperloop-product-specifications) provide the reference operating envelope, not a certified design standard.
