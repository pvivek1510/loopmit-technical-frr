# Continuous mixed-section test for the Ghat approach

> **Superseded as a feasibility result by the finer elevation test in `14_native_resolution_ghat_audit.md`.** This page is retained to show the 1 km method and why resolution validation is essential. The 11/13 flagged-node solutions must not be presented as feasible construction profiles.

**Status:** conditional geometric screening on two exploratory search spines. It is not a construction alignment, tunnel design, or length estimate. Reproduce with `work/test_continuous_profile_feasibility.py` and `work/test_mixed_ghat_feasibility.py`; numerical results are in the matching JSON files.

## Question and method

Can a continuous tube profile cross the sampled km 45–75 Ghat section while respecting a reference grade and vertical-acceleration envelope and keeping ordinary above-ground works within assumed cut/support limits?

At 1 km nodes, let `g_i` be the sampled Copernicus digital surface elevation and `y_i` the tube centreline elevation. The assumed tube outer envelope radius is 2 m. An ordinary-work node must have `g_i − 8 ≤ y_i ≤ g_i + 42`, equivalent to no more than 10 m cut or 40 m support under this simplified definition. A covered-ground node must have `g_i − 202 ≤ y_i ≤ g_i − 12`, giving 10–200 m roof cover. Consecutive nodes are limited to 10% grade. Second differences approximate a vertical-acceleration limit at 700 km/h of +0.06 g and −0.12 g. These operating values come from Hardt's preliminary product specifications; the construction limits are study assumptions.

The first linear program allows ordinary works at every node and minimizes the uniform extra envelope needed for feasibility. The second mixed-integer program allows covered-ground nodes and minimizes their count plus two node-equivalents per change of mode. Its objective represents a compact *geometric* arrangement. It does not contain capital cost, carbon, geology, portal design, or land constraints.

## Results

| Sampled section | Ordinary-work-only profile | Mixed geometric profile | Covered-ground flagged nodes | Mode changes |
|---|---|---|---:|---:|
| Western Ghat, km 45–75 | Infeasible under assumed cut/support envelope; 70.62 m uniform relaxation required | Feasible under conditional bounds | 11, in two groups | 4 |
| Inland Ghat, km 45–75 | Infeasible under assumed cut/support envelope; 82.22 m uniform relaxation required | Feasible under conditional bounds | 13, in two groups | 4 |

The 70.62 m and 82.22 m values are mathematical relaxations of the assumed envelope, **not suggested extra cut or support heights**. Freeing local endpoint elevations did not remove the ordinary-work infeasibility. The mixed solution has western flagged nodes around km 57–61 and 64–69, and inland flagged nodes around km 55–60 and 62–68. These are **1 km sampling flags**, not measured tunnel lengths or proposed portal positions.

An independent numerical check of the saved full-precision profiles found every node inside its selected elevation envelope, maximum grades of 10.00% western and 9.98% inland, and second-difference accelerations within the stated ± limits to numerical tolerance. Several values sit exactly on a limit; there is no design margin. The solver reported optimal termination for both mixed cases under its stated objective and 2% gap setting.

[Preliminary profile illustration as reproduced in the report](../../../LoopMIT_FRR_Overleaf_Expanded/continuous_profile_feasibility.jpg).

## Engineering interpretation

The Ghat terrain makes an all-ordinary-work vertical profile impossible under this particular envelope and horizontal spine. Permitting covered-ground sections restores a mathematical solution, so mixed construction is worth investigating. The result does **not** demonstrate that these sites can be tunneled. At 1 km resolution a binary mode can switch between adjacent nodes without checking portal geometry or a continuous structural transition.

Before an FRR construction recommendation, the project needs a refined horizontal alignment, bare-earth and geotechnical evidence, hydrology, protected-area and land screening, and portal/viaduct transition design. Cut, support, cover, and maximum depth must be tested for sensitivity. The Mumbai crossing remains a separate unresolved gate. The 0.01° surface model is suitable for regional screening, not detailed civil quantities.

## Sources

- [Copernicus DEM GLO-90](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM): source elevation surface, coarsened for this study.
- [Hardt preliminary product specifications](https://docs.hardt.global/what-is-hyperloop/hyperloop-product-specifications): reference speed, grade, and vertical-acceleration values.
- [Delft Hyperloop vertical-alignment comparison](https://www.becking.dev/research/hyperloop-vertical-alignments.pdf): motivation for comparing above-ground and underground construction options; the optimization and envelope assumptions here are our own.
