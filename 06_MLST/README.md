# MLST

`MLST_command.txt` is the original supplied command record, not a verified executable workflow. It specifies `--scheme brucella` and 300 parallel tasks. The manuscript reports MLST 2.15.1 and BruMLSA9; the command establishes the scheme identifier, not the software/database version. The original parallel append to a shared file may mix lines and `ls` may include non-FASTA files; do not rerun it blindly. Recover `mlst_output.txt`, `mlst_output.log`, software version, database snapshot and input file list. The S2 and S7 tables preserve the final reported ST values.
