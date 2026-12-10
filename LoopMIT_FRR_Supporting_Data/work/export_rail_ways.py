"""Lossless-for-study rail-way export from the Geofabrik western-zone extract."""
import gzip, json, math, sys
from pathlib import Path
sys.path.insert(0,'work/pydeps')
import osmium

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'work/data/western-zone.osm.pbf'
DEST=ROOT/'outputs/rail_ways_western_zone.geojsonl.gz'

def km(a,b):
 lat1,lon1=map(math.radians,a[::-1]); lat2,lon2=map(math.radians,b[::-1])
 h=math.sin((lat2-lat1)/2)**2+math.cos(lat1)*math.cos(lat2)*math.sin((lon2-lon1)/2)**2
 return 12742*math.asin(min(1,math.sqrt(h)))

class Export(osmium.SimpleHandler):
 def __init__(self,f):
  super().__init__();self.f=f;self.count=0;self.skipped=0
 def way(self,w):
  if w.tags.get('railway')!='rail' or w.tags.get('service') in ('yard','siding','spur','crossover'):return
  coords=[[n.lon,n.lat] for n in w.nodes if n.location.valid()]
  if len(coords)<2:self.skipped+=1;return
  tags={k:v for k,v in w.tags}
  length=sum(km(a,b) for a,b in zip(coords,coords[1:]))
  feat={'type':'Feature','id':int(w.id),'geometry':{'type':'LineString','coordinates':coords},'properties':{'osm_way_id':int(w.id),'length_km':length,'tags':tags}}
  self.f.write(json.dumps(feat,separators=(',',':'))+'\n');self.count+=1

with gzip.open(DEST,'wt',encoding='utf-8',compresslevel=6) as f:
 e=Export(f);e.apply_file(str(SOURCE),locations=True)
print('exported',e.count,'skipped_invalid_geometry',e.skipped,'destination',DEST)
