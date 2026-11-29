# 🐍 Execution Scripts

This folder will contain helper scripts for the project.

## Scripts

Currently, main scripts are in the root directory:

- **../run_notebook.sh** - Main entry point (Shell script)
  - Activates virtual environment
  - Runs notebook executor
  - Handles errors gracefully
  - Shows progress reporting

- **../run_notebook.py** - Notebook executor (Python)
  - Extracts code cells from Jupyter notebook
  - Executes cells sequentially
  - Mocks Jupyter-specific functions (display, etc.)
  - Compatible with script mode execution

- **../setup.sh** - Environment setup
  - Creates virtual environment
  - Installs dependencies
  - Verifies installation
  - Run once per machine

## Usage

```bash
# Navigate to root
cd ..

# Run the analysis
./run_notebook.sh

# Or setup environment first
./setup.sh

# Then run
./run_notebook.sh
```

## Future Scripts

This folder can be used for additional helper scripts:
- Data preprocessing utilities
- Model training automation
- Evaluation dashboards
- Batch prediction scripts
