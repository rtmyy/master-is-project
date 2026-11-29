#!/bin/bash
# Run the processing model notebook with proper Python environment

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/.."

# Activate virtual environment
if [ -d ".venv" ]; then
    echo "🐍 Activating virtual environment..."
    source .venv/bin/activate
else
    echo "⚠️ Virtual environment not found. Installing dependencies..."
    python3 -m venv .venv
    source .venv/bin/activate
    pip install --upgrade pip
    pip install pandas numpy scikit-learn matplotlib seaborn imbalanced-learn kagglehub shap
fi

# Run the notebook
echo ""
echo "📊 Running notebook: notebooks/processing-model.ipynb"
echo "=================================================="
python3 notebooks/run_notebook.py

exit_code=$?

echo ""
if [ $exit_code -eq 0 ]; then
    echo "✅ Execution completed successfully!"
else
    echo "❌ Execution failed with exit code: $exit_code"
fi

exit $exit_code
