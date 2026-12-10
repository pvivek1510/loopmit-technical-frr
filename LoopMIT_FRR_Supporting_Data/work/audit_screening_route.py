"""Audit the existing terrain-screening path; do not certify alignment feasibility."""
from pathlib import Path
import json
import numpy as np

root=Path(__file__).resolve().parents[1]
data=json.loads((root/'outputs/hyperloop_animation/study_route.json').read_text())
route=data['route']
lat=np.array([p['lat'] for p in route]);lon=np.array([p['lon'] for p in route])
x=(lon-lon[0])*111320*np.cos(np.deg2rad(lat))
y=(lat-lat[0])*111130
seg=np.hypot(np.diff(x),np.diff(y))
heading=np.unwrap(np.arctan2(np.diff(y),np.diff(x)))
turn=np.diff(heading)
radius=(seg[:-1]+seg[1:])/2/np.maximum(np.abs(turn),1e-9)
# Unbanked, conservative passenger lateral acceleration screening scenario.
speed=700/3.6
lateral=0.15*9.81
required=speed**2/lateral
fails=radius<required
out=root/'outputs/corridor_study';out.mkdir(exist_ok=True)
result={
 'route_length_km':data['routeLengthKm'],
 'sample_count':len(route),
 'assumed_reference_speed_kmh':700,
 'assumed_unbanked_lateral_acceleration_g':0.15,
 'required_radius_km':round(required/1000,2),
 'sampled_local_radius_min_km':round(float(np.min(radius))/1000,2),
 'sampled_local_radius_p05_km':round(float(np.percentile(radius,5))/1000,2),
 'sampled_interior_points_below_reference_radius':int(fails.sum()),
 'sampled_interior_points_tested':len(radius),
 'fraction_below_reference_radius':round(float(fails.mean()),4),
 'screening_profile_max_grade_percent':data['maxAbsScreeningGradePercent'],
 'status':'FAILS reference-speed radius screen; path must be redesigned',
 'caveats':['Radius estimated from 0.01-degree-derived sampled/smoothed polyline, not fitted engineering arcs','0.15g is a conservative unbanked lateral-acceleration scenario; banking needs separate design','Vertical profile is illustrative; clearance, earthworks and support heights not optimized','No land, settlements, protected areas, hydrology, geology or groundwater checks']
}
(out/'route_geometry_audit.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
