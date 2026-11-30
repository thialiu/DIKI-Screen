"""Generate the frozen 5,302-feature DIKI-Screen representation."""
from pathlib import Path
import tempfile
import numpy as np, pandas as pd
from rdkit import Chem, DataStructs
from rdkit.Chem import Crippen, Descriptors, Lipinski, MACCSkeys, rdMolDescriptors
from rdkit.Chem.rdFingerprintGenerator import GetMorganGenerator
from padelpy import padeldescriptor
DESC=['molecular_weight','exact_molecular_weight','logP_crippen','molar_refractivity_crippen','topological_polar_surface_area','h_bond_donors','h_bond_acceptors','formal_charge','heavy_atom_count','ring_count_total','ring_count_aromatic','ring_count_aliphatic','ring_count_saturated','rotatable_bond_count','fraction_csp3']
def _bits(fp,n):
 x=np.zeros(n,dtype=np.uint8); DataStructs.ConvertToNumpyArray(fp,x); return x
def _phys(m): return [Descriptors.MolWt(m),Descriptors.ExactMolWt(m),Crippen.MolLogP(m),Crippen.MolMR(m),rdMolDescriptors.CalcTPSA(m),Lipinski.NumHDonors(m),Lipinski.NumHAcceptors(m),sum(a.GetFormalCharge() for a in m.GetAtoms()),m.GetNumHeavyAtoms(),rdMolDescriptors.CalcNumRings(m),rdMolDescriptors.CalcNumAromaticRings(m),rdMolDescriptors.CalcNumAliphaticRings(m),rdMolDescriptors.CalcNumSaturatedRings(m),Lipinski.NumRotatableBonds(m),rdMolDescriptors.CalcFractionCSP3(m)]
def generate_features(smiles):
 smiles=list(smiles); mols=[Chem.MolFromSmiles(str(s)) for s in smiles]
 if any(m is None for m in mols): raise ValueError('Invalid SMILES')
 mg=GetMorganGenerator(radius=2,fpSize=2048)
 blocks=[np.vstack([_bits(mg.GetFingerprint(m),2048) for m in mols]),np.vstack([_bits(MACCSkeys.GenMACCSKeys(m),167) for m in mols])]
 with tempfile.TemporaryDirectory(prefix='diki_padel_') as td:
  td=Path(td); inp=td/'input.smi'; raw=td/'padel.csv'; xml=td/'fingerprints.xml'
  inp.write_text('\n'.join(f'{s}\tROW_{i}' for i,s in enumerate(smiles))+'\n')
  src=Path(__import__('padelpy').__file__).parent/'PaDEL-Descriptor'/'descriptors.xml'; txt=src.read_text()
  for n in ['Fingerprinter','MACCSFingerprinter','SubstructureFingerprinter','ExtendedFingerprinter']:
   txt=txt.replace(f'<Descriptor name="{n}" value="true"/>',f'<Descriptor name="{n}" value="false"/>')
  txt=txt.replace('<Descriptor name="Fingerprinter" value="false"/>','<Descriptor name="Fingerprinter" value="true"/>'); xml.write_text(txt)
  padeldescriptor(mol_dir=str(inp),d_file=str(raw),descriptortypes=str(xml),fingerprints=True,retainorder=True,headless=True,threads=1,maxcpdperfile=0,log=False,sp_timeout=1800)
  p=pd.read_csv(raw,low_memory=False).set_index('Name').loc[[f'ROW_{i}' for i in range(len(smiles))]]
  cdk=p[[f'FP{i}' for i in range(1,1025)]].apply(pd.to_numeric,errors='coerce').fillna(0).to_numpy(np.uint8)
 blocks.append(cdk); blocks.append(np.vstack([_bits(Chem.PatternFingerprint(m,fpSize=2048),2048) for m in mols])); blocks.append(np.asarray([_phys(m) for m in mols],dtype=np.float32))
 return np.hstack(blocks).astype(np.float32)
if __name__=='__main__':
 import argparse
 ap=argparse.ArgumentParser(); ap.add_argument('--input',required=True); ap.add_argument('--output',required=True); a=ap.parse_args(); d=pd.read_csv(a.input); X=generate_features(d.SMILES); pd.DataFrame(X,columns=pd.read_csv(Path(__file__).resolve().parent/'Feature_matrix.csv',nrows=1).columns[:-1]).assign(Drug=d.Drug.to_numpy()).to_csv(a.output,index=False)
