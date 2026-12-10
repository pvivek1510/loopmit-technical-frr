from pathlib import Path
import gzip,json,math
import numpy as np,pandas as pd
import rasterio
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report,confusion_matrix,balanced_accuracy_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression

ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'outputs/ml_pilot'; OUT.mkdir(parents=True,exist_ok=True)
src=ROOT/'outputs/rail_ways_western_zone.geojsonl.gz'
rasters={k:rasterio.open(ROOT/'outputs/india_terrain'/f) for k,f in [('elevation','elevation_m.tif'),('relief','local_relief_5km_m.tif'),('slope','slope_percent_1km.tif')]}
def hav(a,b):
 p=math.pi/180; h=math.sin((b[1]-a[1])*p/2)**2+math.cos(a[1]*p)*math.cos(b[1]*p)*math.sin((b[0]-a[0])*p/2)**2; return 12742*math.asin(min(1,math.sqrt(h)))
def bearing(a,b):
 p=math.pi/180;return math.atan2(math.sin((b[0]-a[0])*p)*math.cos(b[1]*p),math.cos(a[1]*p)*math.sin(b[1]*p)-math.sin(a[1]*p)*math.cos(b[1]*p)*math.cos((b[0]-a[0])*p))
def features(c):
 mid=c[len(c)//2]; v={}
 for n,ds in rasters.items():
  q=[float(x[0]) for x in ds.sample([mid,c[0],c[-1]])]; v[n+'_mid']=q[0];v[n+'_start']=q[1];v[n+'_end']=q[2]
 v['elev_change_abs']=abs(v['elevation_end']-v['elevation_start']);v['length_km']=sum(hav(a,b) for a,b in zip(c,c[1:]));v['mean_grade_abs']=v['elev_change_abs']/max(v['length_km']*1000,1)*100;v['bearing_change_abs']=abs((bearing(c[0],mid)-bearing(mid,c[-1])+math.pi)%(2*math.pi)-math.pi);v['lat']=mid[1];v['lon']=mid[0];return v
rows=[]
with gzip.open(src,'rt') as f:
 for line in f:
  x=json.loads(line);t=x['properties']['tags']; label='tunnel' if t.get('tunnel') not in (None,'no','false') else ('bridge_tagged' if t.get('bridge') not in (None,'no','false') else 'surface_proxy'); d=features(x['geometry']['coordinates']);d.update(osm_way_id=x['properties']['osm_way_id'],label=label,bridge_value=t.get('bridge',''),tunnel_value=t.get('tunnel',''));rows.append(d)
df=pd.DataFrame(rows);df.to_csv(OUT/'feature_table.csv',index=False)
audit=df.groupby('label').agg(ways=('label','size'),length_km=('length_km','sum')).reset_index();audit.to_csv(OUT/'label_audit.csv',index=False)
features_used=['elevation_mid','relief_mid','slope_mid','elev_change_abs','mean_grade_abs','bearing_change_abs','length_km'];X=df[features_used].replace([np.inf,-np.inf],np.nan).fillna(df[features_used].median());y=df.label
df['holdout']=pd.cut(df.lon,bins=[-np.inf,73.5,76.5,np.inf],labels=['west','central','east']);train=df.holdout!='central';test=df.holdout=='central';labels=sorted(y.unique())
def rule(r):
 if r.slope_mid>12 or r.relief_mid>300:return 'tunnel'
 if r.elevation_mid>500 and r.relief_mid<150:return 'bridge_tagged'
 return 'surface_proxy'
preds={'terrain_rules':df.loc[test].apply(rule,axis=1)}
models={'logistic_regression':make_pipeline(StandardScaler(),LogisticRegression(max_iter=2000,class_weight='balanced')),'random_forest':RandomForestClassifier(n_estimators=300,class_weight='balanced',random_state=42,min_samples_leaf=3,n_jobs=-1)}
for name,m in models.items():
 m.fit(X.loc[train],y.loc[train]);preds[name]=pd.Series(m.predict(X.loc[test]),index=df.index[test])
 if name=='random_forest': pd.DataFrame({'feature':features_used,'importance':m.feature_importances_}).sort_values('importance',ascending=False).to_csv(OUT/'random_forest_feature_importance.csv',index=False)
out=[]
for name,pred in preds.items():
 rep=classification_report(y.loc[test],pred,labels=labels,output_dict=True,zero_division=0);cm=confusion_matrix(y.loc[test],pred,labels=labels);pd.DataFrame(cm,index=labels,columns=labels).to_csv(OUT/f'confusion_{name}.csv');print(name,'balanced_accuracy',balanced_accuracy_score(y.loc[test],pred),flush=True)
 for lab in labels:out.append(dict(model=name,class_name=lab,precision=rep[lab]['precision'],recall=rep[lab]['recall'],f1=rep[lab]['f1-score'],support=rep[lab]['support']))
pd.DataFrame(out).to_csv(OUT/'evaluation_metrics.csv',index=False)
(OUT/'README.md').write_text('''# Western India rail ML pilot\n\nLabels are OSM proxy tags: tunnel, bridge_tagged, and surface_proxy (no tunnel/bridge tag; not confirmed surface construction). Features use national 0.01-degree terrain rasters. Test data are the central longitude block (73.5E–76.5E); training uses west and east blocks. Do not generalise to all India or call bridge_tagged viaduct without a separate audit.\n''')
print(audit.to_string(index=False),flush=True)
