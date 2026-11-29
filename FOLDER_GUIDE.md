# 📚 Project Structure & Folder Guide

Complete guide to the Employee Turnover Prediction Analysis project structure, folder purposes, and relationships.

---

## 🗂️ Folder Organization Overview

```
master-is-project/
│
├── 🎯 ROOT DIRECTORY (Main Entry Points)
│   ├── run_analysis.sh          ⭐ Execute analysis
│   ├── run_api.sh               🌐 Start API server
│   ├── setup.sh                 ⚙️  Environment setup
│   ├── requirements.txt         📋 Python dependencies
│   ├── PROJECT_GUIDE.md         📖 Quick reference
│   ├── leap-space.md            📝 Original notes
│   └── FOLDER_GUIDE.md          📚 This guide
│
├── 📚 docs/                     ALL PROJECT DOCUMENTATION
│   ├── 00_INDEX.md              📌 Documentation roadmap
│   ├── START_HERE.md            🚀 Quick 3-step guide
│   ├── README.md                📖 Full project overview
│   ├── QUICKSTART.md            ⚡ Fast-track execution
│   ├── TECHNICAL_ARCHITECTURE.md 🏗️  System design
│   ├── MANIFEST.md              📋 File inventory
│   └── TEST_EXECUTION.md        ✅ Verification results
│
├── 📔 notebooks/                ALL JUPYTER NOTEBOOKS
│   ├── processing-model.ipynb   ⭐ MAIN ANALYSIS
│   ├── run_notebook.sh          🚀 Execute analysis
│   ├── run_notebook.py          🐍 Notebook executor
│   ├── kaggle_dataset.ipynb     🔍 Data exploration
│   ├── read_ibm_data.ipynb      📊 Data verification
│   └── README.md                📖 Notebook guide
│
├── 🔍 data-exploration/         DATA UTILITIES & HELPERS
│   ├── read-data.py             🐍 Data loading
│   └── README.md                📖 Usage guide
│
├── 🐍 scripts/                  HELPER SCRIPTS (Ready for future)
│   └── README.md                📖 Script guide
│
├── 📁 api/                      API & MODEL LOADING
│   ├── load_rf_model.py         FastAPI endpoints
│   └── __pycache__/             Cache
│
├── 📁 model/                    MODEL TRAINING & EXPERIMENTS
│   └── train_model_with_mock_data.ipynb
│
├── 📁 web/                      WEB INTERFACE (Decision Support System)
│   ├── index.html               Main page
│   └── recommendation.html      HR recommendations
│
├── 📁 design/                   DESIGN & DOCUMENTATION
│   └── Design Flow - Turn Intention.drawio
│
├── 📁 rf-model/                 SERIALIZED MODELS
│   └── turnover_model_with_mock.pkl
│
├── 📁 open-data/                DATA UTILITIES
│   └── open-data.py             Data processing
│
├── 📁 .venv/                    PYTHON VIRTUAL ENVIRONMENT
│   └── (15+ installed packages)
│
└── 📁 .git/                     VERSION CONTROL
    └── (Repository history)
```

---

## 📂 Detailed Folder Descriptions

### 🎯 ROOT DIRECTORY - Main Entry Points

**Location**: `/master-is-project/`

**Purpose**: Central hub for execution, configuration, and convenience wrappers

**Key Files**:

| File | Purpose | When to Use |
|------|---------|-----------|
| `run_analysis.sh` | 🌟 Execute analysis | Run the main notebook: `./run_analysis.sh` |
| `run_api.sh` | 🌐 Start API server | Deploy FastAPI: `./run_api.sh` |
| `setup.sh` | ⚙️ Environment initialization | First-time setup: `./setup.sh` |
| `requirements.txt` | Python dependencies | Dependency management |
| `PROJECT_GUIDE.md` | Quick reference guide | When you need quick answers |
| `FOLDER_GUIDE.md` | This comprehensive guide | Understanding project structure |
| `leap-space.md` | Original project notes | Reference/history |

**Key Relationships**:
- `run_analysis.sh` → calls → `notebooks/run_notebook.sh`
  - `notebooks/run_notebook.sh` → calls → `notebooks/run_notebook.py`
  - `notebooks/run_notebook.py` → reads → `notebooks/processing-model.ipynb`

