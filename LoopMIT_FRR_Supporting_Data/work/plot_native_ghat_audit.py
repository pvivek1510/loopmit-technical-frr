"""Plot native DSM against 1 km and stress-test optimized Ghat profiles."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/corridor_study'
coarse={r['section']:r for r in json.loads((OUT/'mixed_ghat_feasibility.json').read_text())['results']}
fine=json.loads((OUT/'native_resolution_ghat_optimization.json').read_text())['results']
fig,axs=plt.subplots(2,1,figsize=(11,7),layout='constrained',sharex=True)
for ax,name,key in zip(axs,('western_ghat','inland_ghat'),('western_s0','inland_s0')):
 f=next(r for r in fine if r['spine']==key and r['node_spacing_km']==.1 and r['maximum_roof_cover_m']==200)
 c=coarse[name];km=np.linspace(45,75,len(f['ground_m']));g=np.asarray(f['ground_m']);y=np.interp(km,c['distance_km'],c['tube_m'])
 z=np.asarray(c['covered_ground_flags'],dtype=bool);node=np.clip(np.rint(km-45).astype(int),0,len(z)-1);mode=z[node]
 ok=np.where(mode,(y>=g-202)&(y<=g-12),(y>=g-8)&(y<=g+42))
 deep=next((r for r in fine if r['spine']==key and r['node_spacing_km']==.1 and r['maximum_roof_cover_m']==(400 if key=='western_s0' else 500) and r['ordinary_endpoints'] and r['minimum_centreline_elevation_m']==0),None)
 ax.plot(km,g,color='#596b73',lw=1.2,label='native GLO-90 DSM')
 ax.plot(km,y,color='#bf612f',lw=1.7,label='1 km profile interpolated')
 if deep and 'tube_m' in deep:ax.plot(km,deep['tube_m'],color='#357c89',lw=1.4,ls='--',label='deep-cover geometric stress case')
 ax.scatter(km[~ok],y[~ok],s=8,color='#bd2e2e',label='1 km mode envelope violation',zorder=3)
 ax.set_title(name.replace('_',' ').title());ax.set_ylabel('Elevation (m)');ax.grid(alpha=.2)
axs[-1].set_xlabel('Chainage (km)');handles,labels=axs[0].get_legend_handles_labels();fig.legend(handles,labels,loc='lower center',bbox_to_anchor=(.5,-.06),ncol=2,fontsize=8)
fig.suptitle('Native terrain invalidates coarse Ghat allocation; deep-cover lines are mathematical stress cases',fontsize=12)
fig.savefig(OUT/'native_resolution_ghat_audit.png',dpi=180,bbox_inches='tight')
