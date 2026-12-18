#! /usr/bin/python3
import sys
import os
import subprocess
from datetime import datetime
import properties
#try:
#    import properties_test as properties
#except ImportError:
#    import properties

def update_properties_internal_value(variable, new_value):
    done = False
    while done == False:
        try:
            with open("properties.py", "r") as f:
                lines = f.readlines()
            for i in range(len(lines)):
                if variable in lines[i]:
                    lines[i] = f"{variable} = \"{new_value}\"\n"
            with open("properties.py", "w") as f:
                f.writelines(lines)
            print(f"Assigned a new value:{new_value} to {variable} in properties.py")
            return
        except Excecution as e:
            input("Please save/close properties.py. Then, hit any key to continue")

def run_command(cmd, context=""):
    try:
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error while running: {context}")
        print(f"Command failed: {' '.join(cmd)}")
        raise RuntimeError(f"[{context}] failed.") from e
        
def append_if_not_none(cmd, new_cmd, cmd_argument):
    if cmd_argument:
        cmd = cmd + [new_cmd, cmd_argument]
    return cmd

def run_extract_variant_ids(
        gwas_sumstats, out_file, snp_col=None, chrom_col=None, snp_format=None, 
        pval_col=None, max_pval=None):
    
    cmd = ["Rscript", "--vanilla", "./src/common/extract_variant_ids.R", 
           "-f", gwas_sumstats, "-o", out_file]
    cmd = append_if_not_none(cmd, "--snp_col", snp_col)
    cmd = append_if_not_none(cmd, "--chrom_col", chrom_col)
    cmd = append_if_not_none(cmd, "--snp_format", snp_format)
    cmd = append_if_not_none(cmd, "--pval_col", pval_col)
    cmd = append_if_not_none(cmd, "--max_pval", max_pval)
    run_command(cmd, "run_extract_variant_ids")

def run_subset_snp_list(ref_file, query_file, snp_format, out):
    cmd = ["Rscript", "--vanilla", "./src/common/subset_snp_list.R", "-r", ref_file, 
           "-q", query_file, "-o", out]
    cmd = append_if_not_none(cmd, "--snp_format", snp_format)
    run_command(cmd, "run_subset_snp_list")

def run_gwas_sumstats_loop(
        gwas_results, out_pref, qtl_file, qtl_format, qtl_id_col, qtl_chr_col, 
        snp_file, 
        radius, snp_format, maf_col, pval_col, snpid_col, beta_col, betavar_col, 
        betasd_col, phenotype_file, phenotype_type, phenotype_col, case_prop,
        phenotype_sd, phenotype_na_string, N):
    
    cmd = ["Rscript", "--vanilla", "./src/common/gwas_sumstats_loop.R", 
           "-r", gwas_results, 
           "--qtl_file", qtl_file, "--qtl_format", qtl_format, "--qtl_id_col", 
           qtl_id_col, "--qtl_chr_col", qtl_chr_col, "--snp_file", snp_file,
           "--radius", radius, "--snp_format", snp_format, "-o", out_pref]
    cmd = append_if_not_none(cmd, "--maf_col", maf_col)
    cmd = append_if_not_none(cmd, "--pval_col", pval_col)
    cmd = append_if_not_none(cmd, "--snpid_col", snpid_col)
    cmd = append_if_not_none(cmd, "--beta_col", beta_col)
    cmd = append_if_not_none(cmd, "--betavar_col", betavar_col)
    cmd = append_if_not_none(cmd, "--betasd_col", betasd_col)
    cmd = append_if_not_none(cmd, "--phenotype_file", phenotype_file)
    cmd = append_if_not_none(cmd, "--phenotype_type", phenotype_type)
    cmd = append_if_not_none(cmd, "--phenotype_col", phenotype_col)
    cmd = append_if_not_none(cmd, "--case_prop", case_prop)
    cmd = append_if_not_none(cmd, "--phenotype_sd", phenotype_sd)
    cmd = append_if_not_none(cmd, "--phenotype_na_string", phenotype_na_string)
    cmd = append_if_not_none(cmd, "--N", N)
    run_command(cmd, "run_gwas_sumstats_loop")

def run_coloc_loop(gwas_dir, qtl_dir, qtl_format, p12, outfile):
    cmd = ["Rscript", "--vanilla", "./src/common/coloc_loop.R", "-g", gwas_dir, "-q", qtl_dir, "--p12",
           p12, "-o", outfile]
    run_command(cmd, "run_coloc_loop")


# GTEx functions
def run_find_qtls_gtex(infile, outfile, pool, eqtl_dir=None, sqtl_dir=None):
    cmd = ["python3", "./src/find_qtls_gtex.py", infile, "-o", outfile, "--eqtl_dir", 
           eqtl_dir, "--sqtl_dir", sqtl_dir, "-p", pool]
    run_command(cmd, "run_find_qtls_gtex")

def run_tidy_qtls_gtex(infile, outfile):
    cmd = ["Rscript", "--vanilla", "./src/tidy_qtls_gtex.R", "-f", infile, "-o", outfile]
    run_command(cmd, "run_tidy_qtls_gtex")

