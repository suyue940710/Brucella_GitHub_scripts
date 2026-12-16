#!/usr/bin/env python3
"""Revision-stage descriptive check, NOT an original analysis script.
Reads an already curated aggregate matrix; no raw hit screening or acquired-gene inference.
"""
import argparse
import csv
import math

def wilson(x, n):
    z = 1.959963984540054
    p = x / n
    d = 1 + z*z/n
    c = (p + z*z/(2*n))/d
    h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/d
    return max(0, c-h)*100, min(1, c+h)*100

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("matrix", help="TSV with ID, GenBank accession and numeric gene columns")
    args = ap.parse_args()
    with open(args.matrix, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        fields = reader.fieldnames or []
        assert len(fields) == len(set(fields)), "Duplicate column headers"
        assert "GenBank accession" in fields, "Missing accession column"
        genes = [g for g in fields if g not in {"ID", "GenBank accession"}]
        assert genes, "No gene columns"
        rows = list(reader)
    ids = [r["GenBank accession"] for r in rows]
    assert ids and all(ids) and len(ids) == len(set(ids)), "Missing or duplicate accession"
    values = [[int(r[g]) for g in genes] for r in rows]
    assert all(v >= 0 for row in values for v in row), "Negative counts"
    categories = [("All listed genes", list(range(len(genes)))), ("blaOCH-family", [i for i,g in enumerate(genes) if g.startswith("blaOCH-")]), ("Non-blaOCH", [i for i,g in enumerate(genes) if not g.startswith("blaOCH-")])]
    w = csv.writer(__import__("sys").stdout, delimiter="\t", lineterminator="\n")
    w.writerow(["Category", "N", "Positive_genomes", "Distinct_detected_genes", "Genome_gene_occurrences", "Raw_count_sum", "Carriage_pct", "Wilson95_low_pct", "Wilson95_high_pct"])
    for label, idx in categories:
        n = len(rows)
        positive = sum(any(row[i] > 0 for i in idx) for row in values)
        detected = sum(any(row[i] > 0 for row in values) for i in idx)
        occurrences = sum(row[i] > 0 for row in values for i in idx)
        raw_sum = sum(row[i] for row in values for i in idx)
        lo, hi = wilson(positive, n)
        w.writerow([label, n, positive, detected, occurrences, raw_sum, f"{100*positive/n:.2f}", f"{lo:.2f}", f"{hi:.2f}"])

if __name__ == "__main__":
    main()
