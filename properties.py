#A file path to your gwas summary statistics file
gwas_sumstats = ""

# Extract_variant_ids args 
#SNP column name in gwas_sumstats(could use panda instead)
snp_col = ""
#Format of the SNP IDs in gwas_sumstats. Default is rsID. Options are rsID, chr_bp_ref_alt, or chr_bp_ref_alt_b38(could use panda instead)
snp_format = "rsID"
#Chromosome column in gwas_sumstats. Values should be formatted as \"[chr]\" or \"chr[chr]\"(could use panda instead)
chrom_col = "chr"
#P-value column in gwas_sumstats(could use panda instead)
pval_col = ""
#Optional maximum pval threshold for GWAS variants
max_pval = ""


# Subset_snp_list args
#The path to the file with SNP info output from ./src/common/write_dbsnp_common_list.R. 
ref_file = "./data/snp_list.txt"

# find_qtls_gtex args
#The directory path with GTEx significant eQTLs
eqtl_dir_gtex = ""
#The directory path with GTEx significant sQTLs
sqtl_dir_gtex = ""
#Number of threads to use for looking up significant QTLs
pool = "1"


# qtl_sumstats_gtex_loop args
#Radius (basepairs) around top QTL to keep in subset, default = 2e5(200k)
radius = "2e5"
#The directory path with GTEx all eQTL results
eqtl_all_dir_gtex = ""
#The directory path with GTEx all sQTL results
sqtl_all_dir_gtex = ""


# find_qtls_rosmap args
# The directory path with ROSMAP significant eQTLs
eqtl_dir_rosmap = ""
# The directory with ROSMAP significant mQTLs
mqtl_dir_rosmap = ""


# qtl_sumstats_rosmap args
# The directory path with ROSMAP all eQTL results
eqtl_all_rosmap_dir = ""
# The directory path with ROSMAP all mQTLs results
mqtl_all_rosmap_dir = ""

# find_qtls_topmed args
# The directory path with TOPMed significant eQTLs
eqtl_dir_topmed = "./data/topmed_qtl/"

# qtls_sumstats_topmed_loop args
# The directory path with TOPMed all eQTL results
eqtl_all_dir_topmed =""

# gwas_sumstats_loop args
# MAF column in gwas_sumstats (could use pandas)
maf_col = ""
# Beta column in gwas_sumstats (could use pandas)
beta_col = ""
# Beta variance column in gwas_sumstats (could use pandas)
betavar_col = ""
# Beta SE column in gwas_sumstats (could use pandas)
betasd_col = ""
# The path to the text file with individual phenotype data
phenotype_file = ""
# Type of GWAS phenotype, 'cc' (case/control) or 'quant' (quantitative)
phenotype_type = ""
# Phenotype column (if phenotype_file used) or phenotype name
phenotype_col = ""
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