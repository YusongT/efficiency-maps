echo "setupATLAS"
setupATLAS

echo "voms-proxy-init -voms atlas"
voms-proxy-init -voms atlas

echo "asetup AnalysisBase,21.2.149,here"
asetup AnalysisBase,21.2.149,here

echo "lsetup panda"
lsetup panda

echo "python submit.py"
python submit.py
