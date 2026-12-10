"""Native GLO-90 profile feasibility for two non-Ghat exploratory corridor windows."""
from pathlib import Path
import json,sys,math
import numpy as np
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/corridor_study'
sys.path.insert(0,str(ROOT/'work/pydeps'))
import rasterio
from native_resolution_ghat_optimization import solve
curves=json.loads((OUT/'terminal_area_curve_geometries.json').read_text())
SECTIONS=[('western_low_relief','western_s0',515,545),('inland_low_relief','inland_s0',315,345)]
tiles={}
for ident in ['N15_00_E075_00','N17_00_E075_00','N18_00_E075_00']:
 tiles[ident]=rasterio.open(ROOT/'work/data/dem'/f'{ident}.tif')
results=[]
for label,key,a,b in SECTIONS:
 c=curves[key];dist=np.asarray(c['distance_km'])
 for step in (.1,.05):
  km=np.arange(a,b+step/2,step);lon=np.interp(km,dist,c['lon']);lat=np.interp(km,dist,c['lat']);g=[];src=[]
  for x,y in zip(lon,lat):
   matches=[(ident,ds) for ident,ds in tiles.items() if ds.bounds.left<=x<ds.bounds.right and ds.bounds.bottom<=y<ds.bounds.top]
   assert len(matches)==1,(x,y,matches)
   ident,ds=matches[0];z=float(next(ds.sample([(x,y)]))[0]);g.append(z);src.append(ident)
  g=np.asarray(g);assert np.isfinite(g).all() and (g>-1000).all()
  for variant,forced in [('optimized',()),('ordinary_only',range(len(g)))]:
   result=solve(g,step,90,max_cover=200,max_support=40,ordinary_endpoints=True,minimum_centreline_elevation_m=0,forced_ordinary_indices=forced)
   result.update(section=label,curve=key,km_range=[a,b],step_km=step,variant=variant,source_tiles=sorted(set(src)),ground_relief_m=round(float(np.ptp(g)),2),ground_m=g.tolist())
   results.append(result);print(label,step,variant,result['status'],result.get('covered_node_count'),result.get('mode_changes'),result['runtime_s'],flush=True)
   (OUT/'low_relief_native_feasibility.json').write_text(json.dumps({'method':'Native GLO-90 DSM point sampling on exploratory spine at stated spacing; study-assumed ordinary/covered envelopes; 700km/h reference dynamics; no structural design.','results':results},indent=2))
for ds in tiles.values():ds.close()
