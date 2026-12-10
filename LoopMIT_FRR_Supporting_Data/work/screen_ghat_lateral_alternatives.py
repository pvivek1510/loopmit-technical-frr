"""Explore nearby smooth Ghat offsets; terrain geometry only, not route selection."""
from pathlib import Path
import json,sys,math
import numpy as np
from scipy.signal import savgol_filter
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/corridor_study'
sys.path.insert(0,str(ROOT/'work/pydeps'))
import rasterio
from native_resolution_ghat_optimization import solve
curves=json.loads((OUT/'terminal_area_curve_geometries.json').read_text())
KX=111.32*math.cos(math.radians(18.85));KY=111.13
rows=[]
with rasterio.open(ROOT/'work/data/dem/N18_00_E073_00.tif') as ds:
 for key in ('western_s0','inland_s0'):
  p=curves[key];d=np.asarray(p['distance_km']);x=np.asarray(p['lon'])*KX;y=np.asarray(p['lat'])*KY
  # Direction and normal from 9 km-smoothed parent spline; endpoints of offset window have zero offset and slope.
  sx=savgol_filter(x,31,3);sy=savgol_filter(y,31,3)
  tx=np.gradient(sx,d);ty=np.gradient(sy,d);norm=np.hypot(tx,ty);nx=-ty/norm;ny=tx/norm
  for window_start,window_end,amplitude in [(20,100,a) for a in (0,-3,3,-6,6,-9,9)]+[(0,120,a) for a in (-5,5,-10,10,-15,15,-20,20,-25,25)]:
   t=np.clip((d-window_start)/(window_end-window_start),0,1);window=np.where((d>=window_start)&(d<=window_end),.5*(1-np.cos(2*np.pi*t)),0)
   xx=x+amplitude*window*nx;yy=y+amplitude*window*ny
   # Smoothed differential curvature is a preliminary screen, not a survey/design check.
   ux=savgol_filter(xx,31,3);uy=savgol_filter(yy,31,3)
   dx=np.gradient(ux,d);dy=np.gradient(uy,d);ddx=np.gradient(dx,d);ddy=np.gradient(dy,d)
   radius=(dx*dx+dy*dy)**1.5/np.maximum(abs(dx*ddy-dy*ddx),1e-9)
   local=(d>=window_start)&(d<=window_end)
   actual=np.r_[0,np.cumsum(np.hypot(np.diff(xx),np.diff(yy)))]
   lo=np.interp(45,d,actual);hi=np.interp(75,d,actual)
   s=np.arange(lo,hi+.00001,.1)
   lon=np.interp(s,actual,xx)/KX;lat=np.interp(s,actual,yy)/KY
   ground=np.array([v[0] for v in ds.sample(zip(lon,lat))],dtype=float)
   # Include final point only if 0.1 km spacing remains exact; solve only regularly spaced samples.
   r=solve(ground,.1,time_limit=12,max_cover=200,max_support=40,ordinary_endpoints=True,minimum_centreline_elevation_m=0)
   r300=solve(ground,.1,time_limit=12,max_cover=300,max_support=40,ordinary_endpoints=True,minimum_centreline_elevation_m=0) if np.min(radius[local])>=25.69 else None
   all_lon=xx/KX;all_lat=yy/KY
   broad=(all_lon>=73+8/60)&(all_lon<=73+19/60)&(all_lat>=18+54/60)&(all_lat<=19+10/60)&(d>=0)&(d<=120)
   broad_ghat=(lon>=73+8/60)&(lon<=73+19/60)&(lat>=18+54/60)&(lat<=19+10/60)
   row={'spine':key,'offset_amplitude_km':amplitude,'offset_window_parent_chainage_km':[window_start,window_end],'tested_parent_chainage_km':[45,75],'tested_modified_length_km':round(float(s[-1]-s[0]),2),'approx_min_horizontal_radius_window_km':round(float(np.min(radius[local])),2),'native_ground_relief_m':round(float(np.ptp(ground)),1),'broad_matheran_rectangle_sampled_parent_chainage_km':[round(float(d[np.flatnonzero(broad)[0]]),2),round(float(d[np.flatnonzero(broad)[-1]]),2)] if broad.any() else None,'broad_matheran_rectangle_ghat_sample_count':int(broad_ghat.sum()),'cover200_status':r['status'],'cover200_feasible':bool(r['status']==0 and r.get('independent_check',False)),'cover300_status':r300['status'] if r300 else None,'cover300_feasible':bool(r300 and r300['status']==0 and r300.get('independent_check',False)),'cover300_covered_nodes':r300.get('covered_node_count') if r300 else None,'cover300_mode_changes':r300.get('mode_changes') if r300 else None,'sampled_path_lon':lon.tolist(),'sampled_path_lat':lat.tolist()}
   rows.append(row);print(key,window_start,window_end,amplitude,row['approx_min_horizontal_radius_window_km'],row['native_ground_relief_m'],row['cover200_status'],row['cover300_status'],flush=True)
(OUT/'ghat_lateral_alternatives.json').write_text(json.dumps({'method':'Bell-shaped lateral offsets in parent-chainage windows km 20-100 or 0-120, plus two zero-offset baselines. Approximate curvature from smoothed coordinates. Native GLO-90 sampled at 0.1 km actual arc length. All cases use the 200 m cover test. Only radius-screen passes enter the 300 m test. Both use 40 m support, 10 m cut, ordinary endpoints and y >= 0. Environmental and land clearance remain unresolved.','rows':rows},indent=2))
