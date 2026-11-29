# Project Manifest - Employee Turnover Prediction Analysis

## 📋 File Inventory

### Core Analysis Files
```
processing-model.ipynb
├─ Main Jupyter notebook containing the complete analysis
├─ 16 code cells + markdown documentation
├─ Languages: Python + Thai markdown
└─ Sections: 1-15 (Purpose → References)

run_notebook.py
├─ Python script to execute processing-model.ipynb programmatically
├─ Handles Jupyter-specific functions (display, etc.)
├─ Provides error handling and progress reporting
└─ Usage: python3 run_notebook.py

run_notebook.sh
├─ Shell script wrapper for Python runner
├─ Automatically activates virtual environment
├─ Installs dependencies if needed
└─ Usage: ./run_notebook.sh
```

### Setup & Configuration
```
setup.sh
├─ One-time environment initialization script
├─ Creates virtual environment
├─ Installs all dependencies from requirements.txt
├─ Verifies installation
└─ Usage: ./setup.sh (run first time only)

requirements.txt
├─ Python package dependencies with versions
├─ Includes: pandas, scikit-learn, shap, etc.
├─ Can be used with: pip install -r requirements.txt
└─ Purpose: Reproducible environment setup

run.sh (Legacy)
├─ Original FastAPI server startup script
├─ For running the web API on port 8001
├─ Not needed for notebook analysis
└─ Keep for reference/API deployment
```

### Documentation
```
README.md
├─ Comprehensive project overview
├─ Full structure and content explanation
├─ Running instructions and prerequisites
├─ Project context and ethical considerations
└─ Length: ~200 lines

QUICKSTART.md
├─ Fast-track guide for quick execution
├─ Troubleshooting section
├─ Expected output samples
├─ Key concepts recap
└─ Length: ~150 lines

MANIFEST.md (this file)
├─ File-by-file inventory
├─ Directory structure
├─ File purposes and usage
└─ Purpose: Navigate project structure
```

### Project Directories
```
api/
├─ load_rf_model.py         Random Forest model loader & FastAPI app
└─ Purpose: REST API endpoints for predictions

model/
├─ train_model_with_mock_data.ipynb    Model training notebook
└─ Purpose: ML pipeline development

web/
├─ index.html               Web interface main page
├─ recommendation.html      HR recommendation interface
└─ Purpose: Decision support system UI

design/
├─ Design Flow - Turn Intention.drawio  Process flow diagram
└─ Purpose: Visual system architecture

rf-model/
├─ turnover_model_with_mock.pkl        Serialized Random Forest model
└─ Purpose: Pre-trained model storage

open-data/
├─ open-data.py            Data loading and processing
└─ Purpose: Data pipeline utilities
```

### Git & Utilities
```
.venv/
├─ Python virtual environment (auto-created)
├─ Contains: pip packages, Python interpreter
└─ Purpose: Isolated development environment

.git/
├─ Git repository metadata
├─ Tracks: version history, commits
└─ Purpose: Source control

.gitignore
├─ Specifies files to ignore in git
├─ Typically: .venv/, __pycache__, *.pkl
└─ Purpose: Keep repo clean

kaggle_dataset.ipynb
├─ Dataset exploration notebook
├─ Purpose: Initial data discovery
└─ Note: Supplementary, not core analysis

read_ibm_data.ipynb
├─ IBM dataset loading and inspection
└─ Purpose: Data source verification

read-data.py
├─ Python script for data input
└─ Purpose: Command-line data processing

leap-space.md
├─ Project documentation
└─ Purpose: Additional notes/planning
```

---

## 🚀 Quick Reference

### First-Time Setup
```bash
# Navigate to project
cd /Users/my/Personal-Work/IS/turn-over-prediction/master-is-project

# Run setup (creates venv, installs packages)
./setup.sh
```

### Run Analysis
```bash
# Option 1: Shell script (auto-activates venv)
./run_notebook.sh

# Option 2: Python directly (manual venv activation)
source .venv/bin/activate
python3 run_notebook.py

# Option 3: Interactive Jupyter
source .venv/bin/activate
jupyter notebook processing-model.ipynb
```

### Run Web API
```bash
# Start FastAPI server on port 8001
./run.sh

# Access API
# - Swagger UI: http://localhost:8001/docs
# - ReDoc: http://localhost:8001/redoc
# - Recommendation: http://localhost:8001/recommendation
```

---

## 📊 Notebook Sections Summary

| Cell | Section | Purpose |
|------|---------|---------|
| 1-5 | Intro | Purpose, dataset, data quality |
| 6 | Data Loading | Load IBM HR dataset |
| 7 | Duplicates Check | Verify no duplicate rows |
| 8-9 | Feature Prep | Select 30 predictive features |
| 10 | Train-Test Split | Stratified 80:20 split |
| 11 | Pipeline Setup | Leak-free preprocessing |
| 12-13 | CV Comparison | 5-Fold CV with 3 strategies |
| 14-15 | Model Ranking | Select best model on holdout |
| 16-17 | Cost Analysis | Threshold optimization |
| 18-20 | Final Eval | Holdout test evaluation |
| 21-23 | SHAP Analysis | Feature importance & impact |
| 24-25 | DSS Prototype | HR decision support system |
| 26-27 | Limitations | System evaluation & boundaries |
| 28 | Timeline | Implementation roadmap |
| 29 | References | Sources and citations |

---

## 🔄 Workflow

```
setup.sh (one-time)
    ↓
run_notebook.sh
    ├─ Load processing-model.ipynb
    ├─ Execute all 16 code cells
    ├─ Analyze data, train models, evaluate
    └─ Output: printed results + plots (if Jupyter)
    
Alternatively:
    jupyter notebook processing-model.ipynb
        ↓
    Interactive cell execution & visualization
```

---

## 📦 Dependencies Tree

```
Processing Model
├── Data Processing
│   ├── pandas (2.0+)
│   ├── numpy (1.24+)
│   └── scipy (1.10+)
├── Machine Learning
│   ├── scikit-learn (1.3+)
│   └── imbalanced-learn (0.11+)
├── Visualization
│   ├── matplotlib (3.7+)
│   └── seaborn (0.12+)
├── Explainability
│   └── shap (0.42+)
├── Data Sources
│   └── kagglehub (0.2+)
└── Environment
    ├── jupyter (1.0+)
    └── ipython (8.10+)
```

---

## ✅ Verification Checklist

- [ ] Python 3.9+ installed
- [ ] setup.sh runs successfully
- [ ] Virtual environment created (.venv/)
- [ ] All requirements.txt packages installed
- [ ] run_notebook.sh executable
- [ ] processing-model.ipynb exists
- [ ] README.md and QUICKSTART.md readable
- [ ] No syntax errors in Python scripts
- [ ] Can execute first 6 cells without errors

---

## 📞 Support

**Setup Issues?**
→ See QUICKSTART.md Troubleshooting section

**Understanding Content?**
→ See README.md sections 1-15

**Running Code?**
→ See run_notebook.py and run_notebook.sh

**Data Questions?**
→ Check processing-model.ipynb Data Quality section

---

**Last Updated**: November 22, 2026  
**Project Status**: Post-Defense Analysis Complete  
**Version**: 1.0
