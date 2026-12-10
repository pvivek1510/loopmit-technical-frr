"""Linear feasibility of a continuous surface/elevated tube profile on 30km sections."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/corridor_study'
P=json.loads((OUT/'vertical_profile_geometries.json').read_text())
SECTIONS=[('western_ghat','western_s0',45,75),('western_low_relief','western_s0',515,545),('inland_ghat','inland_s0',45,75),('inland_low_relief','inland_s0',315,345)]
V=700/3.6;G=9.81;DS=1000.;UP=.06*G/V**2*DS**2;DOWN=.12*G/V**2*DS**2
# Continuous tube centreline y; one slack s expands both cut and support bounds uniformly.
# Base allowable centreline: ground + 2m outer radius - 10m cut through ground, to ground + 2m + 40m max support.
rows=[];fig,axs=plt.subplots(2,2,figsize=(12,7),layout='constrained')
for ax,(name,key,a,b) in zip(axs.ravel(),SECTIONS):
 p=P[f'{key}_sigma5'];d=np.array(p['distance_km']);ground=np.array(p['ground_m']);base=np.array(p['tube_m']);sel=(d>=a)&(d<=b);dd=d[sel];g=ground[sel];h0=base[sel];n=len(dd)
 A=[];B=[]
 for i in range(n-1):
  row=np.zeros(n+1);row[i+1]=1;row[i]=-1;A.append(row);B.append(100.)
  A.append(-row);B.append(100.)
 for i in range(1,n-1):
  row=np.zeros(n+1);row[i-1]=1;row[i]=-2;row[i+1]=1;A.append(row);B.append(UP)
  A.append(-row);B.append(DOWN)
 for i in range(n):
  # upper and lower geometry envelopes with common slack
  row=np.zeros(n+1);row[i]=1;row[-1]=-1;A.append(row);B.append(g[i]+42)
  row=np.zeros(n+1);row[i]=-1;row[-1]=-1;A.append(row);B.append(-g[i]+8)
 # Fix sampled baseline terminal levels for this local section. In a full redesign these are decision variables.
 E=np.zeros((2,n+1));E[0,0]=1;E[1,n-1]=1
 c=np.zeros(n+1);c[-1]=1
 res=linprog(c,A_ub=np.array(A),b_ub=np.array(B),A_eq=E,b_eq=[h0[0],h0[-1]],bounds=[(None,None)]*n+[(0,None)],method='highs')
 if not res.success:raise RuntimeError(f'{name}: {res.message}')
 free=linprog(c,A_ub=np.array(A),b_ub=np.array(B),bounds=[(None,None)]*n+[(0,None)],method='highs')
 if not free.success:raise RuntimeError(f'{name} free endpoints: {free.message}')
 y=res.x[:n];s=res.x[-1]
 grade=np.diff(y)/DS;acc=V**2*np.diff(y,2)/DS**2/G
 row={'section':name,'from_km':a,'to_km':b,'status':'feasible_with_assumed_envelope' if s<1e-5 else 'requires_envelope_relaxation','minimum_uniform_envelope_relaxation_m':round(float(s),2),'minimum_relaxation_with_free_local_endpoints_m':round(float(free.x[-1]),2),'assumed_max_cut_m':10,'assumed_max_support_m':40,'assumed_outer_radius_m':2,'assumed_max_grade_percent':10,'assumed_max_upward_acceleration_g':.06,'assumed_max_downward_acceleration_g':.12,'max_solution_grade_percent':round(float(np.max(abs(grade))*100),2),'max_solution_upward_acceleration_g':round(float(np.max(acc)),4),'max_solution_downward_acceleration_g':round(float(-np.min(acc)),4),'fixed_local_endpoint_levels_m':[round(float(h0[0]),1),round(float(h0[-1]),1)],'solution_tube_m':y.round(2).tolist(),'ground_m':g.round(1).tolist(),'distance_km':dd.tolist()}
 rows.append(row)
 ax.plot(dd,g,color='#5e737c',label='DSM ground');ax.plot(dd,h0,color='#0b9994',ls='--',label='previous profile');ax.plot(dd,y,color='#af6237',label='feasible/least-relaxed profile');ax.fill_between(dd,g-8-s,g+42+s,color='#e3c88f',alpha=.25,label='assumed envelope');ax.set_title(f'{name.replace("_"," ").title()} | slack {s:.1f} m',fontsize=10);ax.set_xlabel('Chainage (km)');ax.set_ylabel('Elevation (m)');ax.grid(alpha=.2)
(OUT/'continuous_profile_feasibility.json').write_text(json.dumps({'reference_speed_kmh':700,'upward_second_difference_limit_m_per_1km_step':round(UP,3),'downward_second_difference_limit_m_per_1km_step':round(DOWN,3),'method':'Linear programming; minimum uniform relaxation of assumed 10m cut/40m support envelope; fixed local endpoint levels; linearized vertical acceleration at 700km/h','sections':rows},indent=2))
handles,labels=axs[0,0].get_legend_handles_labels();fig.legend(handles,labels,loc='lower center',ncol=4,bbox_to_anchor=(.5,-.06),fontsize=8);fig.suptitle('Continuous vertical-profile feasibility under assumed cut/support bounds',fontsize=13);fig.savefig(OUT/'continuous_profile_feasibility.png',dpi=180,bbox_inches='tight')
for r in rows:print(r['section'],r['status'],'slack',r['minimum_uniform_envelope_relaxation_m'],'m','grade',r['max_solution_grade_percent'],'%')
