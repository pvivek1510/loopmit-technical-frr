# India-wide terrain deliverables for the FRR

## Figures included

- [Local relief map](../../../LoopMIT_FRR_Overleaf_Expanded/india_local_relief.jpg)
- [Relief classes map](../../../LoopMIT_FRR_Overleaf_Expanded/india_terrain_classes.jpg)
- `frr_figure_caption.md` records the shared map method and source credit.

## Data and reproducibility

- `terrain_class.tif` is the included EPSG:4326 GeoTIFF at 0.01° spacing.
- `terrain_class_summary.csv` — area-weighted class shares.
- `tile_manifest.csv` — 373 source tiles and download/read status; all succeeded.
- `methods_and_limitations.md` — equations, source description, data resolution, and limits.
- Reproduction scripts in the project workspace: `work/build_india_terrain.py` then `work/render_india_terrain.py` (requires Python rasterio, NumPy, SciPy, Matplotlib). The first script needs network access to the Copernicus public AWS bucket.

The elevation, relief and slope rasters and the intermediate elevation archive are generated upstream. They need to be rebuilt for a raw-data rerun of the maps and feature extraction.

The national overview is for broad terrain screening. It does **not** select Hyperloop construction type. Use the finer Copernicus source data and further engineering/geotechnical evidence for the corridor case study.
