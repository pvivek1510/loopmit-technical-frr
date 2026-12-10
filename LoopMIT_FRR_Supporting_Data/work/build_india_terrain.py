"""Download GLO-90 tiles intersecting India and build a 0.01-degree screening grid."""
import concurrent.futures as cf
import csv
import json
import math
import os
from pathlib import Path
import numpy as np
import rasterio
from rasterio.features import rasterize
from rasterio.transform import from_origin
from rasterio.enums import Resampling

ROOT=Path(__file__).resolve().parents[1]
DEM=ROOT/'work/data/dem'
OUT=ROOT/'outputs/india_terrain'
OUT.mkdir(parents=True,exist_ok=True)
BOUNDARY=ROOT/'work/data/boundaries/countries.geojson'
geo=json.loads(BOUNDARY.read_text())
india=next(f['geometry'] for f in geo['features'] if f['properties'].get('name')=='India')
# A 0.01 degree cell is about 1.1 km north-south; this is a national overview.
WEST,EAST,SOUTH,NORTH=67,98,6,38
P=100
width=(EAST-WEST)*P; height=(NORTH-SOUTH)*P
transform=from_origin(WEST,NORTH,1/P,1/P)
land=rasterize([(india,1)],out_shape=(height,width),transform=transform,all_touched=True).astype(bool)
tile_ids=[]
for lat in range(SOUTH,NORTH):
 for lon in range(WEST,EAST):
  r0=(NORTH-lat-1)*P; c0=(lon-WEST)*P
  if land[r0:r0+P,c0:c0+P].any():
   tile_ids.append((lat,lon))
print('India-intersecting 1-degree tiles:',len(tile_ids),flush=True)

def name(lat,lon): return f"{'N' if lat>=0 else 'S'}{abs(lat):02d}_00_{'E' if lon>=0 else 'W'}{abs(lon):03d}_00"
def process(pair):
 lat,lon=pair; ident=name(lat,lon)
 url=f'https://copernicus-dem-90m.s3.eu-central-1.amazonaws.com/Copernicus_DSM_COG_30_{ident}_DEM/Copernicus_DSM_COG_30_{ident}_DEM.tif'
 path=DEM/f'{ident}.tif'
 try:
  # COG overview/range reads avoid downloading entire ~5 MB tiles for a 1 km map.
  source=str(path) if path.exists() else '/vsicurl/'+url
  with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',CPL_VSIL_CURL_ALLOWED_EXTENSIONS='.tif',GDAL_HTTP_MAX_RETRY='2',GDAL_HTTP_TIMEOUT='30'):
   with rasterio.open(source) as ds:
    a=ds.read(1,out_shape=(P,P),resampling=Resampling.average,masked=True).filled(np.nan).astype('float32')
  return pair,a,''
 except Exception as e: return pair,None,str(e)[:150]

grid=np.full((height,width),np.nan,dtype='float32')
manifest=[]
DEM.mkdir(parents=True,exist_ok=True)
with cf.ThreadPoolExecutor(max_workers=12) as pool:
 for n,(pair,a,error) in enumerate(pool.map(process,tile_ids),1):
  lat,lon=pair; ident=name(lat,lon)
  if a is not None:
   r0=(NORTH-lat-1)*P; c0=(lon-WEST)*P
   grid[r0:r0+P,c0:c0+P]=a
  manifest.append({'tile':ident,'status':'ok' if a is not None else 'error','error':error})
  if n%25==0 or n==len(tile_ids): print(f'{n}/{len(tile_ids)} tiles, errors {sum(x["status"]=="error" for x in manifest)}',flush=True)

grid[~land]=np.nan
with (OUT/'tile_manifest.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['tile','status','error']);w.writeheader();w.writerows(manifest)
np.savez_compressed(OUT/'india_elevation_0p01deg.npz',elevation_m=grid,land_mask=land,west=WEST,east=EAST,south=SOUTH,north=NORTH,cell_degrees=1/P)
print('Finished grid; land cells:',land.sum(),'valid:',np.isfinite(grid).sum(),flush=True)
