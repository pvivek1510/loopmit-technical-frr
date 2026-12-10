"""DEM-derived vertical-profile sensitivity, not a buildable tube design."""
from pathlib import Path
import json,math
import numpy as np
from scipy.ndimage import gaussian_filter1d
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/corridor_study'
curves=json.loads((OUT/'terminal_area_curve_geometries.json').read_text())
V=700/3.6;G=9.81;MAX_GRADE=.10;UP=.06*G;DOWN=.12*G
results=[];profiles={}
for key,c in curves.items():
 d0=np.array(c['distance_km']);h0=np.array(c['ground_m']);
 d=np.arange(0,d0[-1]+.001,1.0)
 valid=h0>-9000
 h=np.interp(d,d0[valid],h0[valid])
 # Exclude coastal/coarse-mask samples from clearance summaries.
 known=np.interp(d,d0,valid.astype(float))>.99
 for sigma in [5,10,20,40,80]:
  base=gaussian_filter1d(h,sigma,mode='nearest')
  for offset in [10,25]:
   tube=base+offset
   # Explicit terminal scenario: tube centreline is offset metres above sampled ground at both anchors.
   correction=np.linspace((h[0]+offset)-tube[0],(h[-1]+offset)-tube[-1],len(d))
   tube=tube+correction
   grade=np.gradient(tube,d*1000)
   curvature=np.gradient(grade,d*1000)/(1+grade**2)**1.5
   acc=V*V*curvature
   clearance=tube-h
   above25=(clearance>25)&known;below5=(clearance< -5)&known
   row={'curve':key,'smoothing_sigma_km':sigma,'vertical_offset_m':offset,'length_km':round(float(d0[-1]),1),'max_abs_grade_percent':round(float(np.max(abs(grade))*100),3),'max_upward_acceleration_g':round(float(np.max(acc))/G,4),'max_downward_acceleration_g':round(float(-np.min(acc))/G,4),'grade_within_10pct':bool(np.max(abs(grade))<=MAX_GRADE),'upward_acceleration_within_0p06g':bool(np.max(acc)<=UP),'downward_acceleration_within_0p12g':bool(-np.min(acc)<=DOWN),'known_ground_fraction':round(float(np.mean(known)),4),'clearance_p05_m':round(float(np.percentile(clearance[known],5)),1),'clearance_p50_m':round(float(np.percentile(clearance[known],50)),1),'clearance_p95_m':round(float(np.percentile(clearance[known],95)),1),'samples_over_25m_above_ground':int(np.sum(above25)),'samples_over_5m_below_ground':int(np.sum(below5))}
   results.append(row)
   if offset==10:profiles[f'{key}_sigma{sigma}']={'distance_km':d.round(1).tolist(),'ground_m':h.round(1).tolist(),'tube_m':tube.round(1).tolist(),'known_ground':known.tolist()}
(OUT/'vertical_profile_screen.json').write_text(json.dumps({'reference_speed_kmh':700,'reference_max_grade_percent':10,'reference_max_upward_acceleration_g':.06,'reference_max_downward_acceleration_g':.12,'method':'Gaussian-smoothed 1 km sampled DEM ground + assumed offset; sensitivity only','results':results},indent=2))
(OUT/'vertical_profile_geometries.json').write_text(json.dumps(profiles,separators=(',',':')))
for r in results:
 if r['vertical_offset_m']==10:print(r['curve'],r['smoothing_sigma_km'],'km',r['max_abs_grade_percent'],'%',r['max_upward_acceleration_g'],'g',r['max_downward_acceleration_g'],'g','pass',r['grade_within_10pct'] and r['upward_acceleration_within_0p06g'] and r['downward_acceleration_within_0p12g'])
fig,axs=plt.subplots(2,1,figsize=(13,7),sharex=False,layout='constrained')
for ax,key in zip(axs,['western_s0','inland_s0']):
 p=profiles[f'{key}_sigma20'];ax.plot(p['distance_km'],p['ground_m'],color='#667b80',lw=.8,label='sampled DSM ground');
 for sigma,color in [(5,'#a06b3f'),(20,'#008b89'),(40,'#345b9b')]:ax.plot(profiles[f'{key}_sigma{sigma}']['distance_km'],profiles[f'{key}_sigma{sigma}']['tube_m'],color=color,lw=1.5,label=f'profile σ={sigma} km +10 m')
 ax.set_title(key.replace('_',' ').title());ax.set_ylabel('Elevation above sea level (m)');ax.grid(alpha=.2);ax.legend(ncol=2,fontsize=8)
axs[-1].set_xlabel('Distance along exploratory curve (km)');fig.suptitle('Vertical-profile sensitivity — DEM smoothing is not structural design',fontsize=14);fig.savefig(OUT/'vertical_profile_screen.png',dpi=180)
