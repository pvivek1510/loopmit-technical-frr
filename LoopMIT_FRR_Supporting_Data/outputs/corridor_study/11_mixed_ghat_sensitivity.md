# How strongly does the Ghat result depend on construction assumptions?

> **Interpret with the native-resolution audit in `14_native_resolution_ghat_audit.md`.** Every row here is based on 1 km averaged terrain samples. The base 200 m-cover solutions fail when tested on finer Copernicus elevation samples; these counts are a coarse-resolution sensitivity experiment, not construction allocations.

**Status:** sensitivity of the conditional geometry in `10_continuous_mixed_ghat.md`. Reproduce with `work/sensitivity_mixed_ghat.py`; exact solver outputs and flagged chainages are in `mixed_ghat_sensitivity.json`.

The 1 km mixed-profile model was rerun for both km 45–75 Ghat sections. Every case keeps the same sampled search spine, 2 m assumed outer tube radius, 700 km/h reference speed, 10% maximum grade, and +0.06/−0.12 g second-difference limits. Only the stated cut, support, and covered-ground limits change. The objective minimizes flagged covered-ground nodes plus two node-equivalents per mode change. All feasible rows terminated optimally and passed an independent numerical constraint check.

| Scenario: maximum cut / support; roof cover range | Western: covered nodes, changes | Inland: covered nodes, changes |
|---|---:|---:|
| Base: 10 / 40 m; 10–200 m | 11, 4 | 13, 4 |
| Tighter ordinary works: 5 / 25 m; 10–200 m | 11, 4 | 14, 6 |
| Wider ordinary works: 20 / 60 m; 10–200 m | 6, 2 | 10, 4 |
| Shallower covered ground: 10 / 40 m; 10–100 m | Infeasible | Infeasible |
| Intermediate depth: 10 / 40 m; 10–150 m | 12, 4 | Infeasible |
| Deeper covered ground: 10 / 40 m; 10–250 m | 7, 4 | 14, 2 |
| Greater minimum cover: 10 / 40 m; 20–200 m | 11, 4 | 13, 4 |

**Interpretation.** Under the tested geometric bounds, both Ghat sections continue to need a mixed profile when ordinary works are restricted to 5–20 m cut and 25–60 m support. However, the specific covered-ground allocation is sensitive. The maximum permitted cover is especially consequential: at 100 m neither sampled path has a feasible solution; the inland path still fails at 150 m. This makes subsurface feasibility and alternative horizontal/vertical routing central to the construction study.

The table does **not** establish an acceptable tunnel depth. A 200 or 250 m cover allowance is a mathematical scenario, not geological or economic approval. The count of flagged 1 km nodes is not tunnel length. Portals, continuous mode transitions, drainage, emergency access, geology, groundwater, ground settlement, land and environmental constraints are not modeled. The next stage should test route alternatives and local ground evidence before selecting any construction method.
