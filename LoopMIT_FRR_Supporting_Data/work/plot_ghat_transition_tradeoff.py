"""Plot the covered exposure versus mode-change tradeoff on shifted Ghat case."""
from pathlib import Path
import json,sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/corridor_study';sys.path.insert(0,str(ROOT/'work'))
from native_resolution_ghat_optimization import solve
c=json.loads((OUT/'ghat_lateral_candidate_300m.json').read_text());g=np.asarray(c['ground_m']);km=np.arange(len(g))*.1
cases=[('300 m cover ceiling; three groups',c['tube_m'],c['covered_flags']),]
r=solve(g,.1,time_limit=30,max_cover=340,max_support=40,ordinary_endpoints=True,minimum_centreline_elevation_m=0,switch_penalty_km=10,forced_covered_indices=range(195,198))
assert r['status']==0 and r['independent_check']
cases.append(('340 m cover ceiling; one group',r['tube_m'],r['covered_flags']))
fig,axs=plt.subplots(2,1,figsize=(11,7),sharex=True,layout='constrained')
for ax,(label,tube,flags) in zip(axs,cases):
 z=np.asarray(flags);y=np.asarray(tube);starts=np.flatnonzero(z & ~np.r_[False,z[:-1]]);ends=np.flatnonzero(z & ~np.r_[z[1:],False])
 ax.plot(km,g,color='#67737b',lw=1.2,label='native DSM surface');ax.plot(km,y,color='#057f84',lw=1.8,label='tube centreline')
 for a,b in zip(starts,ends):ax.axvspan(km[a]-.05,km[b]+.05,color='#9972a9',alpha=.22)
 ax.set_title(f'{label}: {int(z.sum())} flagged nodes, {int(np.sum(np.diff(z.astype(int))!=0))} changes')
 ax.set_ylabel('Elevation (m)');ax.grid(alpha=.2)
axs[-1].set_xlabel('Distance on 29.4 km shifted Ghat test (km)');axs[0].legend(loc='upper left',fontsize=8)
fig.suptitle('Fewer construction-mode transitions require deeper and more extensive covered ground',fontsize=12)
fig.savefig(OUT/'ghat_transition_tradeoff.png',dpi=180)
