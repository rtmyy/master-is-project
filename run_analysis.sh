#!/bin/bash
# Convenience wrapper to run notebook from root directory
# This calls the actual script in notebooks/ folder

cd "$(dirname "${BASH_SOURCE[0]}")"
bash notebooks/run_notebook.sh
