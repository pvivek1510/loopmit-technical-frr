"""Conditional construction-envelope comparison, not structure selection."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/corridor_study'
profiles=json.loads((OUT/'vertical_profile_geometries.json').read_text())
CURVES=json.loads((OUT/'terminal_area_curve_geometries.json').read_text())
R=2.0 # assumed outer envelope radius, metres
SURFACE_MARGIN=1.0;VIADUCT_UNDERSIDE=5.0;TUNNEL_COVER=10.0
SECTIONS=[('western_ghat','western_s0',45,75),('western_low_relief','western_s0',515,545),('inland_ghat','inland_s0',45,75),('inland_low_relief','inland_s0',315,345)]
rows=[]
fig,axs=plt.subplots(2,2,figsize=(13,8),layout='constrained');axs=axs.ravel()
for ax,(label,curve,a,b) in zip(axs,SECTIONS):
 p=profiles[f'{curve}_sigma5'];d=np.array(p['distance_km']);g=np.array(p['ground_m']);t=np.array(p['tube_m']);known=np.array(p['known_ground'])
 sel=(d>=a)&(d<=b);dd=d[sel];gg=g[sel];tt=t[sel];kk=known[sel]
 assert kk.all(),f'Unknown ground within {label}'
 # Baseline tube centreline is already a smoothed, endpoint-anchored illustrative profile.
 cut=np.maximum(0,gg+R+SURFACE_MARGIN-tt)
 low_support=np.maximum(0,tt-R-gg)
 lift=max(0,float(np.max(gg+R+VIADUCT_UNDERSIDE-tt)))
 elevated=tt+lift;elev_support=elevated-R-gg
 lower=max(0,float(np.max(tt+R+TUNNEL_COVER-gg)))
 tunnel=tt-lower;cover=gg-(tunnel+R)
 # Latitude/longitude of approximate section centre from full curve geometry.
 c=CURVES[curve];di=np.array(c['distance_km']);idx=int(np.argmin(abs(di-(a+b)/2)))
 def q(x,k):return round(float(np.percentile(x,k)),1)
 rows.append({'section':label,'curve':curve,'from_km':a,'to_km':b,'centre_lon':c['lon'][idx],'centre_lat':c['lat'][idx],
  'ground_min_m':round(float(np.min(gg)),1),'ground_max_m':round(float(np.max(gg)),1),'ground_relief_m':round(float(np.ptp(gg)),1),
  'baseline_profile':'Gaussian sigma=5km, +10m offset at terminal anchors',
  'surface_conditional':{'assumed_outer_radius_m':R,'assumed_bottom_margin_m':SURFACE_MARGIN,'samples_requiring_cut':int(np.sum(cut>0)),'cut_depth_p95_m':q(cut,95),'cut_depth_max_m':round(float(np.max(cut)),1),'samples_bottom_over_1m_above_ground':int(np.sum(tt-R-gg>SURFACE_MARGIN)),'support_height_p95_m':q(low_support,95)},
  'elevated_conditional':{'assumed_min_underside_clearance_m':VIADUCT_UNDERSIDE,'whole_section_tube_lift_m':round(lift,1),'support_height_p50_m':q(elev_support,50),'support_height_p95_m':q(elev_support,95),'support_height_max_m':round(float(np.max(elev_support)),1)},
  'tunnel_conditional':{'assumed_min_roof_cover_m':TUNNEL_COVER,'whole_section_tube_lowering_m':round(lower,1),'roof_cover_p50_m':q(cover,50),'roof_cover_p95_m':q(cover,95),'roof_cover_max_m':round(float(np.max(cover)),1)}})
 rows[-1]['assumption_sensitivity']={
  'elevated_lift_range_m':[round(max(0,float(np.max(gg+radius+clear-tt))),1) for radius,clear in [(1.8,3.0),(2.5,10.0)]],
  'tunnel_lowering_range_m':[round(max(0,float(np.max(tt+radius+cover_req-gg))),1) for radius,cover_req in [(1.8,5.0),(2.5,20.0)]]
 }
 ax.plot(dd,gg,color='#62737a',lw=1.6,label='sampled DSM ground');ax.plot(dd,tt,color='#047e83',lw=1.8,label='baseline tube centreline');ax.plot(dd,elevated,color='#b17830',lw=1.4,label='all-elevated sensitivity');ax.plot(dd,tunnel,color='#8b597f',lw=1.4,label='all-tunnel sensitivity')
 ax.set_title(f'{label.replace("_"," ").title()} | ground relief {np.ptp(gg):.0f} m');ax.set_xlabel('Route chainage (km)');ax.set_ylabel('Elevation (m)');ax.grid(alpha=.2)
fig.suptitle('Four 30 km terrain sections — translated profile envelopes, not chosen structures',fontsize=14);handles,labels=axs[0].get_legend_handles_labels();fig.legend(handles,labels,loc='lower center',ncol=4,fontsize=9,bbox_to_anchor=(.5,-.075));fig.savefig(OUT/'representative_construction_envelopes.png',dpi=180,bbox_inches='tight')
(OUT/'representative_construction_envelopes.json').write_text(json.dumps({'assumptions':{'outer_tube_envelope_radius_m':R,'surface_bottom_margin_m':SURFACE_MARGIN,'elevated_min_underside_clearance_m':VIADUCT_UNDERSIDE,'tunnel_min_roof_cover_m':TUNNEL_COVER},'sections':rows},indent=2))
for x in rows:print(x['section'],'relief',x['ground_relief_m'],'surface max cut',x['surface_conditional']['cut_depth_max_m'],'elev lift',x['elevated_conditional']['whole_section_tube_lift_m'],'tunnel lower',x['tunnel_conditional']['whole_section_tube_lowering_m'])
