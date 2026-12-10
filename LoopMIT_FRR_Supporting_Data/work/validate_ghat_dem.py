"""Check high-relief Ghat section against downloaded native GLO-90 tile."""
from pathlib import Path
import json,sys
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'work/pydeps'))
import rasterio
c=json.loads((ROOT/'outputs/corridor_study/terminal_area_curve_geometries.json').read_text())
result={}
with rasterio.open(ROOT/'work/data/dem/N18_00_E073_00.tif') as ds:
 for key in ['western_s0','inland_s0']:
  x=c[key];d=np.array(x['distance_km']);u=np.arange(45,75.001,.1)
  lon=np.interp(u,d,x['lon']);lat=np.interp(u,d,x['lat'])
  z=np.array([v[0] for v in ds.sample(zip(lon,lat))])
  result[key]={'source_tile':'Copernicus GLO-90 N18_00_E073_00','section_km':[45,75],'sample_spacing_km':.1,'minimum_dsm_m':round(float(np.min(z)),1),'maximum_dsm_m':round(float(np.max(z)),1),'sampled_relief_m':round(float(np.ptp(z)),1),'finite_sample_fraction':round(float(np.mean(np.isfinite(z))),4)}
(ROOT/'outputs/corridor_study/ghat_native_dem_check.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
