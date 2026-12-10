# LoopMIT FRR Supporting Data

This archive supports the numerical claims and figures in the technical Final Research Report. It is a research record, not an approved alignment or civil design.

## Contents

- `outputs/india_terrain/`: the derived terrain-class raster, terrain-class totals, and the 373-tile manifest.
- `outputs/ml_india_audit/`: railway feature table, label inventory, geographic holdout metrics, and audit notes.
- `outputs/corridor_study/`: route geometry, sampled ground and tube profiles, scenario outputs, and numbered interpretation notes.
- `work/*.py`: current and historical analysis and plotting scripts. Their relative paths assume this directory layout.
- [Evidence and figure crosswalk](evidence_crosswalk.md): identifies the source and scope of every data figure in the report.

## Reproduction

Use Python with the packages in `requirements.txt`. Run `python verify_report_numbers.py` to check the headline published numbers against the saved outputs. From the archive root, run the analysis scripts from the `work` directory, for example:

```sh
python work/evaluate_india_rail_ml.py
python work/native_resolution_ghat_optimization.py
python work/screen_ghat_lateral_alternatives.py
python work/screen_ghat_mode_transitions.py
python work/screen_low_relief_native.py
python work/optimize_low_relief_profile.py
```

These scripts write results under `outputs/`. Some source scripts perform longer optimizations and may take more than the report compile time. The archive includes their saved numerical outputs so reported values can be checked without rerunning every case.

Run `python verify_archive.py` with NumPy and Pillow to check archived file structure, the terrain raster counts, all 55,950 feature records, model score arithmetic, the two sets of Mumbai mask results and the sampled profile constraints. This script reads the saved outputs and leaves them unchanged. Some historical route exports encode unavailable surface estimates as `NaN`. Readers using strict JSON parsers should treat these entries as missing surface values.

The archived outputs support checking the published numerical values and regenerating the eight vector figures. To rerun the raster and corridor calculations from source, first restore the required Copernicus terrain tiles and boundary inputs under the paths specified in the scripts. The manifest identifies the national tiles. The compiled report and its included maps require no downloads.

## Data provenance and limits

- Copernicus DEM GLO-90: https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM
- Natural Earth countries: https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/
- OpenStreetMap data via Geofabrik India: https://download.geofabrik.de/asia/india.html (ODbL 1.0; attribution to OpenStreetMap contributors)

The national feature table and geographic holdout metrics are included. Rebuilding the feature table requires the original Geofabrik extract or a corresponding filtered railway export and the derived terrain rasters. Those inputs are outside this compact archive. Source-raster elevations are a digital surface model, not surveyed bare ground. The saved route curves are exploratory and do not include land, environmental, subsurface or structural clearance.

The FRR discloses where OpenAI Codex assisted with technical editing, layout and visualization code.
