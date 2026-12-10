"""Evaluate 1 km Ghat MILP profiles against native Copernicus GLO-90 samples."""
from pathlib import Path
import json,sys
import numpy as np
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/corridor_study'
sys.path.insert(0,str(ROOT/'work/pydeps'))
import rasterio
curves=json.loads((OUT/'terminal_area_curve_geometries.json').read_text())
sol=json.loads((OUT/'mixed_ghat_feasibility.json').read_text())['results']
rows=[]
with rasterio.open(ROOT/'work/data/dem/N18_00_E073_00.tif') as ds:
 for r in sol:
  key='western_s0' if r['section']=='western_ghat' else 'inland_s0';c=curves[key]
  km=np.arange(45,75.0001,.1);dist=np.asarray(c['distance_km'])
  lon=np.interp(km,dist,c['lon']);lat=np.interp(km,dist,c['lat'])
  g=np.array([v[0] for v in ds.sample(zip(lon,lat))],dtype=float)
  y=np.interp(km,r['distance_km'],r['tube_m'])
  z=np.asarray(r['covered_ground_flags'],dtype=bool)
  node_idx=np.clip(np.rint(km-45).astype(int),0,len(z)-1);mode=z[node_idx]
  ordinary=(y>=g-8)&(y<=g+42)
  covered=(y>=g-202)&(y<=g-12)
  assigned=np.where(mode,covered,ordinary)
  either=ordinary|covered
  grade=np.diff(y)/100
  # Linear interpolation has slope jumps at 1 km nodes; do not treat it as a smoothed design curve.
  rows.append({'section':r['section'],'native_tile':'Copernicus GLO-90 N18_00_E073_00','sampling_interval_km':.1,'sample_count':len(km),'assigned_mode_envelope_violations':int((~assigned).sum()),'either_mode_envelope_violations':int((~either).sum()),'largest_ordinary_excess_m':round(float(np.maximum.reduce([g-8-y,y-g-42,np.zeros_like(g)]).max()),1),'largest_covered_excess_m':round(float(np.maximum.reduce([g-202-y,y-g+12,np.zeros_like(g)]).max()),1),'maximum_piecewise_linear_grade_percent':round(float(abs(grade).max()*100),2),'note':'Native DSM checked against interpolation of 1km optimized centreline; not a reoptimization. Pointwise modes assigned from nearest 1km node. Portals and vertical curvature unresolved.'})
(OUT/'native_dem_mixed_profile_audit.json').write_text(json.dumps({'source_tile':'work/data/dem/N18_00_E073_00.tif','rows':rows},indent=2))
for row in rows:print(row)
