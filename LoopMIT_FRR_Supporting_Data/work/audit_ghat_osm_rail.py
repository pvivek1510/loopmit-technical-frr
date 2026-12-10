"""Descriptive proximity of exploratory Ghat spines to mapped OSM rail, not ROW clearance."""
from pathlib import Path
import sys,json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
sys.path.insert(0,str(Path(__file__).resolve().parent/'pydeps'))
import osmium

ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/corridor_study'
G=json.loads((OUT/'terminal_area_curve_geometries.json').read_text())
class Rail(osmium.SimpleHandler):
 def __init__(self):super().__init__();self.lines=[]
 def way(self,w):
  if w.tags.get('railway')!='rail':return
  pts=[]
  for node in w.nodes:
   try:lon,lat=node.location.lon,node.location.lat
   except osmium.InvalidLocationError:continue
   if 73.1<lon<73.7 and 18.65<lat<19.1:pts.append((lon,lat))
  if len(pts)>1:self.lines.append({'id':int(w.id),'name':w.tags.get('name',''),'tunnel':w.tags.get('tunnel',''),'bridge':w.tags.get('bridge',''),'points':pts})
h=Rail();h.apply_file(str(ROOT/'work/data/western-zone.osm.pbf'),locations=True)
rail=np.array([p for line in h.lines for p in line['points']]);lat0=18.85
def xy(p):return np.c_[p[:,0]*111.0*np.cos(np.deg2rad(lat0)),p[:,1]*111.0]
railxy=xy(rail)
rows=[]
for key in ('western_s0','inland_s0'):
 p=G[key];d=np.asarray(p['distance_km']);lo=np.asarray(p['lon']);la=np.asarray(p['lat'])
 for km in [45,55,57,60,64,68,75]:
  i=int(np.argmin(abs(d-km)));q=xy(np.array([[lo[i],la[i]]]))[0]
  distances=np.linalg.norm(railxy-q,axis=1)
  rows.append({'spine':key,'chainage_km':km,'lon':round(float(lo[i]),5),'lat':round(float(la[i]),5),'nearest_mapped_rail_node_km':round(float(distances.min()),2)})
(OUT/'ghat_osm_rail_proximity.json').write_text(json.dumps({'source':'Local Geofabrik western-zone OSM PBF; railway=rail ways only; node-based approximate distances; OSM mapping is incomplete and not official right of way.','rail_ways_in_bbox':len(h.lines),'rail_nodes_in_bbox':len(rail),'rows':rows},indent=2))
fig,ax=plt.subplots(figsize=(9,6),layout='constrained')
for j,line in enumerate(h.lines):
 a=np.array(line['points']);ax.plot(a[:,0],a[:,1],color='#606a73',lw=.8,alpha=.6,label='OSM mapped rail' if j==0 else None)
for key,color in [('western_s0','#007f84'),('inland_s0','#b05e39')]:
 p=G[key];d=np.asarray(p['distance_km']);sel=(d>=45)&(d<=75)
 ax.plot(np.asarray(p['lon'])[sel],np.asarray(p['lat'])[sel],lw=2.4,color=color,label=key.replace('_s0',' search spine'))
for r in rows:
 if r['chainage_km'] in [45,60,75]:ax.annotate(str(r['chainage_km']), (r['lon'],r['lat']),fontsize=7,xytext=(3,3),textcoords='offset points')
ax.set(xlim=(73.2,73.55),ylim=(18.74,18.97),xlabel='Longitude (°E)',ylabel='Latitude (°N)',title='Exploratory Ghat spines and mapped rail — no ROW or environmental clearance')
ax.grid(alpha=.2);ax.legend(loc='lower left');fig.savefig(OUT/'ghat_osm_rail_proximity.png',dpi=180)
for r in rows:print(r)
