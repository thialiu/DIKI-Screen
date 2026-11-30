"""Training entry points for the frozen Integrated-HGB recipe. Nothing runs on import."""
from pathlib import Path
import argparse, json, pandas as pd, joblib
from sklearn.impute import SimpleImputer
from sklearn.feature_selection import VarianceThreshold
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.pipeline import Pipeline
ROOT=Path(__file__).resolve().parent
def _data():
 d=pd.read_csv(ROOT/'DIKI_dataset.csv'); X=pd.read_csv(ROOT/'Feature_matrix.csv').drop(columns=['Drug']); s=pd.read_csv(ROOT/'Data_splits.csv')['Split'].str.lower(); return X,d['Label'].to_numpy(),s
def build_pipeline(config=None):
 c=config or json.loads((ROOT/'model_config.json').read_text()); return Pipeline([('imputer',SimpleImputer(strategy='median',keep_empty_features=True)),('variance',VarianceThreshold(0.0)),('model',HistGradientBoostingClassifier(**c['estimator']))])
def fit_fixed_split():
 X,y,s=_data(); p=build_pipeline(); p.fit(X[s=='train'],y[s=='train']); return p
def fit_full():
 X,y,_=_data(); p=build_pipeline(); return p.fit(X,y)
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--mode',choices=['fixed','full'],required=True); ap.add_argument('--output',type=Path); a=ap.parse_args(); p=fit_fixed_split() if a.mode=='fixed' else fit_full();
 if a.output:
  if a.output.resolve()==(ROOT/'DIKI_Screen_v1.0.joblib').resolve(): raise SystemExit('Refusing to overwrite the frozen model')
  joblib.dump(p,a.output); print(a.output)
 else: print('Fit completed in memory. Use --output to save a new artifact.')
if __name__=='__main__': main()
