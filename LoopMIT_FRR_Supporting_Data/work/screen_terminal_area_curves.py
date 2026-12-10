"""Terminal-area anchor sensitivity; mapped interchanges are not station parcels."""
from pathlib import Path
import json,math
import numpy as np
from scipy.interpolate import splprep,splev
from scipy.ndimage import map_coordinates
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1];out=root/'outputs/corridor_study'
places={a['name']:a for a in json.loads((out/'osm_place_centers.json').read_text()) if a['place']=='city'}
features={x['id']:x for x in json.loads((out/'terminal_osm_features.json').read_text())}
start=features[5221297179];end=features[338274462]
families={'western':['Panvel','Pune','Satara','Kolhapur','Belagavi','Hubballi','Tumakuru'],'inland':['Panvel','Pune','Solapur','Vijayapura','Hubballi','Tumakuru']}
g=np.load(root/'outputs/india_terrain/india_elevation_0p01deg.npz');land=g['land_mask'];z=g['elevation_m'];west=float(g['west']);north=float(g['north']);step=float(g['cell_degrees'])
LAT0=16;LON0=75;KX=111.32*math.cos(math.radians(LAT0));KY=111.13
rreq=(700/3.6)**2/(.15*9.81)/1000
results=[];geometries={}
for family,names in families.items():
 nodes=[start]+[places[n] for n in names]+[end]
 ll=np.array([[p['lon'],p['lat']] for p in nodes]);xy=np.column_stack(((ll[:,0]-LON0)*KX,(ll[:,1]-LAT0)*KY))
 u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(xy,axis=0),axis=1))];u=u/u[-1]
 for s in [0,200]:
  tck,_=splprep([xy[:,0],xy[:,1]],u=u,s=s,k=3,w=[100]+[1]*(len(nodes)-2)+[100])
  uu=np.linspace(0,1,3000);xx,yy=splev(uu,tck);dx,dy=splev(uu,tck,der=1);ddx,ddy=splev(uu,tck,der=2)
  radius=(np.array(dx)**2+np.array(dy)**2)**1.5/np.maximum(abs(np.array(dx)*np.array(ddy)-np.array(dy)*np.array(ddx)),1e-12)
  p=np.column_stack((LON0+np.array(xx)/KX,LAT0+np.array(yy)/KY));seg=np.linalg.norm(np.diff(np.column_stack((xx,yy)),axis=0),axis=1);d=np.r_[0,np.cumsum(seg)]
  mask=map_coordinates(land.astype(np.uint8),[(north-p[:,1])/step,(p[:,0]-west)/step],order=0,mode='nearest').astype(bool)
  at=np.column_stack(splev(u,tck));dev=np.linalg.norm(at-xy,axis=1)
  spans=[];a=None
  for i,okay in enumerate(mask):
   if not okay and a is None:a=i
   if okay and a is not None:
    b=i-1;spans.append({'from_km':round(float(d[a]),2),'to_km':round(float(d[b]),2),'sampled_length_km':round(float(d[b]-d[a]),2),'mid_lon':round(float(p[(a+b)//2,0]),5),'mid_lat':round(float(p[(a+b)//2,1]),5)});a=None
  if a is not None:
   b=len(mask)-1;spans.append({'from_km':round(float(d[a]),2),'to_km':round(float(d[b]),2),'sampled_length_km':round(float(d[b]-d[a]),2),'mid_lon':round(float(p[(a+b)//2,0]),5),'mid_lat':round(float(p[(a+b)//2,1]),5)})
  key=f'{family}_s{s}';results.append({'key':key,'length_km':round(float(d[-1]),1),'minimum_radius_km':round(float(np.min(radius)),2),'required_radius_km':round(rreq,2),'maximum_waypoint_deviation_km':round(float(np.max(dev)),1),'outside_land_mask_spans':spans,'land_mask_fraction':round(float(np.mean(mask)),4),'radius_screen_pass':bool(np.min(radius)>=rreq)})
  elev=map_coordinates(z,[(north-p[:,1])/step,(p[:,0]-west)/step],order=1,mode='nearest')
  geometries[key]={'lon':p[:,0].round(5).tolist(),'lat':p[:,1].round(5).tolist(),'distance_km':d.round(3).tolist(),'ground_m':np.where(mask,elev,-9999).round(1).tolist()}
(out/'terminal_area_curve_screen.json').write_text(json.dumps({'anchors':[{'label':'BKC metro interchange area point; not Hyperloop station site','osm_id':start['id'],'lon':start['lon'],'lat':start['lat']},{'label':'Yelahanka Junction area point; not Hyperloop station site','osm_id':end['id'],'lon':end['lon'],'lat':end['lat']}],'results':results},indent=2))
(out/'terminal_area_curve_geometries.json').write_text(json.dumps(geometries,separators=(',',':')))
for r in results:print(r)
fig,ax=plt.subplots(figsize=(9,7));ax.set_facecolor('#f8faf9')
for key,color in [('western_s0','#007f82'),('western_s200','#6daf9c'),('inland_s0','#b45937'),('inland_s200','#d79777')]:
 p=geometries[key];ax.plot(p['lon'],p['lat'],color=color,lw=2,label=key.replace('_',' '))
ax.scatter([start['lon'],end['lon']],[start['lat'],end['lat']],s=60,color='#122f39',zorder=5)
ax.annotate('BKC area anchor',(start['lon'],start['lat']),xytext=(8,10),textcoords='offset points',fontsize=9)
ax.annotate('Yelahanka area anchor',(end['lon'],end['lat']),xytext=(8,-12),textcoords='offset points',fontsize=9)
ax.set(xlabel='Longitude (°E)',ylabel='Latitude (°N)',title='Terminal-area sensitivity — geometry screen only');ax.set_aspect(1/math.cos(math.radians(16)));ax.grid(alpha=.2);ax.legend(fontsize=8);fig.tight_layout();fig.savefig(out/'terminal_area_curve_screen.png',dpi=175)
