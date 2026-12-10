"""Map the Mumbai land-mask crossing from the national screening grid."""
from pathlib import Path
import json
import numpy as np
from scipy.ndimage import map_coordinates
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1];out=root/'outputs/corridor_study'
g=np.load(root/'outputs/india_terrain/india_elevation_0p01deg.npz');z=g['elevation_m'];land=g['land_mask'];west=float(g['west']);north=float(g['north']);step=float(g['cell_degrees'])
c=json.loads((out/'candidate_curve_geometries.json').read_text())
W,E,S,N=72.84,73.15,18.96,19.12
r0=int((north-N)/step);r1=int((north-S)/step);c0=int((W-west)/step);c1=int((E-west)/step)
fig,ax=plt.subplots(figsize=(9,7),facecolor='white');ax.set_facecolor('#d5e8ed')
img=np.where(land[r0:r1,c0:c1],z[r0:r1,c0:c1],np.nan)
ax.imshow(img,extent=(W,E,S,N),origin='upper',cmap='terrain',vmin=0,vmax=100,alpha=.8)
styles={'western_s0':('#084c61','Western exact'),'western_s200':('#079b87','Western modest smoothing'),'inland_s0':('#b24435','Inland exact'),'inland_s200':('#b58224','Inland modest smoothing')}
for key,(color,label) in styles.items():
 p=c[key];lon=np.array(p['lon']);lat=np.array(p['lat']);dist=np.array(p['distance_km']);sel=dist<=40
 lon,lat=lon[sel],lat[sel]
 on=map_coordinates(land.astype(np.uint8),[(north-lat)/step,(lon-west)/step],order=0,mode='nearest').astype(bool)
 ax.plot(lon,lat,color=color,lw=1.9,label=label)
 ax.scatter(lon[~on],lat[~on],s=7,color='#e33b32',zorder=5)
ax.set_xlim(W,E);ax.set_ylim(S,N);ax.set_xlabel('Longitude (°E)');ax.set_ylabel('Latitude (°N)');ax.set_title('Mumbai approach: crossings flagged by 0.01° land mask\nRed samples are outside the land mask, not a verified waterway boundary')
ax.grid(alpha=.2);ax.legend(loc='lower right',fontsize=8,framealpha=.9);fig.tight_layout();fig.savefig(out/'mumbai_landmask_crossing.png',dpi=190)
