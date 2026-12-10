"""Screen smooth city-waypoint curves; exploratory geometry, not optimized alignments."""
from pathlib import Path
import json,math
import numpy as np
from scipy.interpolate import splprep,splev
from scipy.ndimage import map_coordinates
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/corridor_study';OUT.mkdir(exist_ok=True)
places={a['name']:a for a in json.loads((OUT/'osm_place_centers.json').read_text()) if a['place']=='city'}
FAMILIES={
 'western':['Mumbai','Panvel','Pune','Satara','Kolhapur','Belagavi','Hubballi','Tumakuru','Bengaluru'],
 'inland':['Mumbai','Panvel','Pune','Solapur','Vijayapura','Hubballi','Tumakuru','Bengaluru']}
G=np.load(ROOT/'outputs/india_terrain/india_elevation_0p01deg.npz');Z=G['elevation_m'];LAND=G['land_mask'];WEST=float(G['west']);NORTH=float(G['north']);STEP=float(G['cell_degrees'])
LAT0=16;LON0=75;KM_X=111.32*math.cos(math.radians(LAT0));KM_Y=111.13
RREQ=(700/3.6)**2/(0.15*9.81)/1000
rows=[];curves={}
for family,names in FAMILIES.items():
 wp=np.array([[places[n]['lon'],places[n]['lat']] for n in names]);xy=np.column_stack(((wp[:,0]-LON0)*KM_X,(wp[:,1]-LAT0)*KM_Y))
 chord=np.r_[0,np.cumsum(np.linalg.norm(np.diff(xy,axis=0),axis=1))];u=chord/chord[-1]
 for smooth in [0,200,1000,5000,20000]:
  try:
   tck,_=splprep([xy[:,0],xy[:,1]],u=u,s=smooth,k=3,w=[100]+[1]*(len(names)-2)+[100])
  except ValueError:continue
  uu=np.linspace(0,1,2500)
  xx,yy=splev(uu,tck);dx,dy=splev(uu,tck,der=1);ddx,ddy=splev(uu,tck,der=2)
  xyout=np.column_stack((xx,yy));ds=np.linalg.norm(np.diff(xyout,axis=0),axis=1);dist=np.r_[0,np.cumsum(ds)]
  radius=(np.array(dx)**2+np.array(dy)**2)**1.5/np.maximum(abs(np.array(dx)*np.array(ddy)-np.array(dy)*np.array(ddx)),1e-12)
  ll=np.column_stack((LON0+np.array(xx)/KM_X,LAT0+np.array(yy)/KM_Y))
  rr=(NORTH-ll[:,1])/STEP;cc=(ll[:,0]-WEST)/STEP
  land=map_coordinates(LAND.astype(np.uint8),[rr,cc],order=0,mode='nearest').astype(bool)
  elev=map_coordinates(Z,[rr,cc],order=1,mode='nearest');elev=np.where(land,elev,np.nan)
  at_wp=np.column_stack(splev(u,tck));dev=np.linalg.norm(at_wp-xy,axis=1)
  row={'family':family,'smoothing_parameter_km2':smooth,'length_km':round(float(dist[-1]),1),'minimum_radius_km':round(float(np.min(radius)),2),'radius_p05_km':round(float(np.percentile(radius,5)),2),'fraction_curve_samples_below_700kmh_screen':round(float(np.mean(radius<RREQ)),4),'maximum_waypoint_deviation_km':round(float(np.max(dev)),1),'mean_waypoint_deviation_km':round(float(np.mean(dev)),1),'land_mask_fraction':round(float(np.mean(land)),4),'elevation_min_m':round(float(np.nanmin(elev)),1),'elevation_max_m':round(float(np.nanmax(elev)),1),'status':'radius_screen_pass' if np.min(radius)>=RREQ else 'radius_screen_fail'}
  rows.append(row);curves[f'{family}_s{smooth}']={'lon':ll[:,0].round(5).tolist(),'lat':ll[:,1].round(5).tolist(),'distance_km':dist.round(3).tolist(),'ground_m':np.nan_to_num(elev,nan=-9999).round(1).tolist()}
(OUT/'candidate_curve_screen.json').write_text(json.dumps({'required_radius_km':round(RREQ,2),'method':'Weighted parametric cubic smoothing splines through OSM city-centre waypoints; exploratory, no exclusion/terrain optimization','results':rows},indent=2))
(OUT/'candidate_curve_geometries.json').write_text(json.dumps(curves,separators=(',',':')))
for r in rows:print(r['family'],r['smoothing_parameter_km2'],r['length_km'],r['minimum_radius_km'],r['maximum_waypoint_deviation_km'],r['status'])
fig,ax=plt.subplots(figsize=(11,8),facecolor='#f7f9f7');ax.set_facecolor('#f7f9f7')
minlon,maxlon,minlat,maxlat=72.4,78.1,12.6,19.4
r0=max(0,int((NORTH-maxlat)/STEP));r1=min(Z.shape[0],int((NORTH-minlat)/STEP))
c0=max(0,int((minlon-WEST)/STEP));c1=min(Z.shape[1],int((maxlon-WEST)/STEP))
bg=np.where(LAND[r0:r1:3,c0:c1:3],Z[r0:r1:3,c0:c1:3],np.nan)
ax.imshow(bg,extent=[WEST+c0*STEP,WEST+c1*STEP,NORTH-r1*STEP,NORTH-r0*STEP],origin='upper',cmap='gist_earth',vmin=0,vmax=1250,alpha=.35,zorder=0)
for family,names in FAMILIES.items():
 wp=np.array([[places[n]['lon'],places[n]['lat']] for n in names]);ax.plot(wp[:,0],wp[:,1],'o--',alpha=.35,label=f'{family} place-centre links')
 for smooth in [0,200]:
  key=f'{family}_s{smooth}'
  if key in curves:ax.plot(curves[key]['lon'],curves[key]['lat'],lw=1.7,label=f'{family} spline s={smooth}')
for n in set(sum(FAMILIES.values(),[])):
 p=places[n];ax.text(p['lon']+.04,p['lat']+.03,n,fontsize=7)
ax.set(xlabel='Longitude (°E)',ylabel='Latitude (°N)',title='Exploratory Mumbai–Bengaluru curve families\nGeometry screen only — not proposed alignments');ax.set_aspect(1/np.cos(np.deg2rad(16)));ax.grid(alpha=.2);ax.legend(fontsize=7,ncol=2,loc='lower left');fig.tight_layout();fig.savefig(OUT/'candidate_curve_screen.png',dpi=170)
