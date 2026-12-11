#! /usr/bin/Rscript --vanilla
#===================================================
# Subset GTEx QTL file for colocalization analysis
#===================================================
suppressPackageStartupMessages({
  library(data.table)
  library(arrow)
  library(argparse)
})




parser <- ArgumentParser()
parser$add_argument("--maf_col", default = "maf")
parser$add_argument("--pval_col", default = "pval_nominal")
parser$add_argument("--snpid_col", default = "variant_id")
parser$add_argument("--beta_col", default = "slope")
parser$add_argument("--beta_sd_col", default = "slope_se")
parser$add_argument("--phenotype_col", default = "phenotype_id")
parser$add_argument("--tss_distance_col", default = "tss_distance")
parser$add_argument("--ma_count_col", default = "ma_count")
parser$add_argument("--radius", default = "2e5")
parser$add_argument("--chr", help="chromosome in chr[CHR] format")
parser$add_argument("--qtl")
parser$add_argument("--tissue")
parser$add_argument("--phenotype")
parser$add_argument("--qtl_type")
parser$add_argument("--eqtl_dir", help="directory path with all eQTL summary stat files")
parser$add_argument("--sqtl_dir", help="directory path with all sQTL summary stat file")
parser$add_argument("--out", "-o")
args <- parser$parse_args()


get_qtl_filename <- function(qtl_dir, tissue, chr = NULL) {
  if (!is.null(chr) && chr != "") {
    pattern <- paste0("^", tissue, "\\.(.*)\\.", chr, "\\.parquet$")
  } else {
    pattern <- paste0("^", tissue, "\\.(.*)\\.parquet$")
  }

  files <- list.files(qtl_dir, pattern = pattern, full.names = FALSE)

  if (length(files) == 0) {
    stop("No matching files found in ", qtl_dir)
  }

  return(files[1])
}

get_haqtl_filename <- function(qtl_dir, chr) {
	pattern <- paste0("^", chr, "\\.(.*)\\.bed$")
	files <- list.files(qtl_dir, pattern = pattern, full.names = FALSE)
  if (length(files) == 0) {
    stop("No matching files found in ", qtl_dir)
  }
  return(files[1])
}

#-------------------------
# read in parquet file
#-------------------------
if (args$qtl_type == "eQTL") {
    qtl_dir <- args$eqtl_dir
	qtl_file <- get_qtl_filename(qtl_dir, args$tissue, args$chr)
	results <- setDT(read_parquet(paste0(qtl_dir, qtl_file)))
} else if (args$qtl_type == "sQTL") {
    qtl_dir <- args$sqtl_dir
	qtl_file <- get_qtl_filename(qtl_dir, args$tissue, args$chr)
	results <- setDT(read_parquet(paste0(qtl_dir, qtl_file)))
}else {
    stop("--qtl_type must be 'eQTL' or 'sQTL'")
}

#----------------------------
# subset qtl results
#----------------------------
results <- results[get(args$phenotype_col) == args$phenotype]

qtl_tss_distance <- results[
    get(args$snpid_col) == args$qtl, 
    get(args$tss_distance_col)
]

radius <- as.integer(args$radius)

results <- results[
    (get(args$tss_distance_col) >= qtl_tss_distance - radius) &
        (get(args$tss_distance_col) <= qtl_tss_distance + radius)
]

#-----------------------------
# prepare output for coloc
#-----------------------------
if (args$qtl_type == "eQTL" || args$qtl_type == "sQTL"){
	# sample size estimated from MAF and MA count
	N <- results[, round(mean(
		(get(args$ma_count_col) / get(args$maf_col)), 
		na.rm = TRUE
		) / 2)
	]
}else{
	stop("--qtl_type must be 'eQTL' or 'sQTL'")
}

if (args$qtl_type == "eQTL" || args$qtl_type == "sQTL"){
	# beta variance from beta SD
	results[, varbeta := get(args$beta_sd_col)^2]

	# rename columns for coloc
	setnames(
		results,
		c(args$pval_col, args$maf_col, args$beta_col, args$snpid_col),
		c("pvalues", "MAF", "beta", "snp")
	)

	results <- results[, .(snp, MAF, beta, varbeta, pvalues)]
}


# write output
if (!is.null(args$out)) {
    if (grepl("[.]Rds$", args$out, ignore.case = TRUE)) {
        out <- args$out
    } else {
        out <- paste0(args$out, ".Rds")
    }
} else {
    out <- paste0(
        "./GTEx_", args$tissue, "_", args$phenotype, "_", args$qtl, ".Rds"
    )
}

output <- list(
    dataset = results,
    metadata = list(
        data_source = "GTEx",
        qtl_type = args$qtl_type,
        variant_id_format = "chr_bp_ref_alt_b38",
        tissue = args$tissue,
        phenotype = args$phenotype,
        lead_gwas_qtl = args$qtl,
        type = "quant",
        N = N
    )
)

saveRDS(output, file = args$out)
