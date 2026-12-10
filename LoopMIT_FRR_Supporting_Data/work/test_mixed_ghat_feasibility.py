"""Minimum covered-ground samples needed for Ghat geometry under assumed envelopes."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.sparse import lil_matrix
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/corridor_study'
P=json.loads((OUT/'vertical_profile_geometries.json').read_text())
SECTIONS=[('western_ghat','western_s0',45,75),('inland_ghat','inland_s0',45,75)]
V=700/3.6;G=9.81;DS=1000.;UP=.06*G/V**2*DS**2;DOWN=.12*G/V**2*DS**2;M=1500.
results=[];fig,axs=plt.subplots(1,2,figsize=(12,4),layout='constrained')
for ax,(name,key,a,b) in zip(axs,SECTIONS):
 p=P[f'{key}_sigma5'];d=np.array(p['distance_km']);sel=(d>=a)&(d<=b);g=np.array(p['ground_m'])[sel];dd=d[sel];n=len(g)
 # x = [tube elevations n, tunnel flags n, mode-switch flags n-1]
 N=3*n-1;A=[];lo=[];hi=[]
 def add(coef,lower=-np.inf,upper=np.inf):A.append(coef);lo.append(lower);hi.append(upper)
 for i in range(n-1):
  row=np.zeros(N);row[i+1]=1;row[i]=-1;add(row,-100,100)
 for i in range(1,n-1):
  row=np.zeros(N);row[i-1]=1;row[i]=-2;row[i+1]=1;add(row,-DOWN,UP)
 for i in range(n):
  # Non-tunnel permitted ground+2m envelope: max 10m cut to max 40m support.
  row=np.zeros(N);row[i]=-1;row[n+i]=-M;add(row,upper=-(g[i]-8))
  row=np.zeros(N);row[i]=1;row[n+i]=-M;add(row,upper=g[i]+42)
  # Covered-ground mode: roof at least 10m below DSM; assumed max depth 200m.
  row=np.zeros(N);row[i]=1;row[n+i]=M;add(row,upper=g[i]-12+M)
  row=np.zeros(N);row[i]=-1;row[n+i]=M;add(row,upper=-(g[i]-202)+M)
 for i in range(1,n):
  row=np.zeros(N);row[n+i]=1;row[n+i-1]=-1;row[2*n+i-1]=-1;add(row,upper=0)
  row=np.zeros(N);row[n+i]=-1;row[n+i-1]=1;row[2*n+i-1]=-1;add(row,upper=0)
 mat=np.vstack(A);c=np.zeros(N);c[n:2*n]=1;c[2*n:]=2
 low=np.r_[np.full(n,-500.),np.zeros(n),np.zeros(n-1)];high=np.r_[np.full(n,1500.),np.ones(n),np.ones(n-1)]
 integrality=np.r_[np.zeros(n),np.ones(n),np.ones(n-1)]
 r=milp(c,integrality=integrality,bounds=Bounds(low,high),constraints=LinearConstraint(mat,lo,hi),options={'time_limit':30,'mip_rel_gap':.02})
 if r.x is None:results.append({'section':name,'status':'no_milp_solution','solver_message':r.message});continue
 y=r.x[:n];tunnel=(r.x[n:2*n]>.5);switch=(r.x[2*n:]>.5)
 grade=np.diff(y)/DS;acc=V**2*np.diff(y,2)/DS**2/G
 results.append({'section':name,'status':'conditional_geometric_solution' if r.status==0 else 'conditional_solution_solver_gap','solver_message':r.message,'covered_ground_samples_1km':int(tunnel.sum()),'mode_changes':int(np.sum(np.diff(tunnel.astype(int))!=0)),'switch_penalty_weight_in_sample_equivalents':2,'tube_m':y.tolist(),'ground_m':g.tolist(),'distance_km':dd.tolist(),'covered_ground_flags':tunnel.tolist(),'max_grade_percent':round(float(np.max(abs(grade))*100),2),'max_upward_acceleration_g':round(float(np.max(acc)),4),'max_downward_acceleration_g':round(float(-np.min(acc)),4),'min_tunnel_cover_m':round(float(np.min(g[tunnel]-(y[tunnel]+2))),1) if tunnel.any() else None})
 ax.plot(dd,g,color='#65777e',label='DSM ground');ax.plot(dd,y,color='#007e83',label='geometric tube profile');
 for i,flag in enumerate(tunnel):
  if flag:ax.axvspan(dd[i]-.5,dd[i]+.5,color='#876798',alpha=.2)
 ax.set_title(f'{name.replace("_"," ").title()}: {tunnel.sum()} covered samples');ax.set_xlabel('Chainage (km)');ax.set_ylabel('Elevation (m)');ax.grid(alpha=.2)
(OUT/'mixed_ghat_feasibility.json').write_text(json.dumps({'assumptions':'2m tube radius; non-tunnel max 10m cut and 40m support; covered-ground min 10m roof cover and max 200m depth; 700km/h, 10% grade, 0.06g up, 0.12g down; 1km sampling; all are conditional geometry bounds, not a tunnel design. Objective minimises covered samples plus 2 sample-equivalents per mode switch.','results':results},indent=2))
handles,labels=axs[0].get_legend_handles_labels();fig.legend(handles,labels,loc='lower center',bbox_to_anchor=(.5,-.08),ncol=2);fig.suptitle('Conditional covered-ground Ghat feasibility — geology and transitions unresolved');fig.savefig(OUT/'mixed_ghat_feasibility.png',dpi=180,bbox_inches='tight')
for x in results:print(x['section'],x['status'],x.get('covered_ground_samples_1km'),x.get('mode_changes'),x.get('solver_message'))
