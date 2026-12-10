# Engineering method — working version 1

**Status: screening method, 30 November 2026.** This document separates published references, calculations, and assumptions. The existing animated path is rejected as a 700 km/h reference-speed alignment by the radius audit (`route_geometry_audit.json`).

## Research question

For candidate Mumbai–Bengaluru Hyperloop corridors, how do terrain and geometry change the feasible tube profile and the need for at-grade works, elevated supports, and tunnels? The outcome is a *screening-level construction comparison*, not a construction-ready route.

## Unit of comparison

Use common candidate station-area envelopes, generate multiple horizontal alignments, and compare on a common station-to-station basis. Split each candidate into short cells for geometric calculations and longer contiguous sections for construction reporting. Do not use airport aerodrome reference points as station sites; they were temporary map anchors.

## Geometry before structure selection

1. **Horizontal radius:** for each fitted arc, `R >= v²/a_lat`. Published Hardt reference speed is 700 km/h. We use 0.15 g as a *conservative unbanked passenger lateral acceleration scenario*, giving `R >= 25.69 km` at 700 km/h. Hardt also discusses 0.5 g total corner acceleration with banking; a banked design needs a separate angle/comfort derivation. Delft's case study uses 0.5 g for its own radius examples. Neither paper makes the present A* path feasible.
2. **Vertical grade:** `grade = Δz/Δs`; compare the designed tube centerline, not raw DEM slope, with the published Hardt 10% maximum reference. Check vertical curve length and acceleration separately; a low sampled grade is not enough.
3. **Speed envelope:** at every curve, `v_curve <= sqrt(a_lat R)`. Combine this with any vertical, acceleration/braking and reference-speed limits. Integrate `dt = ds/v(s)` only after a continuous acceleration-feasible speed profile exists.
4. **Clearance:** model a tube elevation profile against measured ground. Positive surface clearance permits at-grade/low-support or elevated concepts; negative clearance may imply cut or tunnel. Actual tunnel classification needs cover, geology, groundwater and constructability, not DEM intersection alone.

## Construction alternatives

For every section, compare the same horizontal and operating scenario across plausible vertical options:

- **Surface/earthworks:** grade, cut/fill volumes, drainage, continuous right of way, crossings, settlement and flood exposure.
- **Elevated/viaduct:** support height distribution, span and foundation assumptions, crossings, expansion/joints, inspection and access. DEM-derived support height is a proxy, not a structural design.
- **Tunnel:** length, minimum cover, portals, ventilation/emergency access, spoil and subsurface uncertainties. A DEM cannot establish rock class, groundwater or tunnel method.

Use physical exclusion gates before comparing quantities. Only after geometry and site constraints are screened should a simple weighted or Pareto comparison use proxy cost, embodied material/carbon, and disruption. Keep uncertain quantities as ranges; do not transfer Delft's Dutch unit costs to India.

## Data and provenance

- **Measured source:** Copernicus GLO-90 digital surface model; national 0.01° (~1 km) analysis grid already created. Suitable for broad mapping and corridor search, not final profiles. Ground survey and finer terrain data are required for section design.
- **Published reference:** Hardt product specifications, including 700 km/h and 10% gradient. These describe a proposed system, not an Indian code or universally adopted standard.
- **Research method:** Delft Hyperloop (2021) compares surface, pillars and underground options using a cost-benefit framework. Its case study explicitly notes incomplete detailed design data and location-dependent quantities.
- **Indian rail ML:** OSM rail bridge/tunnel tags are imperfect proxy labels; the existing western pilot does not warrant infrastructure-type predictions across India. Continue only if a national label audit and geographical holdout support a narrower, defensible target. ML cannot decide the Hyperloop construction type.

## First audit result

The existing 848.6 km animation path has 602 samples. At 700 km/h and 0.15 g unbanked, 21 of 600 interior points have sampled local radius below 25.69 km; minimum is 3.36 km. The path fails the reference-speed radius screen. Its displayed 2.15% profile grade is from a smoothed illustrative tube elevation and does not rescue the alignment. **Do not use its structure sequence or line as a final route result.**

## Next analysis gates

1. Source and justify Mumbai and Bengaluru station-area envelopes; compare at least two corridor families.
2. Generate candidate horizontal alignments with minimum-radius treatment and map all unresolved exclusions.
3. Fit continuous vertical profiles with clearance and vertical-curve checks.
4. Derive surface/elevated/tunnel candidate quantities by section; perform scenario/sensitivity comparison.
5. Write FRR results and only then replace the animation path and construction scenes.

## Sources

- Hardt, [Hyperloop Product Specifications](https://docs.hardt.global/what-is-hyperloop/hyperloop-product-specifications).
- Delft Hyperloop, [Comparison of Hyperloop Vertical Alignments](https://www.becking.dev/research/hyperloop-vertical-alignments.pdf), 2021, especially §17.1 for radius and corridor iteration, and §17.2 onward for alignment options.
- [Copernicus DEM](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM).
