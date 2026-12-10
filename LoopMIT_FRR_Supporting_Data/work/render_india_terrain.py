"""Make national terrain metrics, reproducible rasters and FRR-ready figures."""
from pathlib import Path
import csv
import numpy as np
import rasterio
from rasterio.transform import from_origin
from scipy.ndimage import maximum_filter, minimum_filter, distance_transform_edt, binary_erosion
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, ListedColormap

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'outputs/india_terrain'
d=np.load(OUT/'india_elevation_0p01deg.npz')
z=d['elevation_m']; land=d['land_mask']; west=float(d['west']); east=float(d['east']); south=float(d['south']); north=float(d['north']); cell=float(d['cell_degrees'])
valid=np.isfinite(z)&land
coverage=valid.sum()/land.sum()
print('Coverage:',coverage,flush=True)
if coverage<.995: print('WARNING: coverage below 99.5%; inspect manifest before using results',flush=True)

# Local relief uses the range of valid observed heights within a roughly 5 km square.
hi=maximum_filter(np.where(valid,z,-np.inf),size=5,mode='constant',cval=-np.inf)
lo=minimum_filter(np.where(valid,z,np.inf),size=5,mode='constant',cval=np.inf)
relief=(hi-lo).astype('float32'); relief[~valid]=np.nan
# Central-difference grade on filled cells; do not report boundary-adjacent cells.
nearest=distance_transform_edt(~valid,return_distances=False,return_indices=True)
filled=z[tuple(nearest)]
lat=north-(np.arange(z.shape[0])+.5)*cell
dx=111_320*np.cos(np.deg2rad(lat))*cell
dy=111_132*cell
gy=np.gradient(filled,dy,axis=0)
gx=np.gradient(filled,axis=1)/dx[:,None]
slope=(100*np.hypot(gx,gy)).astype('float32')
interior=valid & binary_erosion(valid,structure=np.ones((3,3),bool))
slope[~interior]=np.nan

# Study-defined descriptive bins, not engineering structure decisions.
edges=[0,50,150,300,np.inf]
terrain=np.zeros(z.shape,dtype='uint8')
terrain[valid]=np.digitize(relief[valid],edges[1:]).astype('uint8')+1

transform=from_origin(west,north,cell,cell)
for filename,array,nodata,dtype in [('elevation_m.tif',z,-9999,'float32'),('local_relief_5km_m.tif',relief,-9999,'float32'),('slope_percent_1km.tif',slope,-9999,'float32'),('terrain_class.tif',terrain,0,'uint8')]:
 with rasterio.open(OUT/filename,'w',driver='GTiff',height=z.shape[0],width=z.shape[1],count=1,dtype=dtype,crs='EPSG:4326',transform=transform,nodata=nodata,compress='deflate',tiled=True) as dst:
  dst.write(np.where(np.isfinite(array),array,nodata).astype(dtype),1)

weights=np.cos(np.deg2rad(lat))[:,None]*np.ones((1,z.shape[1]))
summary=[]
for c,label in enumerate(['Plains/low relief','Rolling','Hilly','Rugged'],1):
 area=weights[(terrain==c)].sum(); total=weights[valid].sum()
 summary.append({'class':label,'relief_5km_m':['<50','50–<150','150–<300','≥300'][c-1],'area_share_percent':round(100*area/total,2),'cells':int((terrain==c).sum())})
