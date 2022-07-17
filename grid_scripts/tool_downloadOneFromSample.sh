setupATLAS
voms-proxy-init -voms atlas
lsetup rucio
rucio get --nrandom 1 mc16_13TeV.700660.Sh_2212_ttbar_dilepton_maxHTavrgTopPT.deriv.DAOD_FTAG1.e8461_e7400_s3126_r9364_r9315_p5175
rucio get --nrandom 1 mc16_13TeV.700661.Sh_2212_ttbar_SingleLeptonM_maxHTavrgTopPT.deriv.DAOD_FTAG1.e8461_e7400_s3126_r10201_r10210_p5175
