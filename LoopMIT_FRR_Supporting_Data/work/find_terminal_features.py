"""Extract mapped rail terminal nodes in the two metro search areas from local OSM PBF."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent/'pydeps'))
import osmium
out=Path('outputs/corridor_study/terminal_osm_features.json')
class H(osmium.SimpleHandler):
 def __init__(self):super().__init__();self.items=[]
 def node(self,n):
  lon=n.location.lon;lat=n.location.lat
  if not ((72.8<lon<73.05 and 18.95<lat<19.12) or (77.48<lon<77.65 and 12.98<lat<13.13)):return
  name=(n.tags.get('name') or '')
  if ('Yelahanka' in name or 'Bandra Kurla' in name or 'BKC' in name) and (n.tags.get('railway') or n.tags.get('public_transport') or n.tags.get('place')):
   self.items.append({'id':int(n.id),'name':name,'lon':lon,'lat':lat,'tags':{k:v for k,v in n.tags}})
h=H();h.apply_file('work/data/india-latest.osm.pbf');out.write_text(json.dumps(h.items,indent=2));print(json.dumps(h.items,indent=2))
