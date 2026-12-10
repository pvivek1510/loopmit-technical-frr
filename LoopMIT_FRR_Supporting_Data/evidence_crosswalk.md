# Evidence and figure crosswalk

All paths in the last column refer to saved outputs under this supporting-data folder unless otherwise stated. The maps and charts used in the FRR are compiled from the companion LaTeX directory. The approved cover is illustrative artwork.

| Figure in the FRR | What the figure shows | Evidence and interpretation |
|---|---|---|
| Local relief | National local relief on the 0.01° grid | Terrain methods and tile manifest in `outputs/india_terrain/`. The bundled map is a rendered result from the national elevation grid. |
| Corridor search curves | City-centre spline geometry | `candidate_curve_geometries.json` and `candidate_curve_screen.json`. These are distinct from the later terminal-area curves. |
| Work envelopes | Admissible centreline offsets from the sampled surface | Derived from the ordinary and covered bounds in the report and the native optimizer. Roof cover is measured to the assumed crown. |
| Relief classes | National local relief grouped into four descriptive bands | `terrain_class.tif` and `terrain_class_summary.csv`. Area shares use latitude weighting. |
| Tunnel-tag scores | Precision and recall by geographic holdout for models excluding way length | `geographic_holdout_metrics.csv`, rows with `terrain_geometry` and `tunnel`. The exact denominators are the holdout supports. |
| Terminal-area curves | BKC and Yelahanka area-anchor search shapes | `terminal_area_curve_geometries.json` and `terminal_area_curve_screen.json`. Minimum radii refer to the sampled spline model. |
| Mumbai land mask | Off-mask samples on original city-centre curves | `candidate_landmask_audit.json`. The BKC-area run has separate lengths and chainages. |
| Preliminary coarse profiles | Early 1 km continuous-profile experiment | `continuous_profile_feasibility.json` and `mixed_ghat_feasibility.json`. The native-resolution audit supersedes the coarse feasibility result. |
| Native-source audit | Assigned-envelope and both-envelope failures | `native_dem_mixed_profile_audit.json`. Denominator is 301 nodes per spine. |
| Shifted inland profile | Native-source surface, tube centreline and covered flags | `ghat_lateral_candidate_300m.json`. The profile model returns 295 nodes across 29.4 km, corresponding to the selected 30 km window on the parent line. |
| Grade and acceleration | First and second differences of the shifted profile | The same saved centreline and 100 m step, with 700 km/h reference speed and 9.81 m/s² standard gravity used in the study. |
| Lateral search | Relief against approximate minimum radius | `ghat_lateral_alternatives.json`. All 34 geometries entered the 200 m trial. Only the 28 radius-screen passes entered the 300 m trial. The unshifted 832.2 m inland reference uses this search's arc-length sampling and differs from the earlier native-tile check's 835.5 m. |
| Transition scenarios | Runs of covered flags under differing penalties and forced-gap conditions | `ghat_mode_transition_sensitivity.json`. The 340 m case uses an explicit forced-covered constraint in addition to the higher ceiling. |
| Controlled transition sensitivity | Matched cover, penalty and gap settings on the shifted line | `ghat_transition_controlled_sensitivity.json` contains all 16 solves. The source is the saved 295-node shifted profile. |
| Low-relief residuals | Signed departure from sampled ground plus 3 m | `low_relief_near_surface_profiles.json`. The displayed rows use 100 m spacing and the 10 m cut and 40 m support allowances. |

The older study notes retain intermediate tests. The baseline classification rules, whole-section translations and 1 km examples document the study's development. Use the native-source audit and later scenario files for the reported feasibility conclusions. Several historical plots and original source datasets are outside this compact archive.
