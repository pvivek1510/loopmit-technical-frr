"""Reproducible screening route and presentation terrain from the national DEM grid."""
from pathlib import Path
import json,heapq,math
import numpy as np
from scipy.ndimage import gaussian_filter1d

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'outputs/hyperloop_animation'
OUT.mkdir(parents=True,exist_ok=True)
d=np.load(ROOT/'outputs/india_terrain/india_elevation_0p01deg.npz')
z=d['elevation_m'];land=d['land_mask'];west=float(d['west']);north=float(d['north']);step=float(d['cell_degrees'])
relief=np.load(ROOT/'outputs/india_terrain/india_elevation_0p01deg.npz')['elevation_m']
# AAI aerodrome reference points, used only as city gateway anchors.
START=(72+51/60+57.5/3600,19+5/60+29.6/3600)
END=(77+42/60+20/3600,13+11/60+56/3600)
def rc(pt):return (round((north-pt[1])/step),round((pt[0]-west)/step))
def ll(p):return [west+(p[1]+.5)*step,north-(p[0]+.5)*step]
start,end=rc(START),rc(END)
rmin,rmax=round((north-20)/step),round((north-12.5)/step)
cmin,cmax=round((72.5-west)/step),round((78.3-west)/step)
R,C=rmax-rmin,cmax-cmin
zz=z[rmin:rmax,cmin:cmax];mask=land[rmin:rmax,cmin:cmax]&np.isfinite(zz)
s=(start[0]-rmin,start[1]-cmin);t=(end[0]-rmin,end[1]-cmin)
neighbors=[(-1,0),(1,0),(0,-1),(0,1),(-1,-1),(-1,1),(1,-1),(1,1)]
dist=np.full((R,C),np.inf,dtype='float64');prev=np.full((R,C),-1,dtype='int32');dist[s]=0
q=[(0,s[0],s[1])]
def heur(r,c):return math.hypot((r-t[0])*1.11,(c-t[1])*1.06)
while q:
 score,r,c=heapq.heappop(q)
 if (r,c)==t:break
 if score>dist[r,c]+heur(r,c)+1e-8:continue
 for dr,dc in neighbors:
  nr,nc=r+dr,c+dc
  if not (0<=nr<R and 0<=nc<C and mask[nr,nc]):continue
  km=math.hypot(dr*1.111,dc*1.113*math.cos(math.radians(north-(r+rmin)*step)))
  rise=abs(float(zz[nr,nc]-zz[r,c]))
  grade=rise/(km*1000)
  # Screening objective: travel distance plus terrain-change penalty.
  cost=km*(1+2.0*min(grade,1)+0.00015*rise)
  nd=dist[r,c]+cost
  if nd<dist[nr,nc]:dist[nr,nc]=nd;prev[nr,nc]=r*C+c;heapq.heappush(q,(nd+heur(nr,nc),nr,nc))
path=[];p=t
while p!=s:
 path.append(p);v=int(prev[p]);
 if v<0:raise RuntimeError('No land route found')
 p=(v//C,v%C)
path.append(s);path=path[::-1]
points=np.array([ll((r+rmin,c+cmin)) for r,c in path]);ground=np.array([float(zz[r,c]) for r,c in path])
# Smooth only the viewing polyline; engineering curvature is not claimed for this screening route.
smooth=np.column_stack([gaussian_filter1d(points[:,0],4),gaussian_filter1d(points[:,1],4)])
smooth[0]=points[0];smooth[-1]=points[-1]
dx=np.diff(smooth[:,0])*111.32*np.cos(np.deg2rad(smooth[:-1,1]));dy=np.diff(smooth[:,1])*111.13
chain=np.r_[0,np.cumsum(np.hypot(dx,dy))]
tube=gaussian_filter1d(ground,8)+15
grade=np.gradient(tube,chain*1000)
route=[{'lon':round(float(a),5),'lat':round(float(b),5),'distanceKm':round(float(k),2),'groundM':round(float(g),1),'screeningTubeM':round(float(h),1),'gradePercent':round(float(100*u),2)} for (a,b),k,g,h,u in zip(smooth,chain,ground,tube,grade)]
# Actual 1 km national DEM, lightly subsampled for a browser-friendly 3-D mesh.
stride=3;grid=z[rmin:rmax:stride,cmin:cmax:stride]
terrain={'west':west+cmin*step,'north':north-rmin*step,'stepDegrees':step*stride,'rows':int(grid.shape[0]),'cols':int(grid.shape[1]),'elevationM':np.nan_to_num(grid,nan=0).round(1).tolist()}
result={'title':'Geospatial Terrain Analysis and Hyperloop Construction Planning in India','status':'Screening study route, not a surveyed alignment or selected station site','endpointReferences':[{'name':'Mumbai gateway','source':'AAI VABB aerodrome reference point','lon':START[0],'lat':START[1]},{'name':'Bengaluru gateway','source':'AAI VOBL aerodrome reference point','lon':END[0],'lat':END[1]}],'routeMethod':'A* on 0.01 degree Copernicus terrain grid, distance plus terrain-change penalty; smoothed for viewing','routeLengthKm':round(float(chain[-1]),1),'maxAbsScreeningGradePercent':round(float(np.nanmax(abs(grade))*100),2),'route':route,'terrain':terrain,'referenceScenario':{'speedKmh':700,'tubeInternalDiameterM':3.5,'maximumGradientPercent':10,'source':'Hardt Hyperloop published product specifications; reference scenario only'},'limitations':['National grid about 1 km; detailed survey required','Geology, groundwater, land and protected areas not included','Viewer path smoothing is not a certified curvature design','Screening tube profile is illustrative until full structural optimisation']}
(OUT/'study_route.json').write_text(json.dumps(result,separators=(',',':')))
print('route points',len(route),'length km',result['routeLengthKm'],'grade %',result['maxAbsScreeningGradePercent'],'terrain mesh',grid.shape)
