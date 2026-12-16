from Bio import SeqIO
import os
import pandas as pd

folder_path = input("please input your fasta path: ")
out_name = os.path.basename(folder_path)

def calculate_gc(sequence):
    """计算序列的GC含量"""
    if len(sequence) == 0:
        return 0
    gc_count = sum([sequence.count("G"), sequence.count("C")])
    gc_content = (gc_count / len(sequence)) * 100
    return round(gc_content, 2)


def calculate_n50(lengths):
    """计算序列的N50值"""
    sorted_lengths = sorted(lengths, reverse=True)
    total_length = sum(sorted_lengths)
    half_length = total_length / 2

    n50 = None
    current_length = 0
    for length in sorted_lengths:
        current_length += length
        if current_length >= half_length:
            n50 = length
            break

    return n50


def analyze_genomes_gc(folder_path):
    """计算基因组序列的GC含量和序列长度"""
    results = []
    for file in os.listdir(folder_path):
        if file.endswith(".fasta"):
            genome_path = os.path.join(folder_path, file)
            records = SeqIO.parse(genome_path, "fasta")

            gc_values = []
            sequence_lengths = []

            # 将所有序列拼接成一个长序列
            sequences = [str(record.seq) for record in records]
            merged_sequence = "".join(sequences)

            # 计算整个文件的GC含量和序列长度
            gc_values.append(calculate_gc(merged_sequence))
            sequence_lengths.append(len(merged_sequence))

            result = {
                "File": file,
                "GC Content": gc_values[0] if len(gc_values) > 0 else None, #用列表推导式将其转换为单个值
                "Sequence Length": sequence_lengths[0] if len(sequence_lengths) > 0 else None
            }
            results.append(result)

    df = pd.DataFrame(results)
    df.to_csv("genome_gc_analysis_results.csv", index=False)


def analyze_genomes_n50_contigs(folder_path):
    """计算基因组序列的N50值和contigs数量"""
    results = []
    for file in os.listdir(folder_path):
        if file.endswith(".fasta"):
            genome_path = os.path.join(folder_path, file)
            records = SeqIO.parse(genome_path, "fasta")

            n50_values = []
            contigs_counts = []

            # 将所有序列的长度添加到列表中
            lengths = []
            for record in records:
                sequence = str(record.seq)
                length = len(sequence)
                lengths.append(length)

            # 计算N50值和contigs数量
            n50_values.append(calculate_n50(lengths))
            contigs_counts.append(len(lengths))

            result = {
                "File": file,
                "N50": n50_values[0] if len(n50_values) > 0 else None,
                "Contigs Count": contigs_counts[0] if len(contigs_counts) > 0 else None
            }
            results.append(result)

    df = pd.DataFrame(results)
    df.to_csv("genome_n50_contigs_analysis_results.csv", index=False)


# 指定基因组序列文件夹的路径
#folder_path = "path/to/fasta"

# 分别进行GC含量和序列长度、N50和contigs数量的分析
analyze_genomes_gc(folder_path)
analyze_genomes_n50_contigs(folder_path)


#合并结果
# 读取两个CSV文件,运行结束后这两个中间文件可以删掉
df1 = pd.read_csv("genome_n50_contigs_analysis_results.csv")
df2 = pd.read_csv("genome_gc_analysis_results.csv")

# 将两个DataFrame按照第一列（File）进行合并
merged_df = pd.merge(df1, df2, on="File")

# 将第一列设置为索引
merged_df.set_index("File", inplace=True)

# 保存合并后的结果为一个新的CSV文件
merged_df.to_csv(out_name+"_qc_results.csv") ##2.修改result文件名

#删除中间文件
os.remove("genome_n50_contigs_analysis_results.csv")
os.remove("genome_gc_analysis_results.csv")
