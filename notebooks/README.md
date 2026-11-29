# 📔 Notebooks

This folder contains all Jupyter notebooks and notebook execution scripts for the project.

## 📝 Notebooks

- **processing-model.ipynb** (116 KB) ⭐ MAIN ANALYSIS
  - Main analysis notebook
  - 16 executable code cells
  - Full post-defense analysis with:
    - Data quality assessment
    - Feature engineering & selection
    - Train-test split (stratified 80:20)
    - Leak-free preprocessing pipeline
    - 5-Fold Cross-Validation
    - 3 model strategies comparison
    - Cost-sensitive threshold optimization
    - Holdout test evaluation
    - SHAP explainability analysis
    - Decision support system design

- **kaggle_dataset.ipynb**
  - Dataset exploration notebook
  - Initial data discovery
  - Supplementary analysis

- **read_ibm_data.ipynb**
  - IBM dataset loading and inspection
  - Data source verification

## 🚀 Execution Scripts (in this folder)

- **run_notebook.sh** - Bash wrapper
  - Activates Python environment
  - Calls `run_notebook.py`
  - Reports execution status

- **run_notebook.py** - Python executor
  - Loads Jupyter notebook
  - Extracts code cells
  - Executes in script mode
  - Handles Jupyter-specific functions

## Running Notebooks

### Option 1: From Root (Recommended)
```bash
./run_analysis.sh
```

### Option 2: From Notebooks Folder
```bash
cd notebooks && ./run_notebook.sh
```

### Option 3: Interactive Jupyter
```bash
source .venv/bin/activate
jupyter notebook notebooks/processing-model.ipynb
```

## Expected Output

When running processing-model.ipynb, you should see:
- Data loading: 1,470 × 35 features
- Feature selection: 1,470 × 30 features
- Train-Test split: 1,176 / 294
- Model comparison with 3 strategies
- Cost-sensitive threshold analysis
- Repeated cross-validation results

## Model Results Summary

| Model | Average Precision | Precision | Recall | F1-Score |
|-------|-------------------|-----------|--------|----------|
| **Baseline RF** ⭐ | **0.5248 ± 0.0579** | 0.77 | 0.19 | 0.30 |
| Partial US (3:1) | 0.5116 ± 0.0565 | 0.63 | 0.29 | 0.39 |
| Full US (1:1) | 0.4806 ± 0.0583 | 0.33 | 0.67 | 0.44 |
