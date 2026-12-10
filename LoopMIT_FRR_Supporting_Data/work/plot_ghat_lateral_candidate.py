"""Figure for the screened inland lateral Ghat candidate."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/corridor_study'
c=json.loads((OUT/'ghat_lateral_candidate_300m.json').read_text())
original=json.loads((OUT/'terminal_area_curve_geometries.json').read_text())['inland_s0']
d=np.asarray(original['distance_km']);select=(d>=45)&(d<=75)
km=np.arange(len(c['ground_m']))*.1;g=np.asarray(c['ground_m']);y=np.asarray(c['tube_m']);covered=np.asarray(c['covered_flags'])
fig,(ax,ay)=plt.subplots(1,2,figsize=(13,4.6),layout='constrained',gridspec_kw={'width_ratios':[1,1.4]})
ax.plot(np.asarray(original['lon'])[select],np.asarray(original['lat'])[select],color='#a36343',lw=2,label='original inland spine')
ax.plot(c['sampled_lon'],c['sampled_lat'],color='#087e85',lw=2,label='6 km shifted test path')
ax.set(xlabel='Longitude (°E)',ylabel='Latitude (°N)',title='Ghat test paths');ax.grid(alpha=.2);ax.legend(fontsize=8)
ay.plot(km,g,color='#596b73',lw=1.3,label='native GLO-90 surface')
ay.plot(km,y,color='#087e85',lw=1.8,label='conditional tube centreline')
starts=np.flatnonzero(covered & ~np.r_[False,covered[:-1]])
ends=np.flatnonzero(covered & ~np.r_[covered[1:],False])
for a,b in zip(starts,ends):ay.axvspan(km[a]-.05,km[b]+.05,color='#9d74aa',alpha=.22)
ay.set(xlabel='Distance along tested 30 km segment (km)',ylabel='Elevation (m)',title='300 m maximum-cover geometric stress case')
ay.grid(alpha=.2);ay.legend(fontsize=8)
fig.suptitle('Lateral shift lowers sampled relief, but covered ground remains extensive; location unverified',fontsize=12)
fig.savefig(OUT/'ghat_lateral_candidate_300m.png',dpi=180)
