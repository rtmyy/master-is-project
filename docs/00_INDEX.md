# 📚 Documentation Index

Welcome to the Employee Turnover Prediction project documentation!

## Quick Navigation

### 🚀 Getting Started
1. **[START_HERE.md](START_HERE.md)** - Entry point (3-step quick start)
2. **[QUICKSTART.md](QUICKSTART.md)** - Fast-track guide with troubleshooting

### 📖 Comprehensive Guides  
3. **[README.md](README.md)** - Full project overview
4. **[TECHNICAL_ARCHITECTURE.md](TECHNICAL_ARCHITECTURE.md)** - System design & algorithms

### 🔍 Reference
5. **[MANIFEST.md](MANIFEST.md)** - File inventory & structure
6. **[TEST_EXECUTION.md](TEST_EXECUTION.md)** - Verification & test results

---

## Usage Paths

**I want to run the analysis immediately**
→ Go to [START_HERE.md](START_HERE.md)

**I need step-by-step instructions**
→ Go to [QUICKSTART.md](QUICKSTART.md)

**I want to understand the entire project**
→ Go to [README.md](README.md)

**I need technical system details**
→ Go to [TECHNICAL_ARCHITECTURE.md](TECHNICAL_ARCHITECTURE.md)

**I need to find a specific file**
→ Go to [MANIFEST.md](MANIFEST.md)

**I want to verify everything works**
→ Go to [TEST_EXECUTION.md](TEST_EXECUTION.md)

---

## Project Structure

```
master-is-project/
├── 📚 docs/                    # This folder - documentation
├── 📔 notebooks/               # Jupyter notebooks
├── 🐍 scripts/                 # Executable scripts
├── 🔍 data-exploration/        # Data utilities
│
├── 🎯 run_notebook.sh          # Main entry point (execute this!)
├── 🐍 run_notebook.py          # Python executor
├── ⚙️  setup.sh                # Environment setup
├── requirements.txt            # Python dependencies
│
├── 📁 api/                     # API and model loading
├── 📁 model/                   # Model training
├── 📁 web/                     # Web interface (DSS)
├── 📁 design/                  # Design diagrams
├── 📁 rf-model/                # Serialized models
├── 📁 open-data/               # Data utilities
└── 📁 .venv/                   # Virtual environment
```

---

## 🚀 Quick Start

```bash
# 1. Navigate to project
cd /Users/my/Personal-Work/IS/turn-over-prediction/master-is-project

# 2. Run analysis (auto-activates environment)
./run_notebook.sh

# 3. Done! Check console output for results
```

---

## 📊 Key Results (from last run)

- **Best Model**: Baseline Random Forest
- **Average Precision**: 0.5248 ± 0.0579 (from 5-Fold CV)
- **Data Quality**: ✓ 0 missing values, 0 duplicates
- **Train-Test Split**: 1,176 / 294 (80:20 stratified)
- **Cost Scenarios**: 4 analyzed (1:1, 2:1, 5:1, 10:1)

---

## 📞 Support

**Setup Issues?** → [QUICKSTART.md - Troubleshooting](QUICKSTART.md)  
**General Questions?** → [README.md](README.md)  
**Technical Details?** → [TECHNICAL_ARCHITECTURE.md](TECHNICAL_ARCHITECTURE.md)  

---

**Last Updated**: November 29, 2026  
**Status**: ✅ Ready to Execute
