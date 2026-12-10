# Terrain and Geospatial Analysis for Hyperloop Tube Construction in India

Research companion to LoopMIT's Global Hyperloop Competition 3.0 Technical Final Research Report. **Pasupuleti Vivek and Devansh Kohli**, Manipal Institute of Technology, Manipal.

This study uses an India-wide terrain atlas and a Mumbai–Bengaluru case study to ask how surface resolution and route placement affect tube-profile screening. The finer terrain audit found **114 western and 130 inland envelope violations** out of 301 points on each original Ghat spine. Neither original line solved under a 200 m maximum roof-cover ceiling. A shifted inland alternative gave a conditional solution at 300 m. These are geometric screening results for selected windows. Station sites, crossings, land and environmental approvals, geology, and civil design require separate investigation.

![Two sets of envelope failures at the finer terrain spacing, for western and inland Ghat profiles](docs/native-audit.png)

## Controlled Ghat transition sensitivity

The 16 matched cases cross four roof-cover ceilings (300, 320, 330 and 340 m), two switch penalties (2 and 10 km-equivalent), and two settings for the three gap nodes. All cases use the same 295 archived terrain samples at 100 m spacing. At the baseline penalty with the gap unconstrained, raising the ceiling from 300 to 340 m reduced switches from six to two and raised the covered count from 153 to 207. At 320 and 330 m, increasing only the penalty reduced switches from six to four. Forced gap closure was feasible only at 340 m among the tested ceilings. Covered counts describe sampled model flags.

The [saved results](LoopMIT_FRR_Supporting_Data/outputs/corridor_study/ghat_transition_controlled_sensitivity.json) include solver status, mode flags and profiles for feasible cases. The rerun compares all 16 outcomes with the archive and requires no raster download.

## Reproduce the checks and figures

Run these commands from the repository root with Python 3.12:

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python LoopMIT_FRR_Supporting_Data/verify_archive.py
python LoopMIT_FRR_Supporting_Data/work/render_frr_figures.py build/figures
```

The archive check reads all 55,950 railway feature rows and their holdout metrics, compares the terrain totals with the classified raster, and recalculates the sampled profile constraints. The figure command creates eight vector PDFs from the archived results. See the [figure-to-evidence guide](LoopMIT_FRR_Supporting_Data/evidence_crosswalk.md) to trace individual plots and maps.

## Rerun models on the archived inputs

```sh
python LoopMIT_FRR_Supporting_Data/work/rerun_ghat.py
python LoopMIT_FRR_Supporting_Data/work/check_ghat_transition_controls.py --check --output build/ghat-transition-controls.json
python LoopMIT_FRR_Supporting_Data/work/optimize_low_relief_profile.py --output build/low-relief.json
python LoopMIT_FRR_Supporting_Data/work/evaluate_india_rail_ml.py --output build/rail-metrics.csv
```

- **Ghat geometry** reruns the two original spines at three spacings each and checks the shifted profile and two forced-gap limits. The inputs are the stored surface samples.
- **Lower-relief geometry** reruns the 12 interval-and-spacing cases from archived terrain and writes the new profiles under `build/`.
- **Rail labels** retrains the classifiers on the archived feature table and reports geographic holdout performance. It predicts recorded OpenStreetMap tags, with no role in assigning tube construction types.

The model runs use archived terrain or features and preserve the saved results. Rebuilding the atlas or extracting features from source needs external data and additional geospatial dependencies. See the [archive guide](LoopMIT_FRR_Supporting_Data/README.md) and [data credits and terms](DATA_SOURCES.md).

## Repository contents

- [Evidence archive and analysis scripts](LoopMIT_FRR_Supporting_Data/)
- [Figures used in the report](LoopMIT_FRR_Overleaf_Expanded/)

The report discloses the use of OpenAI Codex for technical editing, typesetting and reproducible visualization code.
