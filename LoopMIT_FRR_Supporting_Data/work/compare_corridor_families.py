"""Broad terrain comparison of place-centre corridor families, not alignments."""
from pathlib import Path
import json,math
import numpy as np
from scipy.ndimage import map_coordinates
root=Path(__file__).resolve().parents[1]
out=root/'outputs/corridor_study'
items=json.loads((out/'osm_place_centers.json').read_text())
centers={x['name']:x for x in items if x['place']=='city'}
g=np.load(root/'outputs/india_terrain/india_elevation_0p01deg.npz')
z=g['elevation_m'];land=g['land_mask'];west=float(g['west']);north=float(g['north']);step=float(g['cell_degrees'])
families={
 'western_existing_infrastructure_axis':['Mumbai','Panvel','Pune','Satara','Kolhapur','Belagavi','Hubballi','Tumakuru','Bengaluru'],
 'inland_eastern_hypothesis':['Mumbai','Panvel','Pune','Solapur','Vijayapura','Hubballi','Tumakuru','Bengaluru']
}
def km(a,b):
 x=(b[0]-a[0])*111.32*math.cos(math.radians((a[1]+b[1])/2));y=(b[1]-a[1])*111.13
 return math.hypot(x,y)
results=[]
for name,names in families.items():
 coords=[(centers[n]['lon'],centers[n]['lat']) for n in names]
 samples=[];cum=[0.]
 for a,b in zip(coords,coords[1:]):
  length=km(a,b);n=max(2,math.ceil(length))
  for u in np.linspace(0,1,n,endpoint=False):
   pt=(a[0]+u*(b[0]-a[0]),a[1]+u*(b[1]-a[1]));samples.append(pt)
  cum.append(cum[-1]+length)
 samples.append(coords[-1]);p=np.array(samples)
 rr=(north-p[:,1])/step;cc=(p[:,0]-west)/step
 elev=map_coordinates(z,[rr,cc],order=1,mode='nearest')
 on_land=map_coordinates(land.astype(np.uint8),[rr,cc],order=0,mode='nearest').astype(bool)
 d=np.r_[0,np.cumsum([km(a,b) for a,b in zip(samples,samples[1:])])]
 valid=np.isfinite(elev)&on_land
 # Terrain roughness along the drawn city-centre lines; raw ground grade is not tube grade.
 clean=np.where(valid,elev,np.nan)
 local=np.abs(np.diff(clean))
 result={'family':name,'waypoints':names,'city_centre_polyline_km':round(float(d[-1]),1),'terrain_samples':len(samples),'land_mask_sample_fraction':round(float(on_land.mean()),4),'valid_elevation_fraction':round(float(valid.mean()),4),'elevation_min_m':round(float(np.nanmin(clean)),1),'elevation_max_m':round(float(np.nanmax(clean)),1),'total_absolute_ground_change_m':round(float(np.nansum(local)),1),'ground_elevation_p95_m':round(float(np.nanpercentile(clean,95)),1),'segment_lengths_km':{f'{a}–{b}':round(cum[i+1]-cum[i],1) for i,(a,b) in enumerate(zip(names,names[1:]))}}
 results.append(result)
(out/'corridor_family_terrain_comparison.json').write_text(json.dumps(results,indent=2,ensure_ascii=False))
for r in results:print(r['family'],r['city_centre_polyline_km'],'km',r['elevation_min_m'],r['elevation_max_m'],'m','abs ground change',r['total_absolute_ground_change_m'])
