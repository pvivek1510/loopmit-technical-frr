from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent/'pydeps'))
import osmium
names={'Mumbai','Pune','Panvel','Satara','Kolhapur','Belagavi','Belgaum','Hubballi','Hubli','Tumakuru','Tumkur','Bengaluru','Bangalore','Solapur','Vijayapura','Bijapur','Dharwad','Sangli'}
class H(osmium.SimpleHandler):
 def __init__(self):super().__init__();self.items=[]
 def node(self,n):
  name=n.tags.get('name')
  if name in names and n.tags.get('place') in ('city','town'):
   self.items.append({'name':name,'place':n.tags.get('place'),'lon':n.location.lon,'lat':n.location.lat,'osm_id':int(n.id)})
h=H();h.apply_file('work/data/india-latest.osm.pbf')
Path('outputs/corridor_study/osm_place_centers.json').write_text(json.dumps(h.items,indent=2))
print(json.dumps(h.items,indent=2))
