# Employee Turnover Prediction Analysis - Quick Start Guide

## ⚡ Quick Start

### 1️⃣ Initial Setup (One-time)
```bash
# Clone or navigate to project directory
cd /Users/my/Personal-Work/IS/turn-over-prediction/master-is-project

# Create virtual environment (if not exists)
python3 -m venv .venv

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install pandas numpy scikit-learn matplotlib seaborn imbalanced-learn kagglehub shap jupyter
```

### 2️⃣ Run the Analysis

**Option A: Using shell script (Recommended)**
```bash
./run_notebook.sh
```

**Option B: Using Python runner**
```bash
source .venv/bin/activate
python3 run_notebook.py
```

**Option C: Interactive Jupyter**
```bash
source .venv/bin/activate
jupyter notebook processing-model.ipynb
```

---

## 📊 Analysis Sections at a Glance

| Section | Purpose | Key Output |
|---------|---------|-----------|
| Data Quality | Validate data integrity | Missing values: 0, Duplicates: 0 |
| Feature Prep | Select 30 predictive features | Excluded: EmployeeNumber, etc. |
| Train-Test Split | 80:20 stratified split | 1,176 train, 294 test samples |
| Preprocessing | Leak-free scaling & encoding | Pipeline integrated in CV |
| Model Comparison | 5-Fold CV with 3 strategies | Baseline RF best (AP: 0.52) |
| Threshold Analysis | Cost-sensitive optimization | Cost ratios: 1:1, 2:1, 5:1, 10:1 |
| Holdout Eval | Final performance assessment | One-time evaluation on test set |
| SHAP Analysis | Feature importance & impact | Global & local explanations |
| DSS Prototype | HR decision support system | Web interface + scoring |

---

## 🔧 Troubleshooting

### Virtual Environment Issues
```bash
# Deactivate current environment
deactivate

# Remove old environment
rm -rf .venv

# Recreate
python3 -m venv .venv
source .venv/bin/activate
```

### Package Installation Issues
```bash
# Update pip
pip install --upgrade pip

# Install in user mode (if system-wide fails)
pip install --user <package-name>

# Specific for Apple Silicon Macs
pip install --upgrade --force-reinstall pandas scikit-learn
```

### Notebook Execution Issues
- Ensure `.venv/bin/activate` is sourced before running
- Check Python version: `python3 --version` (should be 3.9+)
- Verify packages: `pip list | grep -E "pandas|scikit-learn"`

---

## 📈 Expected Output

When running successfully, you should see:

```
📖 Loading notebook: .../processing-model.ipynb
======================================================================
✓ Extracted 16 code cells from notebook
======================================================================

▶ Executing cell 1/16
----------------------------------------------------------------------
[Data Population] Raw Dataset Dimension: 1470 rows, 35 columns
...

▶ Executing cell 7/16
----------------------------------------------------------------------
                   Model Strategy     Mean AP (± SD) ...
0                     Baseline RF  0.5248 (± 0.0579)
...

✅ Notebook execution completed successfully!
======================================================================
```

---

## 📂 Generated Artifacts

After running, check for:
- **Data splits**: Training/test sets validated
- **Models**: Fitted pipelines and classifiers
- **Metrics**: Performance tables and comparisons
- **Plots**: Visualizations (if running in Jupyter)
- **SHAP analysis**: Feature importance rankings

---

## 🎓 Key Concepts

### Stratified Train-Test Split
Ensures class distribution is preserved in both sets (crucial for imbalanced data).

### Leak-Free Preprocessing Pipeline
- Fit: scaling, encoding on training data only
- Transform: apply to test data using fitted parameters
- Cross-Validation: preprocessing within CV folds, never on holdout test

### Cost-Sensitive Threshold
Adjusts decision threshold to balance False Negatives (losing employee) vs False Positives (unnecessary intervention).

### SHAP Explainability
Shows which features drove each individual prediction, increasing model transparency.

---

## 🔗 External Resources

- **Kaggle Dataset**: [IBM HR Analytics](https://www.kaggle.com/pavansubhasht/ibm-hr-analytics-employee-attrition-dataset)
- **SHAP Documentation**: https://shap.readthedocs.io/
- **Scikit-learn Guide**: https://scikit-learn.org/
- **Imbalanced Learning**: https://imbalanced-learn.org/

---

## ✅ Verification Checklist

Before considering analysis complete:

- [ ] All 16 code cells executed successfully
- [ ] No "X is not defined" errors after cell 6
- [ ] Model comparison table displays correctly
- [ ] Cost-sensitive analysis shows 4 scenarios
- [ ] Holdout evaluation completes without errors
- [ ] Final summary statistics generated

---

**Last Updated**: November 22, 2026  
**Compatible with**: Python 3.9–3.14, macOS/Linux/Windows (via WSL)
