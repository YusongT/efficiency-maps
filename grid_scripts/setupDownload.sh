setupATLAS
voms-proxy-init -voms atlas
lsetup rucio

python3 downloadResults.py
