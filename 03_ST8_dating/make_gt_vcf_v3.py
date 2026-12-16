import argparse

ACGT = set("ACGT")
HEADER = ("#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\tFORMAT\t")


def read_ref(path):
    s = []
    with open(path) as fh:
        for line in fh:
            if not line.startswith(">"):
                s.append(line.strip())
    return "".join(s).upper()


def read_names(path, col="Name"):
    rows = [l.rstrip("\n").split(",") for l in open(path) if l.strip()]
    j = rows[0].index(col) if col in rows[0] else 0
    return [r[j] for r in rows[1:]]


def write_fa(path, seq, name="st8_ref"):
    with open(path, "w") as fh:
        fh.write(">%s\n" % name)
        for i in range(0, len(seq), 70):
            fh.write(seq[i:i + 70] + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vcf", required=True)
    ap.add_argument("--ref", required=True)
    ap.add_argument("--names", default=None)
    ap.add_argument("--out", required=True)
    ap.add_argument("--out-ref", required=True)
    args = ap.parse_args()

    ref = list(read_ref(args.ref))
    print("参考长度 %d，N 数 %d" % (len(ref), ref.count("N")))
    want = set(read_names(args.names)) if args.names else None

    keep_idx, keep_names = [], []
    nrec = n_gaponly = n_patched = 0

    fin = open(args.vcf)
    fout = open(args.out, "w")
    for line in fin:
        if line.startswith("##"):
            if line.startswith("##FORMAT"):
                continue
            fout.write(line)
            continue
        if line.startswith("#"):
            samp = line.rstrip("\n").split("\t")[9:]
            for i, n in enumerate(samp):
                if n.startswith("GCA_") and (want is None or n in want):
                    keep_idx.append(i)
                    keep_names.append(n)
            miss = (want - set(keep_names)) if want else set()
            print("VCF 样本列 %d，保留 %d 个 tip" % (len(samp), len(keep_names)))
            if miss:
                print("[warn] date.csv 中 %d 个样本不在 VCF 里：%s" % (len(miss), list(miss)[:5]))
            fout.write('##FORMAT=<ID=GT,Number=1,Type=String,Description="Genotype">\n')
            fout.write(HEADER + "\t".join(keep_names) + "\n")
            continue

        f = line.rstrip("\n").split("\t")
        if len(f) < 10:
            continue
        pos = int(f[1])
        rb = f[3].upper()
        if rb not in ACGT:
            continue
        if ref[pos - 1] != rb:
            ref[pos - 1] = rb
            n_patched += 1

        vals = [f[9 + i] for i in keep_idx]
        alts = sorted({v for v in vals if v in ACGT and v != rb})
        if not alts:
            n_gaponly += 1
            continue
        allele = {rb: "0"}
        for k, a in enumerate(alts, start=1):
            allele[a] = str(k)
        gts = [allele.get(v, ".") for v in vals]
        fout.write("1\t%d\t.\t%s\t%s\t.\t.\t.\tGT\t%s\n"
                   % (pos, rb, ",".join(alts), "\t".join(gts)))
        nrec += 1
    fin.close()
    fout.close()

    write_fa(args.out_ref, "".join(ref))
    print("写出 %s：%d 条记录" % (args.out, nrec))
    print("跳过：仅 gap/N 变异的位点 %d 条" % n_gaponly)
    print("参考被替换的位置：%d 个 -> %s" % (n_patched, args.out_ref))


if __name__ == "__main__":
    main()
