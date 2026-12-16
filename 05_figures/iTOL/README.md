# iTOL annotation extracts (not complete figure projects)

The two supplied macro-enabled editor workbooks were inspected without running VBA. Only columns E–H (node ID, node label, color and category) were exported; editor account details, hyperlinks and macros are not redistributed. The original node identifiers and colors are preserved exactly.

- `B_melitensis_colored_ranges.tsv`: 834 rows, colored ranges, labels 1–7. These labels are supplied annotations, not independently verified RhierBAPS assignments. Original tree name: `Brucella_melitensis.treefile`.
- `B_abortus_host_color_strip.tsv`: 385 rows, color strip, dataset label Host, legend color #1B0C72. Original tree name: `Brucella_ abortus.treefile`.
- `annotation_audit.tsv`: two special node names (`Reference`, `Outgroup`) in each workbook and the two accession-level host discrepancies for B. abortus. No guessed mapping or recoding has been applied.

These TSVs are annotation tables, not native iTOL dataset exports. Use the actual matching tree and iTOL editor/import template to recreate the tracks; validate node names before loading. Other tracks (ST, year, geography, etc.), complete tree files and final iTOL project settings were not supplied. The two original XLSM files should be kept privately as provenance.

## V3 update
The original matching trees are now supplied in `../../08_phylogenomics/trees/`. The two pairs of tree files are byte-identical; every annotation ID matches a tip (834/834 and 385/385). `tree_match_audit.tsv` documents the result. Mapping Reference/Outgroup to accessions, the two host label discrepancies, other annotation tracks, and final GUI settings remain unresolved.
