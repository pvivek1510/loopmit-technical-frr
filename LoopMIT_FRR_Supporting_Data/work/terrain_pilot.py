"""Reproducible Copernicus GLO-90 pilot terrain metrics for Innoquest."""
from pathlib import Path
import csv
import numpy as np
import rasterio
from scipy.ndimage import maximum_filter, minimum_filter
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
TILES = ROOT / "work/data/dem"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

fig, axes = plt.subplots(2, 4, figsize=(20, 9), constrained_layout=True)
rows = []
for col, name in enumerate(("N19_00_E072_00", "N18_00_E073_00", "N16_00_E075_00", "N12_00_E077_00")):
    with rasterio.open(TILES / f"{name}.tif") as ds:
        z = ds.read(1, masked=True).filled(np.nan).astype("float64")
        lon0, lat0, lon1, lat1 = ds.bounds
        midlat = (lat0 + lat1) / 2
        dy = 111_132 * abs(ds.transform.e)
        dx = 111_320 * np.cos(np.deg2rad(midlat)) * abs(ds.transform.a)
    gy, gx = np.gradient(z, dy, dx)
    slope = 100 * np.hypot(gx, gy)
    # About 1 km square; local max-min relief is intuitive and unit-preserving.
    window = max(3, int(round(1000 / np.mean([dx, dy]))))
    if window % 2 == 0:
        window += 1
    relief = maximum_filter(z, size=window) - minimum_filter(z, size=window)
    # Excludes open sea and zero-elevation coastal cells from summary statistics.
    valid = np.isfinite(z) & np.isfinite(slope) & np.isfinite(relief) & (z > 1)
    for metric, arr in (("elevation_m", z), ("slope_percent", slope), ("local_relief_1km_m", relief)):
        values = arr[valid]
        for pct in (5, 25, 50, 75, 95):
            rows.append(dict(tile=name, metric=metric, percentile=pct, value=float(np.percentile(values, pct))))
    for row, (arr, label, cmap, vmax) in enumerate(((z, "Elevation (m)", "terrain", np.nanpercentile(z, 99)), (relief, "Local relief, ~1 km (m)", "magma", np.nanpercentile(relief, 99)))):
        ax = axes[row, col]
        im = ax.imshow(arr, extent=(lon0, lon1, lat0, lat1), origin="upper", cmap=cmap, vmin=0, vmax=vmax)
        ax.set_title(f"{name}: {label}")
        ax.set_xlabel("Longitude (°E)")
        ax.set_ylabel("Latitude (°N)")
        fig.colorbar(im, ax=ax, shrink=.8)
    print(name, "pixel_m", round(dx,1), round(dy,1), "window_px", window, "valid_fraction", round(valid.mean(),3), "elev_median", round(np.median(z[valid]),1), "relief95", round(np.percentile(relief[valid],95),1))

fig.suptitle("India terrain screening | Copernicus DEM GLO-90", fontsize=16)
fig.savefig(OUT / "terrain_pilot_western_india.png", dpi=160, bbox_inches="tight")
with (OUT / "terrain_pilot_metrics.csv").open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["tile", "metric", "percentile", "value"])
    writer.writeheader(); writer.writerows(rows)
