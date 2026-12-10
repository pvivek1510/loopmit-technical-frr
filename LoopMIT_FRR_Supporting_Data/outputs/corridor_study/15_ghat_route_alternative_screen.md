# Nearby Ghat route alternatives: a construction-geometry screen

**Status:** exploratory route sensitivity, not alignment selection. Reproduce the scan of 34 geometries, including two zero-offset baselines with `work/screen_ghat_lateral_alternatives.py`. Results are in `ghat_lateral_alternatives.json`; the promising conditional variant has its own full-precision `ghat_lateral_candidate_300m.json`, 50 m check and figure.

## Question and construction method

The finer elevation audit shows that the two original Ghat search spines fail the assumed 200 m maximum-cover envelope. We tested whether a nearby horizontal move could improve the vertical works. Each variant applies a smooth lateral offset to an original spine over either km 20–100 or km 0–120, returning to the parent line with zero offset and slope at the window ends. The maximum offset amplitudes range up to 25 km. These are systematic sensitivity cases, **not designed routes**.

For each variant we sampled the native Copernicus GLO-90 surface at 100 m steps over the modified section corresponding to parent km 45–75. We checked an approximate smoothed horizontal curvature radius against a 25.69 km reference radius (700 km/h and 0.15 g lateral acceleration). Variants passing that *preliminary* radius screen were reoptimized for continuous tube elevation, ordinary/covered-ground modes, 10 m cut, 40 m support, 10% grade and +0.06/−0.12 g second-difference limits. End nodes were forced into ordinary-work mode and the tube centreline was kept at or above 0 m elevation. All 34 cases were tested at a maximum permitted roof cover of 200 m. The 300 m test was run for the 28 radius-screen passes. Environmental, land and subsurface constraints were **not** part of this route search.

## Result

All **34** geometries fail the 200 m maximum-cover geometry scenario. Of the **28** variants passing the approximate radius screen, **one** becomes mathematically feasible under a 300 m maximum-cover scenario: the inland spine moved up to 6 km laterally over parent km 20–100. Its sampled Ghat relief falls from about **832 m** on the unshifted inland comparison to **605 m** on the shifted path. Its approximate minimum smoothed radius in the offset window is **33.45 km**, above the 25.69 km screen.

At 100 m steps the shifted 29.4 km sample window flags **153 of 295** points as covered ground, in three groups, with six mode changes. The model's maximum actual roof cover is about **291 m**, while the imposed ceiling is 300 m. A separate 50 m resampling remains conditionally feasible and flags **311 of 589** points; this is a resolution check, **not 15.55 km of designed tunnel**. The covers and mode groups still need ground, portals, access, water, and cost assessment. The 300 m ceiling is a scenario chosen for sensitivity, not a recommended or verified tunnel depth. Report 19 examines the mode transitions: the last two covered groups are separated by only 0.3 km of ordinary-mode nodes. Forcing this gap closed is infeasible through a 330 m cover ceiling; a 340 m stress scenario gives one longer covered group and 207 flagged nodes. Neither case is construction-ready.

[Shifted profile chart](../../../LoopMIT_FRR_Overleaf_Expanded/figure_shifted.pdf) and [lateral-search comparison](../../../LoopMIT_FRR_Overleaf_Expanded/figure_route_search.pdf).

## Environmental and decision gate

In the tested km 45–75 part, the shifted path has no sampled points inside the *approximate geographic rectangle* for the Matheran Eco-Sensitive Zone stated in the MoEF tourism master plan. However, its earlier approach around parent km **32–44** still falls within that rectangle. This is **not a legal zone intersection**; the sanctioned irregular boundary and other forest/protected-area constraints have not been checked. Moving the line south can introduce new constraints, and the modified path must be evaluated from the Mumbai terminal onward.

The useful technical finding is **route and construction must be solved together**. A lateral change reduces sampled terrain relief and changes the depth requirement, but even the best case in this small, constrained search needs extensive covered ground under an unverified 300 m depth allowance. Do not use this variant as the proposed Mumbai–Bengaluru alignment or animate it as a final design. For the FRR, show it as a documented alternative demonstrating the tradeoff and the remaining evidence gates.

## Verification and limits

The 100 m feasible profile passed an independent check of every node envelope, grade and approximate vertical-acceleration constraint. The 50 m test passed the same checks. The curvature radius comes from differentiated, smoothed map coordinates and must be redesigned with surveyed horizontal geometry before use. The DEM is a digital surface model. No site-specific boreholes, groundwater profile, official environmental polygon intersection, land acquisition plan, portal placement, or cost estimate has been established.

## Sources

- [Copernicus DEM GLO-90](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM)
- [Hardt preliminary product specifications](https://docs.hardt.global/what-is-hyperloop/hyperloop-product-specifications)
- [MoEF tourism master plan for Matheran ESZ](https://moef.gov.in/uploads/2021/08/22.-Tourism-Master-Plan-Report-for-Matheran-ESZ-1.pdf)
