setupATLAS
voms-proxy-init -voms atlas
asetup AnalysisBase,21.2.149,here
lsetup panda

python3 submit.py
