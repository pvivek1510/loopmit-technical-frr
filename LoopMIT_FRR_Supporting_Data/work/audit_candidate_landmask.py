"""Locate candidate sections outside the coarse India mask; not a hydrology model."""
from pathlib import Path
import json
import numpy as np
from scipy.ndimage import map_coordinates
root=Path(__file__).resolve().parents[1];out=root/'outputs/corridor_study'
curves=json.loads((out/'candidate_curve_geometries.json').read_text())
g=np.load(root/'outputs/india_terrain/india_elevation_0p01deg.npz');land=g['land_mask'];west=float(g['west']);north=float(g['north']);step=float(g['cell_degrees'])
results={}
for name,c in curves.items():
 if not (name.endswith('_s0') or name.endswith('_s200')):continue
 lon=np.array(c['lon']);lat=np.array(c['lat']);d=np.array(c['distance_km'])
 mask=map_coordinates(land.astype(np.uint8),[(north-lat)/step,(lon-west)/step],order=0,mode='nearest').astype(bool)
 spans=[];start=None
 for i,b in enumerate(mask):
  if not b and start is None:start=i
  if b and start is not None:
   j=i-1;spans.append({'from_km':round(float(d[start]),2),'to_km':round(float(d[j]),2),'sampled_length_km':round(float(d[j]-d[start]),2),'mid_lon':round(float(lon[(start+j)//2]),5),'mid_lat':round(float(lat[(start+j)//2]),5) });start=None
 if start is not None:
  j=len(mask)-1;spans.append({'from_km':round(float(d[start]),2),'to_km':round(float(d[j]),2),'sampled_length_km':round(float(d[j]-d[start]),2),'mid_lon':round(float(lon[(start+j)//2]),5),'mid_lat':round(float(lat[(start+j)//2]),5)})
 results[name]={'outside_land_mask_samples':int((~mask).sum()),'sample_count':len(mask),'spans':spans}
(out/'candidate_landmask_audit.json').write_text(json.dumps(results,indent=2))
for k,v in results.items():print(k,v)
