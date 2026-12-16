# Study data and provenance

The original eight supplementary workbooks supplied on 2026-12-16 are retained byte-for-byte under `supplementary_tables/`. `machine_readable/` contains UTF-8 TSV exports of the nonempty main tables, omitting title rows and empty worksheets. Merged values in S1 and S7 are expanded only within their actual merged ranges. No original values or taxonomy assignments were changed. `source_manifest.tsv` maps the original filenames, export paths, row counts and source hashes. The original NCBI assembly summary snapshot remains in this directory.

| File | Role | Rows |
|---|---|---:|
| S1 | QC thresholds; reference accession versions incomplete | 26 |
| S2 | Final accession/metadata table; `Species` groups 152 genomes as Others, so full species-by-accession mapping is still needed | 1667 |
| S3 | Raw ARG detection matrix; 33 gene columns, 31 nonzero gene columns | 1667 |
| S4 | Expected clock-model results, not TreeTime input | 5 |
| S5 | ST8 metadata | 425 |
| S6 | Expected full and subsampling reconstruction summaries, not individual transition tables | 11 |
| S7 | Species/ST/source summary (41 rows, 1667 genomes total) | 41 |
| S8 | Five carbapenemase-positive genomes and reported assembly evidence | 5 |

S2 and S3 match by the versioned GenBank accession (not row number or ID). S2 is now static, with no external workbook links or formulas. Source unknown = 326. S5 accessions all match S2 with corresponding year, location and ST8 species/type. S8 accessions and target gene detections match S2/S3. The reported assembly evidence and taxonomy in S8 were retained, not independently verified here.

`S3_ARG_presence_absence.tsv` is a newly derived analysis convenience file: all positive values become 1, zeros remain 0. The original matrix is retained unchanged (three cells have value 2). Recount: 102 genomes positive for any listed gene; 77 for blaOCH; 33 for non-blaOCH. Non-blaOCH is not equivalent to acquired ARG. `S5_date_candidate.csv` is a newly exported candidate with Name, Date, location columns for TreeTime; check against the actual date.csv used in the analysis and tree labels before running. S4/S6/S7/S8 summaries are comparison/expected outputs, not independent evidence of complete reproduction. S6 retains source probability header terminology; the manuscript should distinguish marginal ancestral-state probabilities from Bayesian posterior claims.

No actual VCF, FASTA, tree, raw BioSample record export, exclusion log, full ANI results, ResFinder raw hit files or per-route transitions were provided in this update. The original NCBI summary is not the QC exclusion list. No unverified excluded-accession list is generated.

## V3 update
The two species tree files and their logs are now included under `../08_phylogenomics/`. `machine_readable/Excluded_accessions_candidate.tsv` is a set difference of the 1,798 unique accession IDs in the supplied NCBI snapshot and the 1,667 final S2 records. All S2 IDs occur in the snapshot. The 131 listed IDs are NOT independently verified QC failures; collection-date exclusions or other decisions cannot be distinguished without original records. The list is newly derived, and no exclusion reason was assigned.