- `run_api.sh` → calls → `api/run_rf_model.sh`
  - `api/run_rf_model.sh` → starts → FastAPI server
  - FastAPI server → loads model from → `rf-model/`
  - FastAPI serves endpoints to → `web/`

- `setup.sh` → creates → `.venv/` and installs from `requirements.txt`

**How to Use**:
```bash
# First time (setup environment)
./setup.sh

# Run analysis
./run_analysis.sh

# Start API server (in another terminal)
./run_api.sh

# Or with custom port
./run_api.sh 8080

# Interactive Jupyter
jupyter notebook
```

---

### 📚 docs/ - ALL PROJECT DOCUMENTATION

**Location**: `/master-is-project/docs/`

**Purpose**: Central documentation hub - all guides and references

**Files**:

| File | Lines | Purpose | For Whom |
|------|-------|---------|----------|
| `00_INDEX.md` | 100+ | Documentation roadmap | Everyone (read first!) |
| `START_HERE.md` | 150+ | 3-step quick start | People in a hurry |
| `README.md` | 230+ | Full project overview | Complete understanding needed |
| `QUICKSTART.md` | 170+ | Fast-track guide | Need to execute ASAP |
| `TECHNICAL_ARCHITECTURE.md` | 350+ | System design & algorithms | Developers/architects |
| `MANIFEST.md` | 300+ | File inventory & structure | Need to find files |
| `TEST_EXECUTION.md` | 200+ | Verification & results | Quality assurance |

**How to Navigate**:
1. **Start**: `00_INDEX.md` - Roadmap
2. **Execute**: `START_HERE.md` - Quick start
3. **Understand**: `README.md` - Full overview
4. **Technical**: `TECHNICAL_ARCHITECTURE.md` - System details
5. **Find Files**: `MANIFEST.md` - File locations
6. **Troubleshoot**: `QUICKSTART.md` - Problems solved
7. **Verify**: `TEST_EXECUTION.md` - Results confirmed

**Key Relationships**:
- All docs explain the same project from different angles
- Cross-linked for easy navigation
- Read in order: 00_INDEX → START_HERE → others as needed

---

### 📔 notebooks/ - ALL JUPYTER NOTEBOOKS

**Location**: `/master-is-project/notebooks/`

**Purpose**: Analysis and exploration notebooks + execution scripts

**Files**:

| File | Purpose |
|------|---------|
| `processing-model.ipynb` | ⭐ MAIN ANALYSIS (116 KB) |
| `run_notebook.sh` | 🚀 Execute analysis (bash wrapper) |
| `run_notebook.py` | 🐍 Notebook executor (Python) |
| `kaggle_dataset.ipynb` | 🔍 Data exploration |
| `read_ibm_data.ipynb` | 📊 Data verification |
| `README.md` | 📖 Usage guide |

**Purpose of Execution Scripts**:
- `run_notebook.sh`: Bash wrapper that:
  - Activates Python virtual environment
  - Calls `run_notebook.py` from parent directory
  - Reports execution status
  
- `run_notebook.py`: Python script that:
  - Loads `processing-model.ipynb`
  - Extracts code cells from Jupyter format
  - Executes them in script mode (non-interactive)
  - Mocks Jupyter-specific functions like `display()`
  - Handles errors gracefully

**Main Notebook: processing-model.ipynb**

16 code cells performing:
1. Data loading & quality check
2. Feature selection & preparation
3. Train-test split (stratified 80:20)
4. Preprocessing pipeline setup (leak-free)
5. 5-Fold Cross-Validation
6. 3 model strategies comparison
7. Best model selection
8. Cost-sensitive threshold optimization
9. Holdout test evaluation
10. SHAP explainability analysis
11. DSS prototype design

**Data Flow**:
```
IBM HR Dataset (Kaggle)
  ↓ (read_ibm_data.ipynb - verify source)
  ↓ (kaggle_dataset.ipynb - explore data)
  ↓ (processing-model.ipynb - main analysis)
  ↓
Trained Model + Recommendations
  ↓ (api/ - REST endpoints)
  ↓ (web/ - user interface)
  ↓
HR Decision Support System
```

**How to Use**:
```bash
# Option 1: From root (using wrapper)
./run_analysis.sh

# Option 2: From notebooks folder directly
cd notebooks && ./run_notebook.sh

# Option 3: Interactive Jupyter
cd notebooks && jupyter notebook processing-model.ipynb
```

---

### 🔍 data-exploration/ - DATA UTILITIES

