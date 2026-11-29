#!/bin/bash
# Convenience wrapper to start API from root directory
# This calls the actual script in api/ folder

cd "$(dirname "${BASH_SOURCE[0]}")"
bash api/run_rf_model.sh "$@"
