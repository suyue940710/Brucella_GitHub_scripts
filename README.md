# Brucella phylogenomic and resistome analysis

Study: *Exploratory phylogenomic and resistome analysis of publicly available Brucella genomes*. This repository contains the analytical scripts, workflow documentation, processed metadata, and supporting datasets associated with the revised manuscript entitled "Exploratory phylogenomic and resistome analysis of publicly available Brucella genomes".

The repository provides available records for genome metadata processing, quality control, multilocus sequence typing, resistance-associated gene screening, phylogenomic analysis, molecular dating, phylogeographic reconstruction, statistical analysis, and figure preparation.

Module-specific documentation describes the analytical procedures, available original scripts and configurations, input requirements, and limitations of the archived analytical records. 

## Contents

- `01_metadata/`: original metadata parser; retrieval and recoding records still missing.
- `02_quality_control/`: original metrics and ANI reshape scripts, newly supplied FastANI command record.
- `03_ST8_dating/`, `04_ST8_phylogeography/`: V2 scripts and parameters unchanged; actual run inputs and output records still needed.
- `05_figures/`: original two R figure scripts, iTOL annotation tables and audit, and GUI figure documentation. The author states remaining plots were produced in software interfaces, not scripts.
- `06_MLST/`: actual MLST command record, `--scheme brucella`.
- `07_ResFinder/`: ResFinder (version 4.7.2) with the ResFinder database (version 2.5.1, released on 9 April 2025)
- `08_phylogenomics/`: two canonical tree files, redacted run logs, summary, prior Gubbins command record. The trees have no internal numeric support labels.
- `09_RhierBAPS/`: supplied original `fastbap.R` (`hierBAPS`, depth 2, 20 populations).
- `10_statistical_analysis/`, `examples/`: newly created descriptive counting check and actually run synthetic example; not original study scripts.
- `data/`: S1–S8 original Excel files and TSV exports from V2, original NCBI snapshot, derived candidate exclusion list.

See each module README, `reproducibility_gap_audit.tsv`, `v3_source_manifest.tsv` and the Chinese guide for evidence and limitations. Original V2 files (including all 14 scripts and all eight source workbooks) are retained; selected documentation is updated.

## Existing entry points (from V2)

| Module | Entry point / required inputs |
|---|---|
| 01_metadata | `python 01_metadata/metadata_processing.py` — BioSample text export, isolated working directory |
| 02_quality_control | `bash 02_quality_control/run_qc.sh metrics /path/to/fasta_directory` — FASTA assemblies; `bash 02_quality_control/run_qc.sh ani /path/to/ani_workdir` — Brucella_fastANI.xlsx |
| 03_ST8_dating | `bash /path/to/03_ST8_dating/run_ST8_dating.sh` — original VCF, st8.ref.fa, date.csv, 425-gubbins-core.snp.nwk |
| 04_ST8_phylogeography | `bash /path/to/04_ST8_phylogeography/run_ST8_phylogeography.sh full` — 01_primary/timetree.nexus and date.csv; `subsample` — timetree.clean.nwk and date.csv; `replicate cap30_r1` — matching work/sub files; `root-summary mug_full cap30_1` — output folders |
| 05_figures | `bash 05_figures/run_figures.sh Fig1A /path/to/input_dir` — geographic location.xlsx; `Fig3B` — transitions.csv |
| 10_statistical_analysis | `python 10_statistical_analysis/ARG_carriage_summary.py data/machine_readable/S3_ARG_detection_matrix.tsv` — verified descriptive check |
| examples | `python 10_statistical_analysis/ARG_carriage_summary.py examples/example_ARG_matrix.tsv` — verified synthetic example |

The V2 shell entry points were written during organization, not recovered logs. The five clock calibrations retain 8.418e-8, 8.074e-8, 8.770e-8, standard deviation 1.776e-9 where applicable, `--relax 1.0 0.5`, `--covariation`, `--rng-seed 1123`, `--max-iter 10`. The TreeTime wrapper uses a 0.95 maximum posterior region fraction, not a demonstrated equal-tail or Bayesian HPD interval. Geographic downsampling retains the original 30/15 caps and five replicates per cap.

## Important discrepancies and validation limits

1. The actual resistance-screening command calls ResFinder. The supplied fragment does not identify the database variable, and the original summarizer counts matches, rather than choosing a best match. Verify the full workflow, database and curation before asserting the manuscript's ResFinder version and method.
2. IQ-TREE 2.3.3 logs for the two matching species trees record BIC-selected TVM+F+ASC+R3 and 1,000 ultrafast bootstrap replicates. The manuscript reports FastTree/GTR; confirm final figure provenance and revise only documented analyses. The supplied trees lack support labels. Other species and ST8 tree construction are not established.
3. The 131 candidate exclusions are a set difference, not confirmed QC failures. No reasons were inferred. S2 groups 152 genomes as Others; full species mapping remains necessary for independent S7 regeneration.
4. The original metadata parser uses a temporary directory that it deletes; run in isolation. QC script calculates metrics only; GC and FASTA-record counting definitions require verification. ANI reshape does not explicitly aggregate duplicate pairs. The root summary falls back to first confidence row and its even-n median is upper-middle; check original outputs. Missing strip_comments.py remains a dependency. Existing R plotting logic is unmodified (check map name joins, geom_curve curvature and linewidth limits).
5. The original ResFinder command fragment and MLST command are archived as text evidence, not verified runnable workflows. The new counting check ran on the supplied S3 and example; new tree audits are based on direct file parsing. No R or full biological workflow rerun was performed.
6. The previous historical environment and candidate Snippy/helpers are not promoted to final code; verify actual runtime, copyright and redistribution permissions. GUI figures require real data/settings, not invented scripts.

Before release, resolve the outstanding items in the audit, check all data and permissions, verify code and examples, publish the versioned repository and obtain a permanent DOI. Do not claim complete reproducibility or public deposition prematurely.
