#! /usr/bin/Rscript --vanilla
suppressPackageStartupMessages({
  library(data.table)
  library(argparse)
})


parser <- ArgumentParser()
parser$add_argument("-g", "--gwas_dir")
parser$add_argument("-q", "--qtl_dir")
parser$add_argument("--qtl_format")
parser$add_argument("--p12", default = "1e-5")
parser$add_argument("-o", "--out_file")
args <- parser$parse_args()

gwas_files <- list.files(args$gwas_dir)
qtl_files <- list.files(args$qtl_dir)

for (gf in gwas_files) {
    path <- paste0(args$gwas_dir, gf)
    gwas <- readRDS(path)
    qtls <- qtl_files[grep(gwas$metadata$qtl, qtl_files)]
    for (qf in qtls) {
        cmd_args <- c(
            "-g", path, 
            "-q", paste0(args$qtl_dir, qf), 
            "-o", args$out_file,
            "--p12", args$p12
        )
        
        system(
            paste0(
                "Rscript --vanilla src/common/coloc.R ", 
                paste(cmd_args, collapse = " ")
            )
        )
    }
}

dt <- fread(args$out_file)
dt_unique <- unique(dt)
fwrite(dt_unique, file = args$out_file)




