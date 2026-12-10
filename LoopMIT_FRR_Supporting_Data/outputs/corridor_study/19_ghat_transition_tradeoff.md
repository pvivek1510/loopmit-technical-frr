# Ghat construction transition tradeoff

**Status:** numerical sensitivity for the shifted inland Ghat test, 1 December 2026. This does not select a route, tunnel, portal, or construction method.

## Question and method

The 300 m roof-cover case in report 15 has three separated groups of covered-ground flags. Three intervening ordinary-mode samples between the last two groups may be awkward for access, portal placement, earthworks, or environmental approval. We therefore tested whether the continuous tube profile can use fewer mode changes under the *same* grade, vertical acceleration, ordinary-work envelopes, 100 m native GLO-90 sampling, ordinary endpoints and nonnegative centreline. The mixed-integer model minimizes covered-node spacing sum plus a penalty for each ordinary/covered mode change. The penalty is a **study preference in km-equivalent units**, not money or a measured construction impact. All successful solutions passed the independent numerical checks in `work/native_resolution_ghat_optimization.py`.

At a 300 m maximum roof-cover ceiling, penalties from 2 through 20 km-equivalent give the same six changes and three covered groups: approximately km 4.2–13.4, 18.2–19.4 and 19.8–24.4 of the 29.4 km test. There are 153 flagged nodes out of 295. The middle and last groups are separated by only three ordinary nodes (0.3 km by node spacing). Lower penalties reduce covered flags to 89–94 but increase mode changes to 10–12 and produce more short groups. These are **sample flags**, not designed tunnel lengths.

Forcing the short gap to covered makes the model infeasible at maximum-cover ceilings of 300, 320 and 330 m. At 340 m, a solution exists with one covered group from approximately km 4.2–24.8, 207 of 295 nodes flagged, and two mode changes. Its maximum actual modeled roof cover reaches 340 m. A 350 m ceiling also solves the model. Thus a simpler mode sequence requires both a deeper assumed cover allowance and much more covered exposure in this limited test.

[Report chart of the transition sensitivity](../../../LoopMIT_FRR_Overleaf_Expanded/figure_transitions.pdf).

## Interpretation and limits

The 0.3 km gap cannot be called a viable open-air section without checking portal geometry, approaches, slope stability, surface access, water, land and environmental constraints. Conversely, a continuous 20.6 km group of *flags* cannot be called a tunnel: no excavation method, geology, lining, ventilation, emergency access, portals or cost has been designed. The optimizer treats mode changes as a count and does not model minimum portal spacing or minimum structural segment lengths. The 340 m case is a **stress scenario**, not a preferred solution or recommended cover depth. The limited 34-route search in report 15 does not establish a globally optimal horizontal alignment.

The defensible construction conclusion is that **route, vertical profile and construction transitions are coupled**. The project should present the 300 m and 340 m cases side by side, label both conditional, and identify the ground and environmental evidence needed before selecting either.

## Reproduction

- Script: `work/screen_ghat_mode_transitions.py`
- Raw results: `ghat_mode_transition_sensitivity.json`
- Figure script: `work/plot_ghat_transition_tradeoff.py`
- Input route and source terrain: report 15 and its accompanying JSON; source DEM and reference-limit attribution: reports 14–16.
