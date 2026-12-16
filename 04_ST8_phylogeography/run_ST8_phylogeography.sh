#!/usr/bin/env bash
# Reorganized command record; new entry point, not proof of previous execution.
# Run from a work directory containing date.csv and 01_primary/timetree.nexus.
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
case "${1:-}" in
  full)
    treetime mugration --tree 01_primary/timetree.nexus --states date.csv --attribute location --confidence --outdir mug_full
    python "$here/mug_trans.py" mug_full/annotated_tree.nexus mug_full/transitions
    python "$here/mug_root.py" mug_full
    ;;
  subsample)
    # Original R script requires a previously prepared comment-free Newick tree.
    [[ -f timetree.clean.nwk && -f date.csv ]] || { echo "Missing timetree.clean.nwk or date.csv; original strip_comments.py was not supplied." >&2; exit 2; }
    mkdir -p work
    (cd work && Rscript "$here/mug_downsample.R")
    ;;
  replicate)
    # Word contains the cap30_r1 command as an example; other tags follow the same naming pattern.
    tag=${2:-}
    [[ "$tag" =~ ^cap(30|15)_r[1-5]$ ]] || { echo "Expected cap30_r1..r5 or cap15_r1..r5" >&2; exit 2; }
    out=${tag/_r/_}
    treetime mugration --tree "work/sub/$tag.nwk" --states "work/sub/$tag.csv" --attribute location --confidence --outdir "$out"
    python "$here/mug_trans.py" "$out/annotated_tree.nexus" "$out/transitions"
    ;;
  root-summary)
    shift
    [[ $# -gt 0 ]] || { echo "Provide mugration output directory names" >&2; exit 2; }
    python "$here/mug_root.py" "$@"
    ;;
  *) echo "Usage: bash run_ST8_phylogeography.sh {full|subsample|replicate TAG|root-summary DIR...}" >&2; exit 2;;
esac
