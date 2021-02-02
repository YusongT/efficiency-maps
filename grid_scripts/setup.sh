setupATLAS
voms-proxy-init -voms atlas
asetup AnalysisBase,21.2.121,here
lsetup panda

python submit.py
