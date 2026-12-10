"""Audit national OSM railway proxy labels; no construction-class inference."""
from pathlib import Path
import gzip,json,collections,csv,hashlib
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'outputs/rail_ways_india.geojsonl.gz'
OUT=ROOT/'outputs/ml_india_audit';OUT.mkdir(exist_ok=True)
C=collections.defaultdict(lambda:[0,0.0]); bridge=collections.Counter();tunnel=collections.Counter(); cells=collections.defaultdict(set)
with gzip.open(SRC,'rt') as f:
 for line in f:
  x=json.loads(line);p=x['properties'];t=p['tags'];g=x['geometry']['coordinates'];mid=g[len(g)//2];lon,lat=mid
  b=t.get('bridge');u=t.get('tunnel');label='tunnel' if u not in (None,'no','false') else ('bridge_tagged' if b not in (None,'no','false') else 'surface_proxy')
  band='west' if lon<76 else ('central' if lon<83 else 'east')
  C[(band,label)][0]+=1;C[(band,label)][1]+=float(p['length_km']);cells[label].add((int(lat),int(lon)))
  if b:bridge[b]+=1
  if u:tunnel[u]+=1
with open(OUT/'national_label_counts.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['longitude_band','proxy_label','ways','km'])
 for (band,label),(ways,km) in sorted(C.items()):w.writerow([band,label,ways,round(km,3)])
summary={'source_pbf':'Geofabrik India OSM extract, local work/data/india-latest.osm.pbf','source_sha256':hashlib.sha256(SRC.read_bytes()).hexdigest(),'counts_by_band_label':{f'{b}:{l}':{'ways':v[0],'km':round(v[1],3)} for (b,l),v in sorted(C.items())},'one_degree_cells_by_label':{k:len(v) for k,v in cells.items()},'bridge_tag_values':bridge,'tunnel_tag_values':tunnel,'warning':'Unlabelled is not confirmed surface; bridge tag is not synonymous with viaduct; OSM completeness varies by region.'}
(OUT/'national_label_audit.json').write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2))
