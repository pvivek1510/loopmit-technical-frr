"""Audit a downloaded secondary ESZ extract for Matheran coverage."""
from pathlib import Path
import json,hashlib
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/corridor_study'
source=ROOT/'work/data/Bharatmaps_Parivesh_Eco_Sensitive_Zones.geojsonl'
def points(obj):
 if isinstance(obj,list):
  if len(obj)==2 and all(isinstance(v,(int,float)) for v in obj):yield obj
  else:
   for item in obj:yield from points(item)
total=0;named=[];near=[]
for line in source.open():
 f=json.loads(line);total+=1;props=f.get('properties',{});name=str(props.get('Name') or props.get('Map_Name') or '')
 if 'matheran' in json.dumps(props).lower():named.append({'name':name,'properties':props})
 coords=list(points(f['geometry']['coordinates']))
 if not coords:continue
 xs=[p[0] for p in coords];ys=[p[1] for p in coords]
 if min(xs)<=73.6 and max(xs)>=72.8 and min(ys)<=19.2 and max(ys)>=18.7:
  near.append({'name':name,'bbox':[min(xs),min(ys),max(xs),max(ys)]})
result={'file':str(source),'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'feature_count':total,'matheran_name_matches':named,'nearby_bbox_candidates':near,'interpretation':'A missing Matheran feature shows this secondary extract is incomplete for the study; absence is not proof of no protected area or legal clearance.'}
(OUT/'environmental_polygon_coverage_audit.json').write_text(json.dumps(result,indent=2))
print('features',total,'Matheran',len(named),'nearby',[(r['name']) for r in near])
