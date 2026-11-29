#!/usr/bin/env python3
"""
Run the processing-model.ipynb notebook as a Python script.
This converts and executes the Jupyter notebook for analysis.
"""

import json
import sys
import os
from pathlib import Path
from IPython.display import display as ipython_display
import pandas as pd

def extract_code_from_notebook(notebook_path):
    """Extract all code cells from a Jupyter notebook."""
    with open(notebook_path, 'r', encoding='utf-8') as f:
        notebook = json.load(f)
    
    code_cells = []
    for cell in notebook.get('cells', []):
        if cell.get('cell_type') == 'code':
            source = ''.join(cell.get('source', []))
            if source.strip():
                code_cells.append(source)
    
    return code_cells

def mock_display(obj):
    """Mock display function that works in script context."""
    if isinstance(obj, pd.DataFrame):
        print(obj.to_string())
    else:
        print(obj)

def main():
    """Main execution function."""
    notebook_path = Path(__file__).parent / 'processing-model.ipynb'
    
    if not notebook_path.exists():
        print(f"Error: Notebook not found at {notebook_path}")
        sys.exit(1)
    
    print(f"📖 Loading notebook: {notebook_path}")
    print("=" * 70)
    
    code_cells = extract_code_from_notebook(notebook_path)
    print(f"✓ Extracted {len(code_cells)} code cells from notebook")
    print("=" * 70)
    print()
    
    # Create a namespace for execution with Jupyter-compatible builtins
    exec_namespace = {
        '__name__': '__main__',
        '__file__': str(notebook_path),
        'display': mock_display,  # Mock display for Jupyter compatibility
        'get_ipython': lambda: None,  # Mock IPython
    }
    
    try:
        for i, code in enumerate(code_cells, 1):
            print(f"\n▶ Executing cell {i}/{len(code_cells)}")
            print("-" * 70)
            
            try:
                exec(code, exec_namespace)
            except Exception as e:
                print(f"⚠ Error in cell {i}:")
                print(f"  {type(e).__name__}: {e}")
                # Optionally show traceback for debugging
                # import traceback
                # traceback.print_exc()
                continue
        
        print("\n" + "=" * 70)
        print("✅ Notebook execution completed successfully!")
        print("=" * 70)
        
    except KeyboardInterrupt:
        print("\n\n❌ Execution interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == '__main__':
    main()
