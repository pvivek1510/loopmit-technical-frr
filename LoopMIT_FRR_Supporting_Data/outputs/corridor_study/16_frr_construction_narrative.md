# FRR construction core: current evidence and wording

**Status:** source-backed draft of the construction finding, dated 1 December 2026. This is a working section, not the complete FRR. Use the numerical files and source links in reports 14 and 15 when preparing the final document.

## Research question

How does the choice of horizontal route change the mix of surface, supported and covered-ground Hyperloop construction needed to cross Indian terrain, once tube grade, vertical acceleration and clearance envelopes are enforced? The national terrain atlas supplies the broad context; the Mumbai–Bengaluru corridor is the worked case. Indian railway labels and the ML pilot are a separate test of whether historical infrastructure patterns add useful screening information. They do not assign a Hyperloop construction type.

## Construction method

For a candidate horizontal line, sample the Copernicus elevation surface along distance `s`. Let `z_g(s)` be sampled surface elevation and `z_t(s)` the tube centreline. Use a 2 m assumed outer-envelope radius. Under a study scenario allowing at most 10 m cut and 40 m support, the ordinary-work centreline must satisfy `z_g - 8 ≤ z_t ≤ z_g + 42`. Under a covered-ground scenario with at least 10 m roof cover and a tested maximum `D`, it must satisfy `z_g - (D + 2) ≤ z_t ≤ z_g - 12`. Enforce `|Δz_t|/Δs ≤ 0.10`. Approximate vertical acceleration at reference speed `v` with `a_v/g ≈ (v²/g) Δ²z_t/(Δs)²` and screen against +0.06 and −0.12 g. A binary variable selects a mode at each sample; a switch variable counts mode changes. The solver minimizes sampled covered-ground exposure plus an explicit switch penalty. This is **geometric screening**, not cost minimization or a detailed structure design.

The 10% grade, acceleration and 700 km/h speed are published preliminary product reference values from Hardt. The tube radius, cut/support allowances, cover limits and objective weights are **our assumptions**, varied in sensitivity tests. The terrain is a digital surface model. Horizontal radius is also screened at 700 km/h and 0.15 g lateral acceleration, but the current radius calculations use smoothed map coordinates and need design-level verification.

## Finding that should lead the presentation

The India-wide map identifies the Western Ghats as a high-relief region. On the two first exploratory Mumbai-approach Ghat spines, a 1 km averaged terrain model falsely suggested that short covered-ground groups would yield a continuous tube profile. At native GLO-90 sampling, 114/301 western and 130/301 inland points violated their assigned mode envelopes. Reoptimizing both lines at 500, 250 and 100 m point spacing gave **no solution under the same 200 m maximum-cover assumption**. The coarse conclusion is withdrawn. This is a concrete demonstration that **terrain resolution can reverse a construction decision**.

We evaluated 34 geometries, comprising 32 lateral offsets and two unshifted baselines. All failed the 200 m maximum-cover scenario. Of the 28 eligible for the 300 m test after the preliminary horizontal-radius screen, one gave a conditional solution with a 300 m cover allowance: a 6 km lateral shift of the inland line reduced sampled Ghat relief from about 832 m to about 605 m. At 100 m spacing, 153 of 295 nodes were flagged covered ground; the result survived a 50 m resampling. The maximum actual modeled roof cover was about 291 m. A transition test found three covered groups with six mode changes, including a 0.3 km exposed gap. Closing that gap was infeasible through a 330 m cover ceiling. A 340 m stress scenario produced one continuous covered group but raised flagged nodes to 207 of 295. These numbers show a **route–construction-transition tradeoff**, not a recommended tunnel depth or selected line.

## What the result means for construction

The original straight regional spines place the tube against ridges and valleys that the 1 km map hides. A horizontal move changes which terrain the tube must cross; this can lower the depth needed for a continuous profile while changing length, curvature, land and environmental exposure. A credible construction study therefore chooses horizontal line and vertical tube profile together, and checks them at a resolution suited to the physical decision. Simple terrain classes or an ML label cannot make the final construction choice.

The shifted inland test still has extensive covered-ground flags and unresolved mode transitions. The short 0.3 km ordinary-mode gap has not been checked for feasible portals or access; the single long covered group in the 340 m case has not been checked for excavation or emergency systems. There is no borehole, groundwater, flood/settlement, foundation, land, verified environmental-boundary, construction-method or reliable cost assessment. Its earlier approach still touches the broad published Matheran geographic rectangle. It should be shown as an **alternative requiring investigation**. A final capital-cost or sustainability comparison would be misleading until the structural lengths and methods are grounded; the FRR can state the cost and material quantities that would be needed and, if sourced, show bounded scenario estimates clearly separated from measured results.

## Figure and animation rules

1. Show the national relief map as measured terrain context, with its 0.01° resolution stated.
2. Show the original Ghat terrain at native sampling, overlay the failed 1 km profile, and mark envelope violations. This is the central technical result.
3. Show the limited lateral search and the shifted inland 300 m and 340 m cover stress cases side by side, with their conditional status in the frame itself.
4. Keep covered flags visually distinct from an excavated tunnel. Do not render portals, tunnel lining or piers as if they were designed quantities.
5. Mark the Matheran approach and Mumbai crossing as review gates. Do not show a green or approved full Mumbai–Bengaluru construction line.

## Jury questions this evidence can answer

**Why not classify terrain and assign a structure?** The same 1 km terrain classes masked native ridges and valleys; the mixed-profile result changed from feasible to infeasible under identical construction bounds. Construction must be tested against a continuous tube profile and route geometry.

**What does the ML model add?** It can learn patterns in audited historical Indian rail infrastructure labels, if held-out validation is strong. It is a prioritization clue. The construction solver, fine terrain and site evidence determine the engineering conclusion.

**Is the shifted line feasible to build?** Only a conditional numerical tube profile exists under assumed 300 m maximum roof cover. Geology, environment, land, access and cost have not been verified.

**Why discuss a failed original route?** It demonstrates a reproducible failure mode of coarse planning and shows how the method rejects an attractive but unsupported construction allocation.

## References and reproducibility

- [Copernicus DEM GLO-90](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM)
- [Hardt preliminary product specifications](https://docs.hardt.global/what-is-hyperloop/hyperloop-product-specifications)
- [Delft Hyperloop vertical alignment comparison](https://www.becking.dev/research/hyperloop-vertical-alignments.pdf)
- [MRVC Panvel–Karjat executive summary](https://mrvc.indianrailways.gov.in/uploads/1_%20MRVC-PK-Ex%20Sum-261017MG%28JP%29%20-%20Modified.pdf)
- [MoEF Matheran tourism master plan](https://moef.gov.in/uploads/2021/08/22.-Tourism-Master-Plan-Report-for-Matheran-ESZ-1.pdf)
- Reports `14_native_resolution_ghat_audit.md`, `15_ghat_route_alternative_screen.md`, and `19_ghat_transition_tradeoff.md` plus their JSON files provide the calculations and limits.
