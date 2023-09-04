
import os
import sys

pathN='result_ttHbb/finely_binned/'
fileNs=['PFlow_finely_eff_vs_eta.root','PFlow_finely_eff_vs_tw.root','PFlow_finely_eta_vs_pt_cont.root','PFlow_finely_eff_vs_pt.root','PFlow_finely_eta_vs_pt.root']
#,'PFlow_finely_pass.root,'PFlow_finely_total.root'
for fileN in fileNs:
	fullPath=pathN+fileN
	command='python3 validation.py '+fullPath
	print(command)
	os.system(command)
