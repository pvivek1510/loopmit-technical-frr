"""Sensitivity of the conditional 1 km Ghat mixed-profile geometry."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'outputs/corridor_study'
P=json.loads((OUT/'vertical_profile_geometries.json').read_text())
V=700/3.6; G=9.81; DS=1000.; UP=.06*G/V**2*DS**2; DOWN=.12*G/V**2*DS**2
SCENARIOS=[
 ('base',10,40,10,200,2),
 ('tighter_ordinary_works',5,25,10,200,2),
 ('wider_ordinary_works',20,60,10,200,2),
 ('shallower_covered_ground',10,40,10,100,2),
 ('intermediate_covered_ground',10,40,10,150,2),
 ('deeper_covered_ground',10,40,10,250,2),
 ('greater_minimum_cover',10,40,20,200,2),
]
def solve(ground,cut,support,min_cover,max_cover,switch_weight):
 n=len(ground);N=3*n-1; M=2000.; A=[];lower=[];upper=[]
 def add(items,low=-np.inf,high=np.inf):
  row=np.zeros(N)
  for j,v in items:row[j]=v
  A.append(row);lower.append(low);upper.append(high)
 for i in range(n-1):add([(i+1,1),(i,-1)],-100,100)
 for i in range(1,n-1):add([(i-1,1),(i,-2),(i+1,1)],-DOWN,UP)
 for i,g in enumerate(ground):
  add([(i,-1),(n+i,-M)],high=-(g+2-cut))
  add([(i,1),(n+i,-M)],high=g+2+support)
  add([(i,1),(n+i,M)],high=g-2-min_cover+M)
  add([(i,-1),(n+i,M)],high=-(g-2-max_cover)+M)
 for i in range(1,n):
  add([(n+i,1),(n+i-1,-1),(2*n+i-1,-1)],high=0)
  add([(n+i,-1),(n+i-1,1),(2*n+i-1,-1)],high=0)
 c=np.zeros(N);c[n:2*n]=1;c[2*n:]=switch_weight
 lo=np.r_[np.full(n,-500.),np.zeros(n),np.zeros(n-1)]
 hi=np.r_[np.full(n,1500.),np.ones(n),np.ones(n-1)]
 ints=np.r_[np.zeros(n),np.ones(n),np.ones(n-1)]
 r=milp(c,integrality=ints,bounds=Bounds(lo,hi),constraints=LinearConstraint(np.vstack(A),lower,upper),options={'time_limit':45,'mip_rel_gap':.03})
 if r.x is None:return {'status':'proven_infeasible' if r.status==2 else 'no_solution_found','solver_message':r.message}
 y=r.x[:n];z=r.x[n:2*n]>.5
 margin=np.where(z,np.minimum(ground-2-min_cover-y,y-(ground-2-max_cover)),np.minimum(y-(ground+2-cut),ground+2+support-y))
 grade=np.diff(y)/DS;acc=V**2*np.diff(y,2)/DS**2/G
 valid=bool(margin.min()>-1e-6 and abs(grade).max()<=.1+1e-8 and acc.max()<=.06+1e-8 and acc.min()>=-.12-1e-8)
 return {'status':'optimal' if r.status==0 else 'feasible_time_or_gap_limit','solver_message':r.message,'independent_constraint_check':valid,'covered_nodes':int(z.sum()),'mode_changes':int(np.sum(np.diff(z.astype(int))!=0)),'flagged_chainage_km':[int(45+i) for i in np.flatnonzero(z)],'objective_value':float(r.fun),'maximum_grade_percent':float(abs(grade).max()*100),'minimum_margin_m':float(margin.min())}

rows=[]
for name,key in [('western_ghat','western_s0'),('inland_ghat','inland_s0')]:
 p=P[f'{key}_sigma5'];d=np.array(p['distance_km']);g=np.array(p['ground_m'])[(d>=45)&(d<=75)]
 for scenario,cut,support,min_cover,max_cover,weight in SCENARIOS:
  result=solve(g,cut,support,min_cover,max_cover,weight)
  row={'section':name,'scenario':scenario,'max_cut_m':cut,'max_support_m':support,'minimum_roof_cover_m':min_cover,'maximum_roof_cover_m':max_cover,'mode_change_penalty_node_equivalents':weight,**result}
  rows.append(row);print(name,scenario,result['status'],result.get('covered_nodes'),result.get('mode_changes'),flush=True)
(OUT/'mixed_ghat_sensitivity.json').write_text(json.dumps({'method':'Conditional 1 km node MILP; minimizes covered nodes plus weighted mode changes. Not a construction length/cost optimum.','rows':rows},indent=2))
