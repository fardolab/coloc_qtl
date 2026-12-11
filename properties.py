#A file path to your gwas summary statistics file
gwas_sumstats = "/home/its225/seagate1/gazelle_backup/lmsh224/projects/np_phewas/shared/summary_stats_new/hs_Shade_2024.csv"


# Extract_variant_ids args 
#SNP column name in gwas_sumstats
snp_col = "MarkerName"
#Format that the SNP IDs are in in gwas_sumstats. Default is rsID. Options are rsID, chr_bp_ref_alt, or chr_bp_ref_alt_b38
snp_format = "rsID"
#Chromosome column in gwas_sumstats. Values should be formatted as \"[chr]\" or \"chr[chr]\"
chrom_col = "chr"
#P-value column in gwas_sumstats
pval_col = "P.value"
#Optional maximum pval threshold for GWAS variants
max_pval = "1e-5"


# Subset_snp_list args
#The path to the file with SNP info output from ./src/common/write_dbsnp_common_list.R. 
#Replace the below path ("data/snp_reference.txt") if you changed the default output path in write_dbsnp_common_list.R
ref_file = "./data/snp_reference.txt"

# find_qtls_gtex args
#The directory path with GTEx significant eQTLs
eqtl_dir_gtex = "/home/its225/seagate1/gazelle_backup/data_global/GTEx/GTEx_Analysis_v8_QTLs/GTEx_Analysis_v8_eQTL_Eur/eqtls/"
#The directory path with GTEx significant sQTLs
sqtl_dir_gtex = "/home/its225/seagate1/gazelle_backup/data_global/GTEx/GTEx_Analysis_v8_QTLs/GTEx_Analysis_v8_sQTL_Eur/GTEx_Analysis_v8_sQTL_EUR/"
#Number of threads to use for looking up significant QTLs
pool = "1"


# qtl_sumstats_gtex_loop args
#Radius (basepairs) around top QTL to keep in subset, default = 2e5(200k)
radius = "2e5"
#The directory path with GTEx all eQTL results
eqtl_all_dir_gtex = "/home/its225/seagate1/gazelle_backup/data_global/GTEx/GTEx_Analysis_v8_QTLs/GTEx_Analysis_v8_EUR_eQTL_all_associations/"
#The directory path with GTEx all sQTL results
sqtl_all_dir_gtex = "/home/its225/seagate1/gazelle_backup/data_global/GTEx/GTEx_Analysis_v8_QTLs/GTEx_Analysis_v8_EUR_sQTL_all_associations/"

# gwas_sumstats_loop args
# MAF column in gwas_sumstats 
maf_col = "Freq1"
# Beta column in gwas_sumstats 
beta_col = "Effect"
# Beta variance column in gwas_sumstats 
betavar_col = ""
# Beta SE column in gwas_sumstats 
betasd_col = "StdErr"
# The path to the text file with individual phenotype data
phenotype_file = "/home/its225/seagate1/gazelle_backup/lmsh224/projects/np_phewas/shared/nacc_rosmap_act_np_dichotomized.pheno"
# Type of GWAS phenotype, 'cc' (case/control) or 'quant' (quantitative)
phenotype_type = "cc"
# Phenotype column (if phenotype_file used) or phenotype name
phenotype_col = "hs"
# Case proportion (if phenotype_type = 'cc')
case_prop = ""
# Phenotype SD (if phenotype_type = 'quant')
phenotype_sd = ""
# String for missing values in phenotype_file
phenotype_na_string = "NA"
# GWAS sample size (could use pandas)
N = ""

# coloc_loop args
# Prior probability a variant is associated with both GWAS and QTL phenotypes
p12 = "1e-5"