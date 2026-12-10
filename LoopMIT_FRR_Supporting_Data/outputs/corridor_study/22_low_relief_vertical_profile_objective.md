# Low-relief tube profile with an explicit near-surface objective

**Status:** reproducible numerical sensitivity, 1 December 2026. The two 30 km windows are exploratory route samples, not selected alignments, earthwork designs, or cost estimates.

## Purpose and formulation

Report 21 established that an all-ordinary profile exists in two lower-relief corridor windows. Its feasibility solver had no preference among many ordinary profiles, so its cut and support outputs were arbitrary. Here a linear program selects a reproducible profile by minimizing the sum of absolute departures from a **near-surface target**: tube centreline z* = sampled ground + 3 m, comprising an assumed 2 m outer tube radius and 1 m underside margin. At each sample, multiply the absolute departure from that target by the sample spacing, then sum across the window. The result has units of metre-kilometres. It is a profile-fit measure, **not an earthwork or monetary objective**.

The same scenario bounds apply: centreline grade at most 10%; sampled vertical acceleration between −0.12 g and +0.06 g at 700 km/h; ordinary-work envelope permitting up to the tested maximum cut and support. All nodes remain ordinary. The program uses native Copernicus GLO-90 surface samples at 100 m spacing, then repeats at 50 m. The finer chainage step resamples the same ~90 m source and is a numerical check, not higher-resolution evidence. Source code and full profiles: `work/optimize_low_relief_profile.py` and `low_relief_near_surface_profiles.json`.

## Results

| Window | Allowances: cut / support | Status at 100 m and 50 m | Mean absolute departure from target at 100 m | Largest target departure at 100 m |
|---|---:|---|---:|---:|
| Western km 515–545 | 10 / 40 m | Feasible at both | 1.15 m | 7.73 m |
| Western km 515–545 | 5 / 20 m | Feasible at both | 1.16 m | 8.59 m |
| Western km 515–545 | 2 / 10 m | Infeasible at both | — | — |
| Inland km 315–345 | 10 / 40 m | Feasible at both | 0.84 m | 7.01 m |
| Inland km 315–345 | 5 / 20 m | Feasible at both | 0.84 m | 7.01 m |
| Inland km 315–345 | 2 / 10 m | Feasible at both | 0.84 m | 7.28 m |

At 50 m sampling the base-case mean departures are 1.19 m west and 0.86 m inland. The tighter western 2 m cut / 10 m support envelope fails at both sampling steps; therefore the ordinary-work conclusion depends on the allowed construction envelope. All successful profiles passed an independent numerical check of ordinary bounds, grade and acceleration. The report figure compares the signed residuals for the two baseline 100 m profiles.

[Report chart of the signed near-surface residuals](../../../LoopMIT_FRR_Overleaf_Expanded/figure_low_relief.pdf).

## What these numbers mean

“Departure” is the vertical distance between the chosen tube centreline and a simple near-surface reference. It does not equal excavation depth or pier height. Even the calculated pointwise cut/support proxies cannot be multiplied by an assumed width to produce credible quantities: excavation geometry, embankments, structural clearances, road and river crossings, flood levels, foundations and right-of-way have not been designed. Because the source is a surface model, vegetation and buildings may affect local values. The linear program checks finite differences at sample nodes; design-level vertical curves, vehicle dynamics and construction methods require separate engineering.

The useful finding is that a stated near-surface objective makes the lower-relief comparison reproducible and reveals where narrower construction allowances invalidate a previously feasible profile. It adds a defensible technical contrast to the high-relief Ghat result without claiming a final Mumbai–Bengaluru route or savings.
