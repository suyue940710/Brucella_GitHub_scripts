#!/usr/bin/env bash
# Packaging-only entry point. Each R script uses its original plotting logic.
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
[[ $# == 2 ]] || { echo "Usage: bash run_figures.sh {Fig1A|Fig3B} INPUT_DIR" >&2; exit 2; }
case "$1" in
 Fig1A) script=Fig1A_Globalmap.R;;
 Fig3B) script=Fig3B_ST8_transitions.R;;
 *) echo "Unknown figure" >&2; exit 2;;
esac
cd -- "$2"
Rscript "$here/$script"