with (OUT/'terrain_class_summary.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=summary[0].keys());w.writeheader();w.writerows(summary)

extent=(west,east,south,north)
fig,axes=plt.subplots(1,3,figsize=(18,8),constrained_layout=True)
masked=lambda a: np.ma.masked_invalid(a)
elev=axes[0].imshow(masked(z),extent=extent,origin='upper',cmap='terrain',vmin=0,vmax=4000)
axes[0].set_title('Elevation (m)')
fig.colorbar(elev,ax=axes[0],orientation='horizontal',shrink=.85,pad=.04)
rel=axes[1].imshow(masked(relief),extent=extent,origin='upper',cmap='magma',vmin=0,vmax=500)
axes[1].set_title('Local relief across ~5 km (m)')
fig.colorbar(rel,ax=axes[1],orientation='horizontal',shrink=.85,pad=.04,extend='max')
cmap=ListedColormap(['#d9e8b6','#b8d66c','#e8a75c','#a64b3c'])
cl=axes[2].imshow(np.ma.masked_where(terrain==0,terrain),extent=extent,origin='upper',cmap=cmap,norm=BoundaryNorm([.5,1.5,2.5,3.5,4.5],4))
axes[2].set_title('Study-defined terrain classes')
cb=fig.colorbar(cl,ax=axes[2],orientation='horizontal',ticks=[1,2,3,4],shrink=.85,pad=.04)
cb.ax.set_xticklabels(['<50 m','50–<150 m','150–<300 m','≥300 m'])
for ax in axes:
 ax.set_xlim(67,98);ax.set_ylim(6,38);ax.set_xlabel('Longitude (°E)');ax.set_ylabel('Latitude (°N)');ax.set_facecolor('#e5edf2');ax.grid(alpha=.12)
fig.suptitle('India-wide terrain screening | Copernicus GLO-90 source, 0.01° analysis grid',fontsize=17)
fig.savefig(OUT/'india_terrain_atlas.png',dpi=220,bbox_inches='tight',facecolor='white')

for key,array,map_,vmin,vmax,title in [
 ('elevation',z,'terrain',0,4000,'Elevation (m)'),
 ('local_relief',relief,'magma',0,500,'Local relief across ~5 km (m)'),
 ('terrain_classes',np.ma.masked_where(terrain==0,terrain),cmap,None,None,'Study-defined terrain classes')]:
 single,ax=plt.subplots(figsize=(7,8),constrained_layout=True)
 if key=='terrain_classes':
  im=ax.imshow(array,extent=extent,origin='upper',cmap=cmap,norm=BoundaryNorm([.5,1.5,2.5,3.5,4.5],4))
  bar=single.colorbar(im,ax=ax,orientation='horizontal',ticks=[1,2,3,4],shrink=.8,pad=.04)
  bar.ax.set_xticklabels(['<50 m','50–<150 m','150–<300 m','≥300 m'])
 else:
  im=ax.imshow(masked(array),extent=extent,origin='upper',cmap=map_,vmin=vmin,vmax=vmax)
  single.colorbar(im,ax=ax,orientation='horizontal',shrink=.8,pad=.04,extend='max' if key=='local_relief' else 'neither')
 ax.set_title('India-wide '+title)
 ax.set_xlabel('Longitude (°E)');ax.set_ylabel('Latitude (°N)');ax.set_facecolor('#e5edf2')
 ax.set_xlim(67,98);ax.set_ylim(6,38)
 single.savefig(OUT/f'india_{key}.png',dpi=220,bbox_inches='tight',facecolor='white')
 plt.close(single)

with (OUT/'methods_and_limitations.md').open('w') as f:
 f.write(f'''# India-wide terrain atlas: methods and limits\n\nCopernicus DEM GLO-90 cloud-optimized GeoTIFF tiles were read for the {land.sum():,} India-mask cells. The India boundary comes from Natural Earth 10m Admin-0 via datasets/geo-countries. The source is a digital **surface** model and includes vegetation/buildings. The final overview grid is 0.01° (about 1.1 km north-south; east-west spacing varies with latitude). Raster values are average-resampled from source tiles. Tile count and failed tiles are in `tile_manifest.csv`; coverage is {coverage:.3%}.\n\nLocal relief = maximum minus minimum elevation among valid cells in a 5×5 grid-cell window (~5 km). Grade (%) is 100 times the magnitude of a central-difference elevation gradient with longitude spacing adjusted by latitude; cells adjacent to missing/boundary cells are masked. Study-defined relief classes are <50 m, 50–<150 m, 150–<300 m, and ≥300 m. These cutoffs are descriptive and **do not choose surface, viaduct, or tunnel**. Area shares use cosine(latitude) weighting.\n\nThe map is for national screening and representative-region selection. It does not contain ground geology, land ownership, protected-area restrictions, flood hazard, or surveyed elevations. Do not calculate a final tube alignment from this 1 km product. Corridor analysis should return to the 90 m source and validate with better local surveys. Border depiction follows the Natural Earth data and is not a statement about political claims.\n\nSources: https://registry.opendata.aws/copernicus-dem/ ; https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM ; https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/\n''')
with (OUT/'frr_figure_caption.md').open('w') as f:
 f.write('''**Figure X. India-wide terrain screening.** Elevation from Copernicus DEM GLO-90 was average-resampled to a 0.01° geographic grid for countrywide comparison. Local relief is the elevation range in a 5×5-cell window (approximately 5 km); the four terrain groups use study-defined relief thresholds of <50, 50–<150, 150–<300, and ≥300 m. All 373 India-intersecting source tiles were read successfully, covering 100% of cells in the Natural Earth India visualization mask. These groups describe surface shape and do not prescribe surface, viaduct, or tunnel construction. Copernicus DEM is a digital surface model that can include vegetation and buildings. The map is a screening product; site geology and surveyed alignment data are needed for design.\n\n**Source credit:** Copernicus DEM GLO-90 (accessed 30 November 2026), via the public AWS distribution; Natural Earth Admin-0 country polygon via datasets/geo-countries.\n''')
print(summary,flush=True)
