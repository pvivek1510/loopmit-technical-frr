"""Screen exploratory spines against published approximate MESZ extent, not legal boundary."""
from pathlib import Path
import json
import numpy as np
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/corridor_study'
routes=json.loads((OUT/'terminal_area_curve_geometries.json').read_text())
bbox={'west':73+8/60,'east':73+19/60,'south':18+54/60,'north':19+10/60}
rows=[]
for key in ('western_s0','inland_s0'):
 p=routes[key];d=np.asarray(p['distance_km']);lon=np.asarray(p['lon']);lat=np.asarray(p['lat'])
 m=(lon>=bbox['west'])&(lon<=bbox['east'])&(lat>=bbox['south'])&(lat<=bbox['north'])
 q=np.flatnonzero(m&(d>=35)&(d<=85));g=q[(d[q]>=45)&(d[q]<=75)]
 rows.append({'spine':key,'sample_spacing_km_approx':float(np.median(np.diff(d))),'bbox_overlap_near_ghat_km':[float(d[q[0]]),float(d[q[-1]])] if len(q) else None,'bbox_overlap_in_test_section_km':[float(d[g[0]]),float(d[g[-1]])] if len(g) else None,'legal_ESZ_intersection':'not_determined'})
(OUT/'matheran_bbox_screen.json').write_text(json.dumps({'source':'MoEF Tourism Master Plan for Matheran ESZ, section 1.9.2: approximate range 18°54′–19°10′ N and 73°08′–73°19′ E. Bounding-box screening only; not digitized legal boundary.','bbox_degrees':bbox,'rows':rows},indent=2))
for r in rows:print(r)