**Location**: `/master-is-project/data-exploration/`

**Purpose**: Data loading and processing utilities

**Files**:

| File | Purpose |
|------|---------|
| `read-data.py` | Python script for data loading and inspection |
| `README.md` | Usage guide |

**What It Does**:
- Loads IBM HR Analytics dataset
- Performs basic data inspection
- Provides utility functions

**Key Relationships**:
- Used by notebooks for data input
- Supports data exploration phase
- Input to `notebooks/processing-model.ipynb`

**Usage**:
```bash
source ../.venv/bin/activate
python3 read-data.py
```

---

### 🐍 scripts/ - HELPER SCRIPTS

**Location**: `/master-is-project/scripts/`

**Purpose**: Placeholder for future helper scripts

**Current Status**: Ready for expansion

**Potential Uses**:
- Batch prediction scripts
- Data preprocessing utilities
- Evaluation dashboards
- Model monitoring tools

**How to Use**:
```bash
# Scripts will go here in future
# Example format:
python3 scripts/batch_predict.py --input data.csv
```

---

### 📁 api/ - API & MODEL LOADING

**Location**: `/master-is-project/api/`

**Purpose**: REST API endpoints for model serving + server script

**Files**:

| File | Purpose |
|------|---------|
| `load_rf_model.py` | FastAPI application with model endpoints |
| `run_rf_model.sh` | Bash script to start the API server |
| `README.md` | API documentation |
| `__pycache__/` | Python bytecode cache |

**What It Does**:
- Loads serialized Random Forest model
- Provides REST API endpoints:
  - `/predict` - Single prediction
  - `/batch_predict` - Multiple predictions
  - `/explain` - SHAP explanations
  - `/recommendation` - HR recommendations
  - `/docs` - Swagger UI documentation

**Server Script (run_rf_model.sh)**:
- Activates Python environment (from parent)
- Stops any existing process on target port
- Starts FastAPI with auto-reload
- Default port: 8001

**Key Relationships**:
- Uses model from `rf-model/turnover_model_with_mock.pkl`
- Serves endpoints to `web/` interface
- Started by root-level `run_api.sh` wrapper

**How to Use**:
```bash
# Option 1: From root (using wrapper)
./run_api.sh

# Option 2: From api folder directly
cd api && ./run_rf_model.sh

# Option 3: With custom port
./run_api.sh 8080

# Then visit
# http://localhost:8001/docs (Swagger UI)
# http://localhost:8001/recommendation
```

---

### 📁 model/ - MODEL TRAINING & EXPERIMENTS

**Location**: `/master-is-project/model/`

**Purpose**: Model development and experimentation

**Files**:

| File | Purpose |
|------|---------|
| `train_model_with_mock_data.ipynb` | Model training notebook |

**What It Does**:
- Experiments with model development
- Tests different strategies
- Saves trained models

**Key Relationships**:
- Precedes `notebooks/processing-model.ipynb`
- Output feeds into `rf-model/` for serialization
- Provides baseline for main analysis

---

### 📁 web/ - WEB INTERFACE (Decision Support System)

**Location**: `/master-is-project/web/`

**Purpose**: User interface for HR decision-making

**Files**:

| File | Purpose |
|------|---------|
| `index.html` | Main landing page |
| `recommendation.html` | HR recommendations interface |

**What It Does**:
- Provides web UI for predictions
- Displays employee risk scores
- Shows retention recommendations
- User-friendly interface for HR teams

**Key Relationships**:
- Front-end for API (`api/load_rf_model.py`)
- Calls `/recommendation` endpoint
- Displays results from model predictions

**Data Flow**:
```
User enters employee data
  ↓ (web/ interface)
  ↓ Sends to API
  ↓ (api/load_rf_model.py)
  ↓ Uses model from (rf-model/)
  ↓ Returns prediction
  ↓ Displays recommendation
  ↓ (web/ interface)
```

**How to Use**:
```bash
# Start API first
./run_api.sh 8001

# Open in browser
open web/index.html
# or
open web/recommendation.html

# Or access via API
# http://localhost:8001/docs (Swagger UI)
# http://localhost:8001/recommendation
```

---

### 📁 design/ - DESIGN & DOCUMENTATION

**Location**: `/master-is-project/design/`

**Purpose**: System design and architecture diagrams

**Files**:

