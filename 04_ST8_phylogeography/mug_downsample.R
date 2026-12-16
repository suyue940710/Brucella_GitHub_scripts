# Build spatially-balanced subsamples of the dated tree for mugration robustness.
# Input: ../timetree.clean.nwk (comment-free newick, produced by strip_comments.py)
suppressMessages(library(ape))

tree <- read.tree("../timetree.clean.nwk")
if (inherits(tree, "multiPhylo")) tree <- tree[[1]]
cat(sprintf("tree: tips=%d  rooted=%s  totalBL=%.1f\n",
            length(tree$tip.label), is.rooted(tree), sum(tree$edge.length)))

meta <- read.csv("../date.csv", stringsAsFactors = FALSE)
meta$location <- trimws(meta$location)
meta <- meta[meta$Name %in% tree$tip.label, ]
cat(sprintf("meta matched=%d / %d tree tips\n", nrow(meta), length(tree$tip.label)))
cat("top countries:\n"); print(head(sort(table(meta$location), decreasing = TRUE), 8))

dir.create("sub", showWarnings = FALSE)
caps <- c(30, 15)
nrep <- 5
log_lines <- c("cap,rep,n_tips,n_countries,file")

for (cap in caps) {
  for (r in 1:nrep) {
    set.seed(1123 + 100 * cap + r)
    keep <- unlist(lapply(split(meta$Name, meta$location), function(x) {
      if (length(x) <= cap) x else sample(x, cap)
    }), use.names = FALSE)
    drop <- setdiff(tree$tip.label, keep)
    tr <- drop.tip(tree, drop)
    tag <- sprintf("cap%d_r%d", cap, r)
    write.tree(tr, file = file.path("sub", paste0(tag, ".nwk")), digits = 10)
    sub <- meta[meta$Name %in% tr$tip.label, c("Name", "Date", "location")]
    write.csv(sub, file = file.path("sub", paste0(tag, ".csv")), row.names = FALSE, quote = FALSE)
    log_lines <- c(log_lines, sprintf("%d,%d,%d,%d,%s", cap, r, length(tr$tip.label),
                                      length(unique(sub$location)), tag))
    cat(sprintf("%-10s tips=%3d countries=%2d\n", tag, length(tr$tip.label), length(unique(sub$location))))
  }
}
writeLines(log_lines, "sub/subsample_log.csv")
cat("done\n")
