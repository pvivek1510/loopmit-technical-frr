"""Resolution test of conditional mixed-section Ghat geometry using native GLO-90 tile."""
from pathlib import Path
import json,sys,time
import numpy as np
from scipy.optimize import milp,linprog,Bounds,LinearConstraint
from scipy.sparse import lil_matrix
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/corridor_study'
sys.path.insert(0,str(ROOT/'work/pydeps'))
V=700/3.6;G=9.81
def solve(g,step_km,time_limit=50,max_cover=200,max_support=40,ordinary_endpoints=False,minimum_centreline_elevation_m=-500,switch_penalty_km=2,forced_covered_indices=(),forced_ordinary_indices=(),relative_gap=.03):
 n=len(g);ds=step_km*1000;up=.06*G/V**2*ds**2;down=.12*G/V**2*ds**2
 # x: y at nodes, binary covered flags, binary switches.
 N=3*n-1;M=2000.;rows=[];lower=[];upper=[]
 def add(parts,low=-np.inf,high=np.inf):rows.append(parts);lower.append(low);upper.append(high)
 for i in range(n-1):add([(i+1,1),(i,-1)],-0.1*ds,0.1*ds)
 for i in range(1,n-1):add([(i-1,1),(i,-2),(i+1,1)],-down,up)
 for i,v in enumerate(g):
  add([(i,-1),(n+i,-M)],high=-(v-8))
  add([(i,1),(n+i,-M)],high=v+2+max_support)
  add([(i,1),(n+i,M)],high=v-12+M)
  add([(i,-1),(n+i,M)],high=-(v-2-max_cover)+M)
 for i in range(1,n):
  add([(n+i,1),(n+i-1,-1),(2*n+i-1,-1)],high=0)
  add([(n+i,-1),(n+i-1,1),(2*n+i-1,-1)],high=0)
 mat=lil_matrix((len(rows),N))
 for k,parts in enumerate(rows):
  for j,v in parts:mat[k,j]=v
 mat=mat.tocsr()
 c=np.zeros(N);c[n:2*n]=step_km;c[2*n:]=switch_penalty_km
 low=np.r_[np.full(n,minimum_centreline_elevation_m),np.zeros(n),np.zeros(n-1)]
 high=np.r_[np.full(n,1500.),np.ones(n),np.ones(n-1)]
 if ordinary_endpoints:high[n]=0;high[2*n-1]=0
 for i in forced_covered_indices:low[n+i]=1
 for i in forced_ordinary_indices:high[n+i]=0
 integrality=np.r_[np.zeros(n),np.ones(n),np.ones(n-1)]
 start=time.time()
 r=milp(c,integrality=integrality,bounds=Bounds(low,high),constraints=LinearConstraint(mat,lower,upper),options={'time_limit':time_limit,'mip_rel_gap':relative_gap})
 result={'status':int(r.status),'message':r.message,'runtime_s':round(time.time()-start,2),'node_spacing_km':step_km,'sample_count':n}
 if r.x is None:return result
 y=r.x[:n];z=r.x[n:2*n]>.5;grade=np.diff(y)/ds;acc=V**2*np.diff(y,2)/ds**2/G
 margin=np.where(z,np.minimum(g-12-y,y-g+2+max_cover),np.minimum(y-g+8,g+2+max_support-y))
 result.update({'covered_node_count':int(z.sum()),'covered_node_spacing_sum_km':round(float(z.sum()*step_km),2),'mode_changes':int(np.sum(np.diff(z.astype(int))!=0)),'independent_check':bool(margin.min()>-1e-6 and abs(grade).max()<=.1+1e-8 and acc.max()<=.06+1e-8 and acc.min()>=-.12-1e-8),'max_abs_grade_percent':round(float(abs(grade).max()*100),3),'max_up_g':round(float(acc.max()),4),'max_down_g':round(float(-acc.min()),4),'minimum_envelope_margin_m':round(float(margin.min()),5),'tube_m':y.tolist(),'covered_flags':z.tolist()})
 return result

def run():
 import rasterio
 curves=json.loads((OUT/'terminal_area_curve_geometries.json').read_text())
 results=[]
 with rasterio.open(ROOT/'work/data/dem/N18_00_E073_00.tif') as ds:
  for key in ('western_s0','inland_s0'):
   c=curves[key];dist=np.asarray(c['distance_km'])
   for step,max_cover,max_support,anchors,min_elev in ((.5,200,40,False,-500),(.25,200,40,False,-500),(.1,200,40,False,-500),(.5,300,40,False,-500),(.5,400,40,False,-500),(.5,500,40,False,-500),(.5,500,100,False,-500),(.1,300,40,False,-500),(.1,400,40,False,-500),(.1,400,40,True,-500),(.1,400,40,True,0),(.1,500,40,False,-500),(.1,500,40,True,-500),(.1,500,40,True,0)):
    km=np.arange(45,75+step/2,step);lon=np.interp(km,dist,c['lon']);lat=np.interp(km,dist,c['lat'])
    g=np.array([v[0] for v in ds.sample(zip(lon,lat))],dtype=float)
    result=solve(g,step,60 if step==.1 else 30,max_cover=max_cover,max_support=max_support,ordinary_endpoints=anchors,minimum_centreline_elevation_m=min_elev)
    result.update({'spine':key,'km_start':45,'km_end':75,'maximum_roof_cover_m':max_cover,'maximum_support_m':max_support,'ordinary_endpoints':anchors,'minimum_centreline_elevation_m':min_elev,'ground_m':g.tolist()})
    results.append(result);print(key,step,max_cover,max_support,anchors,min_elev,result['status'],result.get('covered_node_count'),result.get('mode_changes'),result['runtime_s'],flush=True)
    (OUT/'native_resolution_ghat_optimization.json').write_text(json.dumps({'method':'Conditional MILP using sampled native GLO-90 DSM at stated point intervals. Covered-node spacing sum is not tunnel length.','results':results},indent=2))

if __name__ == "__main__":
 run()