def run_qtl_sumstats_gtex_loop(infile, outfile, radius, eqtl_dir=None, sqtl_dir=None):
    cmd = ["Rscript", "--vanilla", "./src/qtl_sumstats_gtex_loop.R", "-q", infile, "-o", outfile,
           "--radius", radius, "--eqtl_dir", eqtl_dir, "--sqtl_dir", sqtl_dir]
    run_command(cmd, "run_qtl_sumstats_gtex_loop")


if __name__ == '__main__':
    try:
        print("Starting coloc_qtl pipeline...")
        print("\n[1/6] Validating GWAS summary statistics...")
        gwas_sumstats = properties.gwas_sumstats
        valid_path = False
        while valid_path == False:
            try:
                with open(gwas_sumstats, 'r') as fp:
                    for count, line in enumerate(fp):
                        valid_path = True
                        pass
            except (TypeError, IOError):
                gwas_sumstats = input("gwas_sumstats file not found. Please enter the path again: ")
                update_properties_internal_value("gwas_sumstats", gwas_sumstats)
        
 
        #directory for coloc_qtl output
        time_stamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
        destination_folder = f"./tmp/coloc_{time_stamp}/"
        if not os.path.exists(os.path.split(destination_folder)[0]):
            os.makedirs(os.path.split(destination_folder)[0])

        if count > 10e4 and not properties.max_pval:
            valid_choice = False
            while valid_choice == False:
                user_choice = input("Warning, your GWAS sumstats file has >10,000 variants and no value is set to max_pval (in properties.py). "
                         "\nThis will lead to every variant in the file being checked for QTL activity, even if it is not associated with the GWAS phenotype."
                         "\nIf this was intentional, do you want to set max_pval to 1? (y/n): ")
                user_choice = user_choice.strip()
                if user_choice.lower() in ["y","n"]:
                    if user_choice.lower() == "y":
                        update_properties_internal_value("max_pval", "1")
                    break
            else:
                print("Invalid input. Please enter y or n")
        
        if not os.path.exists("./data/snp_reference.txt"):
            subprocess.run(
                ["bash", "./src/common/generate_snp_ref.sh"],
                check=True
            )
        ref_file = "./data/snp_reference.txt"
        
        print("[2/6] Performing QC and filtering of GWAS variants...")
        extract_variant_ids_out = destination_folder + "gwas_snp_list.csv"
        run_extract_variant_ids(
            gwas_sumstats, extract_variant_ids_out, properties.snp_col,
            properties.chrom_col, properties.snp_format, properties.pval_col, properties.max_pval
        )
        
        subset_snp_list_out = destination_folder + "gwas_subset_snp_list.csv"
        run_subset_snp_list(ref_file, extract_variant_ids_out, properties.snp_format,
                            subset_snp_list_out)
        
        gwas_sumstats_loop_out_dir = destination_folder + "GWAS/"
        if not os.path.exists(gwas_sumstats_loop_out_dir):
            os.makedirs(gwas_sumstats_loop_out_dir)

      

        print("[3/6] Identifying GTEx QTL associations...")
        find_qtls_gtex_out = destination_folder + "qtls_gtex.txt"
        run_find_qtls_gtex(subset_snp_list_out, find_qtls_gtex_out, properties.pool,
                           properties.eqtl_dir_gtex, properties.sqtl_dir_gtex)
        
        print("[4/6] Preparing GTEx QTL summary statistics for colocalization analysis...")
        tidy_qtls_gtex_out = destination_folder + "qtls_gtex_tidy.txt"
        run_tidy_qtls_gtex(find_qtls_gtex_out, tidy_qtls_gtex_out)
        
        
        qtl_sumstats_gtex_loop_out = destination_folder + "GTEx/"
        if not os.path.exists(qtl_sumstats_gtex_loop_out):
            os.makedirs(qtl_sumstats_gtex_loop_out)
        
        run_qtl_sumstats_gtex_loop(
            tidy_qtls_gtex_out, qtl_sumstats_gtex_loop_out,
            properties.radius, properties.eqtl_all_dir_gtex, properties.sqtl_all_dir_gtex
        )
        
        print("[5/6] Preparing GWAS data for colocalization analysis...")
        run_gwas_sumstats_loop(
            gwas_sumstats, gwas_sumstats_loop_out_dir + "gwas",
            tidy_qtls_gtex_out, "chr_bp_ref_alt_b38",
            "variant_id", "chr", ref_file, properties.radius, properties.snp_format,
            properties.maf_col, properties.pval_col, properties.snp_col, properties.beta_col,
            properties.betavar_col, properties.betasd_col, properties.phenotype_file,
            properties.phenotype_type, properties.phenotype_col, properties.case_prop,
            properties.phenotype_sd, properties.phenotype_na_string, properties.N
        )
        
        print("[6/6] Running colocalization analysis...")
        result_folder = f"./results/coloc_{time_stamp}/"
        if not os.path.exists(os.path.split(result_folder)[0]):
            os.makedirs(os.path.split(result_folder)[0])
        coloc_loop_out = result_folder + "coloc_gtex_results.txt"
        run_coloc_loop(gwas_sumstats_loop_out_dir, qtl_sumstats_gtex_loop_out,
                       "chr_bp_ref_alt_b38", properties.p12, coloc_loop_out)
        
      
        print(f"\nExecution successfully completed!\nPlease check your results at {result_folder}/coloc_gtex_results.txt")
        
    except Exception as e:
        print(f"Execution faild: {e}")
        import traceback
        traceback.print_exc()
