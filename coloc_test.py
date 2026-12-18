import os
import properties_test as properties
import subprocess
def run_command(cmd, context=""):
    try:
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error while running: {context}")
        print(f"Command failed: {' '.join(cmd)}")
        raise RuntimeError(f"[{context}] failed.") from e
def run_coloc_loop(gwas_dir, qtl_dir, qtl_format, p12, outfile):
    cmd = ["Rscript", "--vanilla", "./src/common/coloc_loop.R", "-g", gwas_dir, "-q", qtl_dir, "--p12",
           p12, "-o", outfile]
    run_command(cmd, "run_coloc_loop")

if __name__ == '__main__':
    time_stamp = "2026-12-11_17-00"

    destination_folder = f"./tmp/coloc_{time_stamp}/"

    gwas_sumstats_loop_out_dir = destination_folder + "GWAS/"
    qtl_sumstats_gtex_loop_out = destination_folder + "GTEx/"

    result_folder = f"./results/coloc_{time_stamp}/"
    os.makedirs(result_folder, exist_ok=True)

    coloc_loop_out = result_folder + "coloc_gtex_results.txt"

    run_coloc_loop(
        gwas_sumstats_loop_out_dir,
        qtl_sumstats_gtex_loop_out,
        "chr_bp_ref_alt_b38",
        properties.p12,
        coloc_loop_out
    )