| File | Purpose |
|------|---------|
| `Design Flow - Turn Intention.drawio` | Process flow diagram |

**What It Contains**:
- System architecture
- Data flow visualization
- Process workflows
- Component relationships

**Key Relationships**:
- Visual representation of `docs/TECHNICAL_ARCHITECTURE.md`
- Reference for system design

---

### 📁 rf-model/ - SERIALIZED MODELS

**Location**: `/master-is-project/rf-model/`

**Purpose**: Storage for trained model artifacts

**Files**:

| File | Purpose |
|------|---------|
| `turnover_model_with_mock.pkl` | Serialized Random Forest model |

**What It Contains**:
- Trained Random Forest classifier
- Model weights and parameters
- Ready for inference

**Key Relationships**:
- Output from `model/train_model_with_mock_data.ipynb`
- Input to `api/load_rf_model.py`
- Used by `web/` interface via API

**Model Details**:
- Algorithm: Random Forest Classifier
- Features: 30 (from preprocessing)
- Best from: 5-Fold Cross-Validation
- Performance: AP = 0.5248 ± 0.0579

---

### 📁 open-data/ - DATA UTILITIES

**Location**: `/master-is-project/open-data/`

**Purpose**: Data processing and transformation utilities

**Files**:

| File | Purpose |
|------|---------|
| `open-data.py` | Data processing script |

**What It Does**:
- Data transformation utilities
- Format conversion
- Data pipeline helpers

**Key Relationships**:
- Supports data preparation phase
- Used by exploration notebooks

---

### 📁 .venv/ - PYTHON VIRTUAL ENVIRONMENT

**Location**: `/master-is-project/.venv/`

**Purpose**: Isolated Python environment with all dependencies

**What It Contains**:
- Python 3.14 interpreter
- 15+ installed packages:
  - pandas, numpy, scipy
  - scikit-learn, imbalanced-learn
  - matplotlib, seaborn
  - shap (explainability)
  - kagglehub (data loading)
  - jupyter, ipython
  - Plus dependencies

**Key Relationships**:
- Created by `setup.sh`
- Activated automatically by `run_notebook.sh`
- Installed from `requirements.txt`

**Usage**:
```bash
# Manual activation
source .venv/bin/activate

# Check packages
pip list

# Install new packages
pip install package_name
```

---

### 📁 .git/ - VERSION CONTROL

**Location**: `/master-is-project/.git/`

**Purpose**: Git repository metadata and history

**What It Contains**:
- Commit history
- Branch information
- Repository configuration

**Key Operations**:
```bash
git log              # View history
git status           # Current status
git diff             # See changes
git commit -m "msg"  # Create commit
```

---

## 🔄 Data Flow & Relationships

### Data Processing Pipeline

```
IBM HR Analytics Dataset (Kaggle)
   ↓
data-exploration/read-data.py
   ↓ (data loading)
   ↓
notebooks/kaggle_dataset.ipynb
   ↓ (data exploration)
   ↓
notebooks/read_ibm_data.ipynb
   ↓ (data verification)
   ↓
notebooks/processing-model.ipynb (★ MAIN)
   ├─ Data quality check
   ├─ Feature selection
   ├─ Train-test split
   ├─ Preprocessing pipeline
   ├─ Model training (5-Fold CV)
   ├─ Model comparison
   ├─ Threshold optimization
   ├─ Holdout evaluation
   └─ SHAP analysis
   ↓
Model trained & evaluated
```

### Model Deployment Pipeline

```
notebooks/processing-model.ipynb
   ↓ (trains model)
   ↓
model/train_model_with_mock_data.ipynb
   ↓ (saves model)
   ↓
rf-model/turnover_model_with_mock.pkl
   ↓ (serialized model)
   ↓
api/load_rf_model.py
   ↓ (loads model)
   ├─ /predict endpoint
   ├─ /batch_predict endpoint
   ├─ /explain endpoint
   └─ /recommendation endpoint
   ↓
web/recommendation.html
   ↓ (user interface)
   ↓
HR Decision Support System
```

### Documentation Pipeline

```
Analysis Complete
   ↓
docs/00_INDEX.md (Documentation roadmap)
   ├─→ docs/START_HERE.md (Quick start)
   ├─→ docs/README.md (Full overview)
   ├─→ docs/QUICKSTART.md (Fast track)
   ├─→ docs/TECHNICAL_ARCHITECTURE.md (System design)
   ├─→ docs/MANIFEST.md (File inventory)
   └─→ docs/TEST_EXECUTION.md (Verification)
```

