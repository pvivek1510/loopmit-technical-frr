"""National OSM-tag proxy experiment with geographic holdouts and feature leakage check."""
from pathlib import Path
import argparse
import gzip, json, math
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report,balanced_accuracy_score
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'outputs/ml_india_audit';OUT.mkdir(exist_ok=True)
SRC=ROOT/'outputs/rail_ways_india.geojsonl.gz';CACHE=OUT/'national_features.csv'
def bearing(a,b):
 p=math.pi/180;return math.atan2(math.sin((b[0]-a[0])*p)*math.cos(b[1]*p),math.cos(a[1]*p)*math.sin(b[1]*p)-math.sin(a[1]*p)*math.cos(b[1]*p)*math.cos((b[0]-a[0])*p))
def evaluate(destination):
    if not CACHE.exists():
        import rasterio
        R={k:rasterio.open(ROOT/'outputs/india_terrain'/v) for k,v in [('elevation','elevation_m.tif'),('relief','local_relief_5km_m.tif'),('slope','slope_percent_1km.tif')]}
        rows=[]
        with gzip.open(SRC,'rt') as f:
            for line in f:
                x=json.loads(line);g=x['geometry']['coordinates'];t=x['properties']['tags'];mid=g[len(g)//2];u=t.get('tunnel');b=t.get('bridge')
                label='tunnel' if u not in (None,'no','false') else ('bridge_tagged' if b not in (None,'no','false') else 'surface_proxy')
                d={'osm_way_id':x['properties']['osm_way_id'],'label':label,'lat':mid[1],'lon':mid[0],'length_km':x['properties']['length_km']}
                for n,ds in R.items():
                    a=[float(v[0]) for v in ds.sample([mid,g[0],g[-1]])];d[n+'_mid']=a[0];d[n+'_start']=a[1];d[n+'_end']=a[2]
                d['elev_change_abs']=abs(d['elevation_end']-d['elevation_start']);d['mean_grade_abs']=d['elev_change_abs']/max(d['length_km']*1000,1)*100
                d['bearing_change_abs']=abs((bearing(g[0],mid)-bearing(mid,g[-1])+math.pi)%(2*math.pi)-math.pi)
                rows.append(d)
        pd.DataFrame(rows).to_csv(CACHE,index=False)
    df=pd.read_csv(CACHE);df['band']=pd.cut(df.lon,[-np.inf,76,83,np.inf],labels=['west','central','east']);labels=['bridge_tagged','surface_proxy','tunnel']
    base=['elevation_mid','relief_mid','slope_mid','elev_change_abs','mean_grade_abs','bearing_change_abs']
    results=[]
    for held in ['west','central','east']:
        tr=df.band!=held;te=df.band==held
        if df.loc[te,'label'].nunique()<3:continue
        for feat_name,cols in [('terrain_geometry',base),('plus_way_length',base+['length_km'])]:
            X=df[cols].replace([np.inf,-np.inf],np.nan);med=X.loc[tr].median();X=X.fillna(med).clip(-1e8,1e8)
            for model_name,model in [('logistic',make_pipeline(StandardScaler(),LogisticRegression(max_iter=2000,class_weight='balanced'))),('forest',RandomForestClassifier(n_estimators=150,min_samples_leaf=3,class_weight='balanced',random_state=42,n_jobs=-1))]:
                model.fit(X.loc[tr],df.loc[tr,'label']);pred=model.predict(X.loc[te]);rep=classification_report(df.loc[te,'label'],pred,labels=labels,output_dict=True,zero_division=0);bal=balanced_accuracy_score(df.loc[te,'label'],pred)
                for lab in labels:results.append({'holdout':held,'features':feat_name,'model':model_name,'balanced_accuracy':bal,'class':lab,'precision':rep[lab]['precision'],'recall':rep[lab]['recall'],'f1':rep[lab]['f1-score'],'support':rep[lab]['support']})
    res=pd.DataFrame(results);destination.parent.mkdir(parents=True, exist_ok=True);res.to_csv(destination,index=False)
    print('ways',len(df));print(res.to_string(index=False))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUT / "geographic_holdout_metrics.csv")
    evaluate(parser.parse_args().output)
