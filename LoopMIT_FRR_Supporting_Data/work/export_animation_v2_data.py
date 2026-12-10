"""Package audited study profiles and a Copernicus GLO-90 terrain patch for animation."""
from pathlib import Path
import json,sys,math
import numpy as np
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/hyperloop_animation_v2';STUDY=ROOT/'outputs/corridor_study'
sys.path.insert(0,str(ROOT/'work/pydeps'));sys.path.insert(0,str(ROOT/'work'))
import rasterio
from PIL import Image
from matplotlib import colormaps
from native_resolution_ghat_optimization import solve
D=json.loads((STUDY/'ghat_lateral_candidate_300m.json').read_text());g=np.asarray(D['ground_m']);n=len(g)
R=solve(g,.1,time_limit=45,max_cover=340,max_support=40,ordinary_endpoints=True,minimum_centreline_elevation_m=0,switch_penalty_km=10,forced_covered_indices=range(195,198))
assert R['status']==0 and R['independent_check']
curves=json.loads((STUDY/'terminal_area_curve_geometries.json').read_text())
coarse=json.loads((STUDY/'mixed_ghat_feasibility.json').read_text())['results'];c=next(r for r in coarse if r['section']=='inland_ghat')
dist=np.asarray(curves['inland_s0']['distance_km']);km=np.arange(45,75.0001,.1)
lon=np.interp(km,dist,curves['inland_s0']['lon']);lat=np.interp(km,dist,curves['inland_s0']['lat'])
with rasterio.open(ROOT/'work/data/dem/N18_00_E073_00.tif') as ds:
 og=np.array([v[0] for v in ds.sample(zip(lon,lat))],float)
 cy=np.interp(km,np.asarray(c['distance_km']),np.asarray(c['tube_m']))
 flags=np.asarray(c['covered_ground_flags'])[np.clip(np.rint(km-np.asarray(c['distance_km'])[0]).astype(int),0,len(c['covered_ground_flags'])-1)].astype(bool)
 ordinary=(cy>=og-8)&(cy<=og+42);covered=(cy>=og-202)&(cy<=og-12);bad=~np.where(flags,covered,ordinary)
 assert int(bad.sum())==130,(bad.sum(),len(bad))
 # Cross-track native DSM patch around shifted conditional route, 4 km each side.
 L=np.asarray(D['sampled_lon']);A=np.asarray(D['sampled_lat']);along_idx=np.arange(0,n,3);cross=np.linspace(-4,4,25);patch=[]
 for i in along_idx:
  j0=max(0,i-2);j1=min(n-1,i+2);dy=(A[j1]-A[j0])*111.1;dx=(L[j1]-L[j0])*111.1*math.cos(math.radians(A[i]));norm=math.hypot(dx,dy);nx=-dy/norm;ny=dx/norm
  row=[]
  for offset in cross:
   xx=L[i]+offset*nx/(111.1*math.cos(math.radians(A[i])));yy=A[i]+offset*ny/111.1
   assert ds.bounds.left<=xx<ds.bounds.right and ds.bounds.bottom<=yy<ds.bounds.top,(xx,yy)
   row.append(round(float(next(ds.sample([(xx,yy)]))[0]),2))
  patch.append(row)
base=json.loads((STUDY/'low_relief_near_surface_profiles.json').read_text())['results']
low=[]
for name in ('western_low_relief','inland_low_relief'):
 r=next(x for x in base if x['section']==name and x['spacing_km']==.1 and x['max_cut_m']==10)
 low.append({'name':name,'ground':np.round(r['ground_m'],2).tolist(),'tube':np.round(r['tube_m'],2).tolist(),'meanAbsDepartureM':round(r['mean_abs_departure_m'],2),'reliefM':r['ground_relief_m']})
route=[]
for name in ('western_s0','inland_s0'):
 q=curves[name];idx=np.linspace(0,len(q['lon'])-1,170).round().astype(int);route.append({'name':name,'lon':[round(q['lon'][i],5) for i in idx],'lat':[round(q['lat'][i],5) for i in idx]})
result={'meta':{'status':'exploratory geometric sensitivity, not a selected route or structure design','source':'Copernicus GLO-90 native tile N18_00_E073_00; 0.01-degree India map','verticalExaggeration':16,'tubeVisualRadiusIsExaggerated':True},'map':{'west':68,'east':99,'south':6,'north':38,'routes':route},'original':{'ground':np.round(og,2).tolist(),'coarseTube':np.round(cy,2).tolist(),'violations':bad.tolist(),'count':int(bad.sum())},'shifted':{'distanceKm':[round(i*.1,1) for i in range(n)],'ground':np.round(g,2).tolist(),'tube300':np.round(D['tube_m'],2).tolist(),'flags300':D['covered_flags'],'tube340':np.round(R['tube_m'],2).tolist(),'flags340':R['covered_flags'],'patch':patch,'crossKm':cross.round(2).tolist(),'alongIndices':along_idx.tolist()},'lowRelief':low}
(OUT/'study_data.json').write_text(json.dumps(result,separators=(',',':')))
# Transparent color relief map. Source raster remains the project's 0.01-degree national overview.
a=np.load(ROOT/'outputs/india_terrain/india_elevation_0p01deg.npz');land=a['land_mask'][::4,::4];raster=rasterio.open(ROOT/'outputs/india_terrain/local_relief_5km_m.tif');rel=raster.read(1,out_shape=land.shape,resampling=rasterio.enums.Resampling.average);raster.close();norm=np.clip(np.log1p(np.maximum(rel,0))/np.log1p(500),0,1);rgba=(colormaps['magma'](norm)*255).astype('uint8');rgba[:,:,3]=np.where(land,255,0).astype('uint8');Image.fromarray(rgba).save(OUT/'india_relief_texture.png')
print('exported',OUT/'study_data.json','patch',len(patch),len(patch[0]),'original violations',bad.sum(),'shifted 340',R['covered_node_count'])
