# coloc_qtl: A Comprehensive Automated Pipeline for GWAS–QTL Data Processing and Colocalization Analysis

## Introduction
**coloc_qtl** is a collection of scripts for easy colocalization analysis automation using Genome-wide a study (GWAS) summary statistics from European-ancestry (EUR) populations (GRCh38/hg38), quantitative trait loci (QTL) summary statistics from Genotype Tissue Expression Project (GTEx) (https://www.gtexportal.org/home/aboutGTEx), and phenotype data.

## Installation
1. Clone this repository: (Help: [Cloning a Repositoty](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository))
```
git clone https://github.com/fardolab/coloc_qtl.git
```

2. Navigate to the project root directory (Replace /path/to/coloc_qtl with the actual path):
```
cd /path/to/coloc_qtl
```


3. Install necessary Python and R packages by running below commands (one-time setup):

```
pip install -r ./requirements/requirements_python.txt
```

```
Rscript -e '
required <- readLines("./requirements/requirements_r.txt")

installed <- rownames(installed.packages())

missing <- setdiff(required, installed)

if (length(missing)) {
	install.packages(missing, repos = "https://cloud.r-project.org")
}
'
```

4. Download and place three input data in your preferred directory:
   
	a) GWAS summary statistics (EUR; GRCh38/hg38) in .csv, .tsv, .txt, .txt.gz or .tsv.gz format

	b) GTEx Analysis v8 eQTL and/or sQTL summary statistics (EUR). You can download these at https://www.gtexportal.org/home/downloads/adult-gtex/qtl. (You will need both significant QTLs and all QTL summary statistics for whatever tissues you're interested in.)

	c) Phenotype file in .csv, .tsv, .txt or .pheno format


5. Add appropriate values to the variables listed in ./properties.py, and run the following command to execute coloc_qtl:
```
   python3 ./coloc_qtl.py.

```
6. After execution, the results will be saved in the ./results/coloc_[timestamp]/ directory.
   
## License

WIP


If you have specific questions about coloc_qtl, please reach out at inori.tsuchiya@uky.edu
