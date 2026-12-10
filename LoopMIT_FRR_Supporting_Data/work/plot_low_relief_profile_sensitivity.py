from pathlib import Path
import json,numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/corridor_study'
rows=json.loads((OUT/'low_relief_near_surface_profiles.json').read_text())['results']
fig,ax=plt.subplots(2,2,figsize=(12,7),layout='constrained')
for j,section in enumerate(['western_low_relief','inland_low_relief']):
 r=next(x for x in rows if x['section']==section and x['spacing_km']==.1 and x['max_cut_m']==10)
 g=np.array(r['ground_m']);y=np.array(r['tube_m']);d=np.arange(len(g))*.1
 ax[0,j].plot(d,g,color='#5b6e75',lw=1.5,label='native DSM')
 ax[0,j].plot(d,y,color='#087e83',lw=1.5,label='near-surface optimized tube centreline')
 ax[0,j].set_title(section.replace('_',' ').title());ax[0,j].set_ylabel('Elevation (m)')
 ax[1,j].plot(d,y-(g+3),color='#087e83',lw=1)
 ax[1,j].axhline(0,color='#737373',lw=.7)
 ax[1,j].fill_between(d,y-(g+3),0,where=(y-(g+3))>0,color='#b8ddd9',alpha=.7)
 ax[1,j].fill_between(d,y-(g+3),0,where=(y-(g+3))<0,color='#e6ccbc',alpha=.7)
 ax[1,j].set_ylabel('Departure from ground + 3 m (m)');ax[1,j].set_xlabel('Distance in 30 km window (km)')
 for k in range(2):ax[k,j].grid(alpha=.2)
fig.legend(*ax[0,0].get_legend_handles_labels(),loc='lower center',ncol=2,bbox_to_anchor=(.5,-.035))
fig.suptitle('Low-relief native DSM: profile near surface under assumed geometric limits',fontsize=14)
fig.savefig(OUT/'low_relief_near_surface_profiles.png',dpi=170,bbox_inches='tight')