---

## 🎯 Folder Dependencies Map

```
Root Scripts
  ↓
  ├→ setup.sh → .venv/ (creates)
  │
  ├→ run_analysis.sh → notebooks/run_notebook.sh (convenience wrapper)
  │                 ↓
  │            notebooks/run_notebook.py (executes)
  │                 ↓
  │            notebooks/processing-model.ipynb (main analysis)
  │
  └→ run_api.sh → api/run_rf_model.sh (convenience wrapper)
                ↓
           FastAPI server (loads model from rf-model/)
                ↓
           web/ interface (front-end)

notebooks/ Execution Scripts (in folder with notebook)
  ├─ run_notebook.sh
  └─ run_notebook.py
      ↓
  notebooks/processing-model.ipynb (Main Analysis)
     ↓ Reads from:
     ├─ data-exploration/
     ├─ Kaggle (via kagglehub)
     └─ docs/ (references)
     ↓ Outputs:
     ├─ model/trained models
     └─ rf-model/serialized model

api/ Execution Script (in folder with API code)
  └─ run_rf_model.sh
      ↓
  api/load_rf_model.py (FastAPI)
     ↓ Reads from:
     └─ rf-model/turnover_model_with_mock.pkl
     ↓ Serves to:
     └─ web/ (front-end)

web/ (User Interface)
  ↓ Calls:
  └─ api/ (back-end)
  ↓ Displays:
  └─ Predictions & Recommendations
```

---

## 📊 Folder Size & Importance

| Folder | Size | Importance | Priority |
|--------|------|-----------|----------|
| docs/ | ~100 KB | High | Read these first |
| notebooks/ | ~200 KB | Critical | Contains main analysis |
| .venv/ | ~500 MB | High | Required to run |
| rf-model/ | ~100 KB | High | Model storage |
| api/ | Small | Medium | Model serving |
| web/ | Small | Medium | User interface |
| scripts/ | Small | Low | Future use |
| design/ | Small | Low | Reference |
| model/ | Small | Low | Historical |

---

## 🚀 Quick Reference by Task

### "I want to run the analysis"
1. `root/run_analysis.sh` (or `notebooks/run_notebook.sh`)
2. Output: Console results
3. See: `notebooks/processing-model.ipynb`

### "I want to understand the project"
1. Read: `docs/00_INDEX.md`
2. Then: `docs/README.md`
3. Reference: `docs/TECHNICAL_ARCHITECTURE.md`

### "I want to deploy the web interface"
1. Run: `root/run_api.sh 8001`
2. Open: `web/recommendation.html`
3. API at: `http://localhost:8001/docs` (Swagger UI)

### "I want to find a file"
1. Check: `docs/MANIFEST.md`
2. Or look in `notebooks/`, `docs/`, `api/`, etc.

### "I want to modify something"
1. Find the file (use `docs/MANIFEST.md`)
2. Edit it in your IDE
3. Test: Run the relevant script

### "I want to add a new script"
1. Create: `scripts/my_script.py`
2. Add docs: `scripts/README.md` (update)
3. Add to git: `git add scripts/`

---

## ✅ Verification Checklist

Before deploying, verify:

- [ ] All folders present and organized
- [ ] `docs/` contains all documentation
- [ ] `notebooks/` contains all analysis + run scripts
- [ ] `api/` working with model + run script
- [ ] `web/` interface responsive
- [ ] `scripts/` ready for future use
- [ ] `.venv/` has all packages
- [ ] All execution scripts are executable
- [ ] Root wrappers (`run_analysis.sh`, `run_api.sh`) working
- [ ] No data loss or corruption
- [ ] All tests passing

---

## 📞 Support & Navigation

**Lost?** → Start with `docs/00_INDEX.md`  
**In a hurry?** → Check `docs/START_HERE.md`  
**Need details?** → Read `docs/TECHNICAL_ARCHITECTURE.md`  
**Can't find file?** → Check `docs/MANIFEST.md`  
**Having issues?** → See `docs/QUICKSTART.md`  
**Want to verify?** → Read `docs/TEST_EXECUTION.md`

---

**Last Updated**: November 29, 2026  
**Status**: ✅ Complete & Organized  
**Version**: 1.1
