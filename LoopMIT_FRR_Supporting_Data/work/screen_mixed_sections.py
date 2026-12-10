"""Transparent, assumption-sensitive mixed-section flags, not an engineering allocation."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/corridor_study'
P=json.loads((OUT/'vertical_profile_geometries.json').read_text())
SCENARIOS={
 'conservative':{'max_cut_m':3,'max_elevated_support_m':25,'min_tunnel_roof_cover_m':20},
 'base':{'max_cut_m':5,'max_elevated_support_m':40,'min_tunnel_roof_cover_m':10},
 'permissive':{'max_cut_m':10,'max_elevated_support_m':60,'min_tunnel_roof_cover_m':5}}
# 0=unresolved crossing/missing, 1=low-support/cut, 2=elevated, 3=covered ground, 4=profile redesign/review.
LABELS=['unresolved','surface/cut proxy','elevated proxy','covered-ground proxy','redesign/review']
COLORS=['#c6cbd0','#5b9e79','#e5b955','#816e9e','#c95350']
def classify(ground,tube,known,d,rule):
 underside=tube-2-ground;roof_cover=ground-(tube+2)
 result=np.full(len(d),4,dtype=int)
 result[(underside>=-rule['max_cut_m'])&(underside<5)]=1
 result[(underside>=5)&(underside<=rule['max_elevated_support_m'])]=2
 result[roof_cover>=rule['min_tunnel_roof_cover_m']]=3
 result[~known]=0
 result[(d>=5)&(d<=20)]=0 # explicit unresolved Mumbai approach review zone
 return result
def runs(codes,d):
 boundaries=np.r_[0,np.flatnonzero(np.diff(codes)!=0)+1,len(codes)]
 return [{'label':LABELS[int(codes[a])],'start_km':round(float(d[a]),1),'end_km':round(float(d[b-1]+1),1),'length_samples':int(b-a)} for a,b in zip(boundaries[:-1],boundaries[1:])]
results={};plot_codes={}
for curve in ['western_s0','inland_s0']:
 p=P[f'{curve}_sigma5'];d=np.array(p['distance_km']);ground=np.array(p['ground_m']);tube=np.array(p['tube_m']);known=np.array(p['known_ground'])
 classified={name:classify(ground,tube,known,d,rule) for name,rule in SCENARIOS.items()}
 base=classified['base'];stable=(classified['conservative']==base)&(classified['permissive']==base)&(base>0)&(base<4)
 all_runs=runs(base,d);major=[r for r in all_runs if r['length_samples']>=5]
 counts={LABELS[i]:int((base==i).sum()) for i in range(5)}
 results[curve]={'chainage_length_km':round(float(d[-1]),1),'assumed_outer_radius_m':2,'mumbai_review_zone_km':[5,20],'base_counts_1km_samples':counts,'total_proxy_runs':len(all_runs),'shorter_than_5km_run_samples':int(sum(r['length_samples'] for r in all_runs if r['length_samples']<5)),'stable_identical_class_in_all_3_scenarios_samples':int(stable.sum()),'stable_fraction_of_known_nonreview_samples':round(float(stable.sum()/np.sum((base>0)&known)),3),'base_runs_at_least_5km':major,'all_scenario_counts':{name:{LABELS[i]:int((x==i).sum()) for i in range(5)} for name,x in classified.items()}}
 plot_codes[curve]=base
fig,axs=plt.subplots(3,1,figsize=(12,6),height_ratios=[2.1,1,1],layout='constrained')
for j,curve in enumerate(['western_s0','inland_s0']):
 counts=results[curve]['base_counts_1km_samples'];left=0
 for i,label in enumerate(LABELS):
  n=counts[label];axs[0].barh(j,n,left=left,color=COLORS[i],height=.58);left+=n
axs[0].set_yticks([0,1],['Western','Inland']);axs[0].invert_yaxis();axs[0].set_xlabel('1 km samples, not chosen structure lengths');axs[0].set_xlim(0,1050);axs[0].grid(axis='x',alpha=.2)
for ax,curve in zip(axs[1:],['western_s0','inland_s0']):
 code=plot_codes[curve][30:121]
 ax.imshow(code[None,:],extent=[30,121,0,1],aspect='auto',cmap=ListedColormap(COLORS),vmin=0,vmax=4,interpolation='nearest')
 ax.set_yticks([]);ax.set_xlim(30,121);ax.set_title(curve.split('_')[0].title()+' Ghat approach: km 30–120',fontsize=10,loc='left');ax.grid(axis='x',alpha=.15)
axs[-1].set_xlabel('Chainage from BKC-area anchor (km)')
legend=[plt.Line2D([0],[0],color=COLORS[i],lw=8,label=LABELS[i]) for i in range(5)]
fig.legend(handles=legend,loc='lower center',bbox_to_anchor=(.5,-.09),ncol=3,fontsize=8)
fig.suptitle('Mixed-section proxy screen — no construction type selected',fontsize=14)
fig.savefig(OUT/'mixed_section_screen.png',dpi=190,bbox_inches='tight')
(OUT/'mixed_section_screen.json').write_text(json.dumps({'scenarios':SCENARIOS,'classification_definitions':'2m assumed outer radius; surface if underside-ground is between -max_cut and 5m; elevated if 5m to max support; tunnel proxy if roof cover >= min cover; otherwise redesign/review. No geology/land feasibility.','results':results},indent=2))
for name,r in results.items():print(name,r['base_counts_1km_samples'],'stable',r['stable_identical_class_in_all_3_scenarios_samples'],r['stable_fraction_of_known_nonreview_samples'],'major runs',len(r['base_runs_at_least_5km']))
