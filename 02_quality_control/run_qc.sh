#!/usr/bin/env bash
# Packaging-only entry point; original calculation scripts are unchanged.
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
case "${1:-}" in
  metrics)
    [[ $# == 2 ]] || { echo "Usage: bash run_qc.sh metrics /path/to/fasta_directory" >&2; exit 2; }
    [[ -d "$2" ]] || { echo "FASTA directory not found" >&2; exit 2; }
    fasta_dir=$(cd -- "$2" && pwd)
    printf '%s\n' "$fasta_dir" | python "$here/qc.py"
    ;;
  ani)
    [[ $# == 2 ]] || { echo "Usage: bash run_qc.sh ani /path/to/ani_workdir" >&2; exit 2; }
    cd -- "$2"
    [[ -f Brucella_fastANI.xlsx ]] || { echo "Missing Brucella_fastANI.xlsx" >&2; exit 2; }
    Rscript "$here/FastANI_trans.R"
    ;;
  *) echo "Usage: bash run_qc.sh {metrics|ani} DIRECTORY" >&2; exit 2;;
esac
