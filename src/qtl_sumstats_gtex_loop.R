#! /usr/bin/Rscript --vanilla
#===================================================
# Subset GTEx QTL file for colocalization analysis
#===================================================
suppressPackageStartupMessages({
  library(data.table)
  library(arrow)
  library(argparse)
  library(magrittr)
})




parser <- ArgumentParser()
# properties of file with top QTLs for each phenotype(or peak)&tissue combo
parser$add_argument("--qtl_file", "-q", help="a file that contains topQTLs per phenotype_id")
parser$add_argument("--qtl_col", default = "variant_id")
parser$add_argument("--chr_col", default = "chr")
parser$add_argument("--tissue_col", default = "tissue")
parser$add_argument("--qtl_type_col", default = "qtl_type")

# properties of QTL analysis summary stats files
parser$add_argument("--maf_col", default = "maf")
parser$add_argument("--pval_col", default = "pval_nominal")
parser$add_argument("--snpid_col", default = "variant_id")
parser$add_argument("--beta_col", default = "slope")
parser$add_argument("--beta_sd_col", default = "slope_se")
parser$add_argument("--phenotype_col", default = "phenotype_id")
parser$add_argument("--tss_distance_col", default = "tss_distance")
parser$add_argument("--ma_count_col", default = "ma_count")

parser$add_argument(
    "--radius", 
    default = "2e5", 
    help = "radius (basepairs) around top QTL to keep in subset, default = 200k"
)
parser$add_argument("--eqtl_dir", help="directory path with all eqtl summary stats")
parser$add_argument("--sqtl_dir", help="directory path with all sqtl summary stats")
parser$add_argument("--out_prefix", "-o")
args <- parser$parse_args()
is_haqtl <- as.logical(args$is_haqtl)


#--------------------------------------------------------------------
# QTL file that contains topQTLs per phenotype_id 
#--------------------------------------------------------------------
qtls <- fread(args$qtl_file)

if (is.integer(qtls[[args$chr_col]])) {
    qtls[, "chr" := paste0("chr", get(args$chr_col))]
} else {
    setnames(qtls, args$chr_col, "chr")
}

#collects all the args names that is not NULL, and exclude the ones that are listed below
# loop
append_if_not_null <- function(cmd, arg) {
    if (!is.null(args[[arg]])) {
        cmd <- c(cmd, paste0("--", arg), args[[arg]])
    }
    return(cmd)
}
#Exclude the ones that are listed below from the cmd

script_args <- names(args)[
!(names(args) %in% c(
	"qtl_file", "qtl_col", "chr_col", "tissue_col", 
	"qtl_type_col", "out_prefix"
))
]



cmd_args_base <- vector(mode = "character")
for (arg in script_args) {
    cmd_args_base <- append_if_not_null(cmd_args_base, arg)
}

for (i in 1:nrow(qtls)) {
    qtli <- qtls[i]
    qtl <- qtli[[args$qtl_col]]
    tissue <- qtli[[args$tissue_col]]
    phenotype <- qtli[[args$phenotype_col]]
    cmd_args <- c(
        cmd_args_base,
        "--qtl", qtl,
        "--tissue", tissue,
        "--phenotype", phenotype,
        "--qtl_type", qtli[[args$qtl_type_col]],
        "--chr", qtli[["chr"]],
        "--out",
        paste0(args$out_prefix, tissue, "_", phenotype, "_", qtl, ".Rds")
    )
    
    system(
        paste(
            "Rscript --vanilla src/qtl_sumstats_gtex.R",
            paste(cmd_args, collapse = " ")
        )
    )
}