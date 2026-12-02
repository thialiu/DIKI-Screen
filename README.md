# DIKI-Screen

DIKI-Screen is a pharmacovigilance-informed computational toxicology framework for early renal safety assessment.

The model predicts potential drug-induced kidney injury (DIKI) signals from molecular structures.

## Installation

Python 3.12.7 is recommended. Java is required for molecular fingerprint generation.

```bash
git clone https://github.com/thialiu/DIKI-Screen.git
cd DIKI-Screen
pip install -r requirements.txt
```

## Quick prediction

### Single compound

```bash
python 2-Quick_Prediction/predict.py \
    --smiles "CCO" \
    --drug ethanol \
    --output prediction.csv
```

### Multiple compounds

Prepare a CSV file containing `Drug` and `SMILES` columns.

```bash
python 2-Quick_Prediction/predict.py \
    --input 2-Quick_Prediction/example_input.csv \
    --output predictions.csv
```

Example input and output files are available in the `2-Quick_Prediction` directory.

### Output

| Column | Description |
|---|---|
| Drug | Compound name |
| SMILES | Molecular structure |
| DIKI_Score | Prediction score (0–1) |
| Predicted_Class | 1: signal-positive; 0: signal-negative |
| Error | Prediction error, if any |

The classification threshold is 0.5. Prediction scores are intended for drug-level safety screening and should not be interpreted as clinical probabilities of kidney injury.

## Repository contents

- `1-DIKI_Screen_Modeling/`: Dataset, molecular features, model files and associated scripts.
- `2-Quick_Prediction/`: Prediction script and example files.
- `requirements.txt`: Python dependencies.


