echo "setupATLAS"
setupATLAS

echo "voms-proxy-init -voms atlas"
voms-proxy-init -voms atlas

echo "asetup AnalysisBase,21.2.149,here"
asetup AnalysisBase,21.2.149,here

#python3 gives error: Fatal Python error: Py_Initialize: Unable to get the locale encoding
#ModuleNotFoundError: No module named 'encodings'
