import argparse, sys
from pathlib import Path
import numpy as np, pandas as pd, joblib
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'1-DIKI_Screen_Modeling'))
from Feature_generation import generate_features
MODEL=ROOT/'1-DIKI_Screen_Modeling/DIKI_Screen_v1.0.joblib'
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--input'); ap.add_argument('--smiles'); ap.add_argument('--drug',default='input'); ap.add_argument('--output',required=True); a=ap.parse_args()
 if bool(a.input)==bool(a.smiles): ap.error('provide exactly one of --input or --smiles')
 d=pd.read_csv(a.input) if a.input else pd.DataFrame({'Drug':[a.drug],'SMILES':[a.smiles]})
 if not {'Drug','SMILES'}.issubset(d): raise ValueError('Input must contain Drug and SMILES columns')
 model=joblib.load(MODEL); rows=[]
 for _,r in d.iterrows():
  try:
   X=generate_features([r.SMILES]); assert X.shape==(1,5302); score=float(model.predict_proba(X)[0,1]); rows.append({'Drug':r.Drug,'SMILES':r.SMILES,'DIKI_Score':score,'Predicted_Class':int(score>=0.5),'Error':''})
  except Exception as e:
   rows.append({'Drug':r.get('Drug',''),'SMILES':r.get('SMILES',''),'DIKI_Score':np.nan,'Predicted_Class':'','Error':str(e)})
 pd.DataFrame(rows).to_csv(a.output,index=False)
if __name__=='__main__': main()
