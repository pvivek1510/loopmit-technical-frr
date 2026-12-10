"""Sensitivity of conditional Ghat construction-mode transitions."""
from pathlib import Path
import sys,json
import numpy as np
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/corridor_study'
sys.path.insert(0,str(ROOT/'work'))
from native_resolution_ghat_optimization import solve
candidate=json.loads((OUT/'ghat_lateral_candidate_300m.json').read_text());g=np.asarray(candidate['ground_m'])
rows=[]
for weight in (0,1,2,5,10,20):
 r=solve(g,.1,time_limit=30,max_cover=300,max_support=40,ordinary_endpoints=True,minimum_centreline_elevation_m=0,switch_penalty_km=weight)
 row={'switch_penalty_km_equivalent':weight,'status':r['status'],'message':r['message'],'independent_check':r.get('independent_check'),'covered_nodes':r.get('covered_node_count'),'mode_changes':r.get('mode_changes')}
 if r.get('covered_flags'):
  z=np.asarray(r['covered_flags']);y=np.asarray(r['tube_m']);starts=np.flatnonzero(z & ~np.r_[False,z[:-1]]);ends=np.flatnonzero(z & ~np.r_[z[1:],False])
  row['covered_groups_km']=[[round(a*.1,1),round(b*.1,1)] for a,b in zip(starts,ends)]
  row['maximum_actual_cover_m']=round(float(np.max(g[z]-y[z]-2)),1)
  row['shortest_exposed_gap_km']=round(float(np.min((starts[1:]-ends[:-1]-1)*.1)),2) if len(starts)>1 else None
 rows.append(row);print(weight,row['status'],row['covered_nodes'],row['mode_changes'],row.get('covered_groups_km'),flush=True)
forced=[]
for depth in (300,320,330,340,350):
 r=solve(g,.1,time_limit=30,max_cover=depth,max_support=40,ordinary_endpoints=True,minimum_centreline_elevation_m=0,switch_penalty_km=10,forced_covered_indices=range(195,198))
 entry={'maximum_roof_cover_m':depth,'short_gap_forced_covered':True,'status':r['status'],'message':r['message'],'covered_nodes':r.get('covered_node_count'),'mode_changes':r.get('mode_changes'),'independent_check':r.get('independent_check')}
 if r.get('covered_flags'):
  z=np.asarray(r['covered_flags']);y=np.asarray(r['tube_m']);starts=np.flatnonzero(z & ~np.r_[False,z[:-1]]);ends=np.flatnonzero(z & ~np.r_[z[1:],False]);entry['groups_km']=[[round(float(a*.1),1),round(float(b*.1),1)] for a,b in zip(starts,ends)];entry['maximum_actual_cover_m']=round(float(np.max(g[z]-y[z]-2)),1)
 forced.append(entry);print('force gap covered',depth,entry['status'],entry.get('groups_km'),flush=True)
(OUT/'ghat_mode_transition_sensitivity.json').write_text(json.dumps({'case':'Inland -6km lateral shift; native GLO-90 at 100m; 300m maximum roof cover for penalty sweep; ordinary endpoints; y>=0; objective is covered-node spacing sum plus switch_penalty_km_equivalent times mode changes. Forced-gap cases vary maximum cover.','rows':rows,'forced_gap_tests':forced},indent=2))
