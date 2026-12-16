#!/usr/bin/env bash
# Reorganized from the uploaded Word command record; not an original execution log.
# Run in an isolated directory containing the recorded input basenames.
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
export TREETIME_CI_FRACTION=0.95
# VCF preparation
python "$here/make_gt_vcf_v3.py" \
  --vcf ST8-1123/gubbins.summary_of_snp_distribution.vcf \
  --ref st8.ref.fa --names date.csv \
  --out st8.gt.vcf --out-ref st8.ref.patched.fa

# 01_primary
python "$here/treetime95.py" \
  --tree 425-gubbins-core.snp.nwk \
  --aln st8.gt.vcf --vcf-reference st8.ref.patched.fa \
  --dates date.csv \
  --confidence --time-marginal only-final \
  --rng-seed 1123 --max-iter 10 \
  --clock-rate 8.418e-8 --clock-std-dev 1.776e-9 \
  --outdir 01_primary

# 02_rate_lower
python "$here/treetime95.py" \
  --tree 425-gubbins-core.snp.nwk \
  --aln st8.gt.vcf --vcf-reference st8.ref.patched.fa \
  --dates date.csv \
  --confidence --time-marginal only-final \
  --rng-seed 1123 --max-iter 10 \
  --clock-rate 8.074e-8 --clock-std-dev 1.776e-9 \
  --outdir 02_rate_lower

# 03_rate_upper
python "$here/treetime95.py" \
  --tree 425-gubbins-core.snp.nwk \
  --aln st8.gt.vcf --vcf-reference st8.ref.patched.fa \
  --dates date.csv \
  --confidence --time-marginal only-final \
  --rng-seed 1123 --max-iter 10 \
  --clock-rate 8.770e-8 --clock-std-dev 1.776e-9 \
  --outdir 03_rate_upper

# 04_relaxed
python "$here/treetime95.py" \
  --tree 425-gubbins-core.snp.nwk \
  --aln st8.gt.vcf --vcf-reference st8.ref.patched.fa \
  --dates date.csv \
  --confidence --time-marginal only-final \
  --rng-seed 1123 --max-iter 10 \
  --clock-rate 8.418e-8 --clock-std-dev 1.776e-9 \
  --relax 1.0 0.5 \
  --outdir 04_relaxed

# 05_unconstrained
python "$here/treetime95.py" \
  --tree 425-gubbins-core.snp.nwk \
  --aln st8.gt.vcf --vcf-reference st8.ref.patched.fa \
  --dates date.csv \
  --confidence --covariation --time-marginal only-final \
  --rng-seed 1123 --max-iter 10 \
  --outdir 05_unconstrained
