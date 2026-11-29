#!/bin/bash
# Environment setup script for Employee Turnover Prediction project
# Run this once to initialize the development environment

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "=================================================="
echo "🚀 Employee Turnover Prediction Setup"
echo "=================================================="
echo ""

# Step 1: Check Python installation
echo "1️⃣ Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found. Please install Python 3.9 or later."
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1,2)
echo "   ✓ Found Python $PYTHON_VERSION"

# Step 2: Create virtual environment
echo ""
echo "2️⃣ Setting up virtual environment..."
if [ -d ".venv" ]; then
    echo "   ⚠️ Virtual environment already exists"
    read -p "   Recreate? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        rm -rf .venv
    fi
fi

if [ ! -d ".venv" ]; then
    python3 -m venv .venv
    echo "   ✓ Virtual environment created"
fi

# Step 3: Activate virtual environment
echo ""
echo "3️⃣ Activating virtual environment..."
source .venv/bin/activate
echo "   ✓ Virtual environment activated"

# Step 4: Upgrade pip
echo ""
echo "4️⃣ Upgrading pip..."
python3 -m pip install --quiet --upgrade pip
echo "   ✓ pip upgraded"

# Step 5: Install dependencies
echo ""
echo "5️⃣ Installing dependencies..."
python3 -m pip install --quiet -r requirements.txt
echo "   ✓ Dependencies installed"

# Step 6: Verify installation
echo ""
echo "6️⃣ Verifying installation..."
packages=("pandas" "numpy" "sklearn" "matplotlib" "shap" "kagglehub")
failed=0
for pkg in "${packages[@]}"; do
    if python3 -c "import $pkg" 2>/dev/null; then
        echo "   ✓ $pkg"
    else
        echo "   ✗ $pkg"
        ((failed++))
    fi
done

echo ""
echo "=================================================="
if [ $failed -eq 0 ]; then
    echo "✅ Setup completed successfully!"
    echo ""
    echo "Next steps:"
    echo "  1. Activate environment:  source .venv/bin/activate"
    echo "  2. Run analysis:          ./run_analysis.sh"
    echo "  3. Or interactively:      jupyter notebook notebooks/processing-model.ipynb"
    echo "  4. Start API:             cd api && ./run_rf_model.sh"
else
    echo "⚠️ Setup completed with $failed package issues"
    echo "Try running: pip install -r requirements.txt"
fi
echo "=================================================="
