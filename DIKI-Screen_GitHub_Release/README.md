# DIKI-Screen

## Overview
DIKI-Screen is a frozen HistGradientBoosting model for early prioritization of kidney-related pharmacovigilance signals from molecular structure. Scores are not clinical incidence estimates and do not establish causal nephrotoxicity. This repository contains final-model training, fixed holdout evaluation, and a quick prediction entry point. Other analyses and their results are documented in the paper and Supplementary Materials. It does not contain cross-validation or the 180-model comparison.

## Dataset
FAERS 2004–2024, 592 small molecules, 262 signal-positive and 330 stringently selected reference-negative labels, fixed 473/59/60 split, and 5,302 raw features.

## Model Reproduction
The final representation is Morgan ECFP4 (2048), RDKit MACCS (167), standard PaDEL/CDK Fingerprinter (1024), RDKit PatternFingerprint (2048), and 15 physicochemical descriptors. The recorded Python environment is Python 3.12.7. Install the package versions listed in `requirements.txt` and provide a working Java installation for PaDEL. Generate features with `python 1-DIKI_Screen_Modeling/Feature_generation.py --input 1-DIKI_Screen_Modeling/DIKI_dataset.csv --output features.csv`. Training and evaluation scripts read only repository CSV files. Run `python 1-DIKI_Screen_Modeling/Model_training.py --mode fixed --output fixed_model.joblib` or `--mode full --output full_model.joblib`. Run fixed holdout evaluation with `python 1-DIKI_Screen_Modeling/Model_evaluation.py --workflow holdout`. These workflows were not run during packaging. The distributed model was serialized using scikit-learn 1.9.0. The pinned environment in `requirements.txt` is a compatibility target, not a fully validated reconstruction of the original feature-generation environment. The original feature matrix is provided unchanged for training and holdout evaluation.

## Quick Start
```bash
python -m pip install -r requirements.txt
python 2-Quick_Prediction/predict.py --input 2-Quick_Prediction/example_input.csv --output predictions.csv
python 2-Quick_Prediction/predict.py --smiles 'CCO' --drug ethanol --output one.csv
```
The predictor uses the shared PaDEL/CDK feature function and reports `Drug`, `SMILES`, `DIKI_Score`, `Predicted_Class`, and `Error`. Supply the intended single small-molecule parent structure as a SMILES string; the feature generator does not perform the full historical cohort-curation procedure.

**Reproducibility limitation:** The author-reported local feature comparison found agreement for all four fingerprint blocks across the 592 reference molecules, but two physicochemical descriptor values differed for one molecule (maximum absolute difference 1.0). Full equivalence of the pinned RDKit environment to the original feature-generation environment has not been established. The four archived FDA-drug examples match the historical reported scores; full-batch FDA52 prediction equivalence has not been verified. Newly generated features and predictions may therefore differ from historical results.
