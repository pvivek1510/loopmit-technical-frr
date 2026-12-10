"""L1 near-surface tube profile for two audited native-DSM corridor windows.

The L1 objective measures profile departure; it is not capital cost or earthwork volume.
"""
import argparse
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/corridor_study'
V=700/3.6;GRAV=9.81;R=2.0;MARGIN=1.0

def solve(g,step_km,max_cut,max_support):
 n=len(g);ds=step_km*1000;target=g+R+MARGIN
 up=.06*GRAV/V**2*ds**2;down=.12*GRAV/V**2*ds**2
 # x = tube height y_0...y_n-1 and absolute target-deviation t_0...t_n-1
 rows=[];rhs=[]
 def add(items,b): rows.append(items);rhs.append(float(b))
 for i in range(n-1):
  add([(i+1,1),(i,-1)],.1*ds);add([(i,-1),(i+1,1)],.1*ds)
 for i in range(1,n-1):
  add([(i-1,1),(i,-2),(i+1,1)],up)
  add([(i-1,-1),(i,2),(i+1,-1)],down)
 for i in range(n):
  add([(i,1),(n+i,-1)],target[i]);add([(i,-1),(n+i,-1)],-target[i])
 A=lil_matrix((len(rows),2*n))
 for j,items in enumerate(rows):
  for i,v in items:A[j,i]=v
 c=np.r_[np.zeros(n),np.full(n,step_km)]
 bounds=[(max(0,float(gg+R-max_cut)),float(gg+R+max_support)) for gg in g]+[(0,None)]*n
 r=linprog(c,A_ub=A.tocsr(),b_ub=rhs,bounds=bounds,method='highs')
 o={'status':int(r.status),'message':r.message,'max_cut_m':max_cut,'max_support_m':max_support,'sample_count':n,'spacing_km':step_km}
 if r.x is None:return o
 y=r.x[:n];diff=y-target;cut=np.maximum(0,g+R-y);support=np.maximum(0,y-g-R-MARGIN)
 grade=np.diff(y)/ds;acc=V**2*np.diff(y,2)/ds**2/GRAV
 assert np.all(y>=g+R-max_cut-1e-6) and np.all(y<=g+R+max_support+1e-6)
 assert np.max(np.abs(grade))<=.1+1e-7 and np.max(acc)<=.06+1e-7 and np.min(acc)>=-.12-1e-7
 o.update({'l1_departure_m_km':float(np.sum(abs(diff))*step_km),'mean_abs_departure_m':float(np.mean(abs(diff))),'p95_abs_departure_m':float(np.percentile(abs(diff),95)),'max_abs_departure_m':float(np.max(abs(diff))),'cut_proxy_max_m':float(np.max(cut)),'support_proxy_max_m':float(np.max(support)),'cut_proxy_nodes':int(np.sum(cut>1e-4)),'support_proxy_nodes':int(np.sum(support>1e-4)),'max_abs_grade_percent':float(np.max(abs(grade))*100),'max_up_g':float(np.max(acc)),'max_down_g':float(-np.min(acc)),'tube_m':y.tolist()})
 return o

def rerun(destination):
    source = json.loads((OUT / "low_relief_native_feasibility.json").read_text())["results"]
    rows=[]
    for item in source:
        if item['variant']!='ordinary_only':continue
        g=np.asarray(item['ground_m']);step=item['step_km']
        for cut,support in [(10,40),(5,20),(2,10)]:
            o=solve(g,step,cut,support);o.update(section=item['section'],ground_relief_m=item['ground_relief_m'],ground_m=g.tolist(),source_tiles=item['source_tiles']);rows.append(o)
            print(item['section'],step,cut,support,o['status'],round(o.get('mean_abs_departure_m',float('nan')),3),flush=True)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps({'method':'LP minimizes sum of absolute deviations from centreline ground+3m, under sample-grade/vertical-acceleration and ordinary-work envelopes. Profile departure and cut/support point proxies are not quantities or costs.','results':rows},indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUT / "low_relief_near_surface_profiles.json")
    rerun(parser.parse_args().output)
