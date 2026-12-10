# Mixed-section screening: what the current profile can and cannot assign

**Status:** assumption-sensitive *work-envelope flags* along two exploratory BKC-area–Yelahanka-area search spines. These are **not selected construction types or construction lengths**. Reproducible script: `work/screen_mixed_sections.py`. Raw counts and ≥5 km runs: `mixed_section_screen.json`. Summary figure: `mixed_section_screen.png`.

## Transparent rule set

Use the σ=5 km, +10 m illustrative centreline from the vertical-profile study and assume a 2 m external tube-envelope radius. At each 1 km chainage sample compare its underside/roof with the 0.01° Copernicus digital surface model. The **base** screen marks:

- `surface/cut proxy` if underside is from 5 m below to less than 5 m above mapped ground;
- `elevated proxy` if underside is 5–40 m above mapped ground;
- `covered-ground proxy` if roof is at least 10 m below mapped ground;
- `redesign/review` if none of those envelopes fits;
- `unresolved` for missing ground or km 5–20 near the Mumbai special crossing.

These 5, 40 and 10 m boundaries are **study assumptions**. A `covered-ground` flag is not a tunnel recommendation: rock, groundwater, portals, ventilation and emergency access are unknown. An `elevated` flag is not a viaduct design: span, foundations, land and flood clearance are unknown. `Surface/cut` can mean earthworks or low support. None of the rules checks a continuous structure transition.

We repeat the screen under a **conservative** case (3 m maximum shallow cut, 25 m maximum elevated support, 20 m minimum roof cover) and a **permissive** case (10 m, 60 m, 5 m). This tests whether conclusions survive arbitrary threshold changes; it is not a cost optimisation.

## Base results: 1 km samples, not structure kilometres

| Search spine | Surface/cut proxy | Elevated proxy | Covered-ground proxy | Redesign/review | Mumbai/missing unresolved |
|---|---:|---:|---:|---:|---:|
| Western, 887 km | 165 | 467 | 133 | 107 | 16 |
| Inland, 1,022 km | 186 | 658 | 67 | 95 | 16 |

The inland spine has more elevated-envelope samples partly because it is **135 km longer**. These counts should not be compared as material or cost quantities; many support heights are small and the true work type can differ. The western Ghat approach carries substantial covered-ground and redesign flags; the section-level envelope experiment in `08_representative_construction_envelopes.md` shows why a uniform structure is unreasonable there.

## Robustness and transition problem

- Western `redesign/review` rises from **8** samples in the permissive scenario to **286** in the conservative scenario; inland rises from **10** to **208**. The physical choices are therefore **highly assumption-sensitive**.
- Only **586 western** and **798 inland** samples keep the *same positive proxy class* across all three scenarios. This is proxy-rule stability, not construction feasibility.
- The base screen fragments into **292 runs** on the western spine and **261 runs** inland. Runs shorter than 5 km cover **411** and **379** samples respectively. Building a different structural system every few kilometres would need portals, approaches, joints, access, and transition design not represented here. **The raw map must not be turned into a final route allocation.**

The main output is a **priority map for redesign and site investigation**, not a percentage of viaduct or tunnel. In particular, the broad Ghat approach (about km 30–120) needs alternative horizontal/vertical profiles, while the Mumbai crossing is a separate environmental/hydrology gate. The low-relief sections are better candidates for surface/low-support design in principle, but ownership, drainage and crossings remain untested.

## Next engineering step

Construct a *continuous* mixed-section design for a limited, high-value Ghat section rather than allocating the entire route from 1 km labels. That design should choose a horizontal/vertical path and explicit segment transitions jointly, then compare cut/fill, support-height and tunnel-cover quantities under several construction assumptions. Retain `unresolved` where land or geology determines the answer. This narrower, auditable case can anchor the FRR's technical construction result.

## Sources and limits

- [Copernicus DEM GLO-90](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) is a surface model at ~90 m native resolution, averaged into our 0.01° overview; it cannot identify bare earth or rock.
- [Hardt's product specifications](https://docs.hardt.global/what-is-hyperloop/hyperloop-product-specifications) supply a reference tube and operational scenario; the 2 m envelope radius and thresholds above are our assumptions.
- [Delft Hyperloop's vertical-alignment guide](https://www.becking.dev/research/hyperloop-vertical-alignments.pdf) motivates comparison of surface, pillars and underground options, while making location-specific data central. This screening rule set is ours, not Delft's formula.
