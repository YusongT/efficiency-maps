
import os
import sys

#path name
pathN='result_ttHbb_PhH713/'
fiNs=['PFlow_calibration_eff_vs_eta.root','PFlow_calibration_eff_vs_tw.root','PFlow_calibration_eta_vs_pt_cont.root','PFlow_calibration_eff_vs_pt.root','PFlow_calibration_eta_vs_pt.root']
fiNs_finely=['PFlow_finely_eff_vs_eta.root','PFlow_finely_eff_vs_tw.root','PFlow_finely_eta_vs_pt_cont.root','PFlow_finely_eff_vs_pt.root','PFlow_finely_eta_vs_pt.root']
for i in range(len(fiNs)):
	fiNs[i]="calibration_binned/"+fiNs[i]
for i in range(len(fiNs_finely)):
	fiNs_finely[i]="finely_binned/"+fiNs_finely[i]
#,'PFlow_finely_pass.root,'PFlow_finely_total.root'
fiNs=fiNs+fiNs_finely
print(fiNs)
for fileN in fiNs:
	fullPath=pathN+fileN
	command='python3 validation.py '+fullPath
	print(command)
	os.system(command)
