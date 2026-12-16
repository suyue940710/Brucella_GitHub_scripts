# Revision-stage descriptive verification

`ARG_carriage_summary.py` is newly written during repository organization; it is not represented as original study code. It computes aggregate gene counts, unique positive genomes, raw counts versus distinct genome-gene occurrences, and Wilson intervals directly from the supplied final matrix. It was run successfully on S3 and the small synthetic example. See `S3_descriptive_check.tsv`. The script does not reconstruct the hit matrix from raw outputs, classify intrinsic/acquired genes, or perform species/source comparisons, Fisher tests, FDR correction or time regression. Any inferential analyses retained in the final paper need their own verified code and outputs.

Run from repository root: `python 10_statistical_analysis/ARG_carriage_summary.py data/machine_readable/S3_ARG_detection_matrix.tsv`. Requires Python standard library only. Wilson intervals describe the analysed collection under binomial assumptions, not representative prevalence.
