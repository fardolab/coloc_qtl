#!/bin/bash

set -euo pipefail
if [ ! -f "./data/snp_reference.txt" ]; then
	# Download directory
	mkdir -p ./data

	# 1. Download dbSNP bigBed file
	wget -nc \
		http://hgdownload.soe.ucsc.edu/gbdb/hg38/snp/dbSnp153Common.bb

	# 2. Download UCSC bigBedToBed utility
	wget -nc \
		https://hgdownload.soe.ucsc.edu/admin/exe/linux.x86_64/bigBedToBed

	# 3. Make executable
	chmod +x bigBedToBed

	# 4. Convert bigBed to BED
	./bigBedToBed dbSnp153Common.bb dbSNPCommon.bed

	# 5. Generate SNP reference list
	Rscript ./src/common/write_dbsnp_common_list.R \
		-f dbSNPCommon.bed \
		-o ./data/snp_reference.txt

	echo "SNP reference generation completed!"
fi