library(phytools)
library(ape)
library(rhierbaps)


snp.matrix <- load_fasta("all_SP.aln")
hb.results <- hierBAPS(snp.matrix, max.depth = 2, n.pops = 20, quiet = TRUE)
##head(hb.results$partition.df)
write.csv(hb.results$partition.df, file="FastBaps.csv")
