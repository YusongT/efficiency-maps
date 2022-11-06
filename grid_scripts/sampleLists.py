
# ------ ------ samples ------ ------
'''
mc16a=[
""
]
mc16d=[
""
]
mc16e=[
""
]
saveOutNames="out_.txt" #a file that stores the names of the output files
DSIDs=[]
'''


'''
mc16a=[
#"/eos/user/t/tiany/public/effMapDerivations/mc16_13TeV.700660.Sh_2212_ttbar_dilepton_maxHTavrgTopPT.deriv.DAOD_FTAG1.e8461_e7400_s3126_r9364_r9315_p5175/DAOD_FTAG1.29465149._001139.pool.root.1"
""
]
mc16d=[
#"/eos/user/t/tiany/public/effMapDerivations/mc16_13TeV.700661.Sh_2212_ttbar_SingleLeptonM_maxHTavrgTopPT.deriv.DAOD_FTAG1.e8461_e7400_s3126_r10201_r10210_p5175/DAOD_FTAG1.29465147._001423.pool.root.1"
""
]
mc16e=[
#"/eos/user/t/tiany/public/effMapDerivations/mc16_13TeV.700662.Sh_2212_ttbar_SingleLeptonP_maxHTavrgTopPT.deriv.DAOD_FTAG1.e8461_e7400_s3126_r10724_r10726_p5175/DAOD_FTAG1.29465142._001367.pool.root.1"
]
saveOutNames="out_Sh2212.txt"
'''


'''
mc16a=[
"mc16_13TeV.700660.Sh_2212_ttbar_dilepton_maxHTavrgTopPT.deriv.DAOD_FTAG1.e8461_e7400_s3126_r9364_r9315_p5175",
"mc16_13TeV.700661.Sh_2212_ttbar_SingleLeptonM_maxHTavrgTopPT.deriv.DAOD_FTAG1.e8461_e7400_s3126_r9364_r9315_p5175",
"mc16_13TeV.700662.Sh_2212_ttbar_SingleLeptonP_maxHTavrgTopPT.deriv.DAOD_FTAG1.e8461_e7400_s3126_r9364_r9315_p5175"
]
mc16d=[
"mc16_13TeV.700660.Sh_2212_ttbar_dilepton_maxHTavrgTopPT.deriv.DAOD_FTAG1.e8461_e7400_s3126_r10201_r10210_p5175",
"mc16_13TeV.700661.Sh_2212_ttbar_SingleLeptonM_maxHTavrgTopPT.deriv.DAOD_FTAG1.e8461_e7400_s3126_r10201_r10210_p5175",
"mc16_13TeV.700662.Sh_2212_ttbar_SingleLeptonP_maxHTavrgTopPT.deriv.DAOD_FTAG1.e8461_e7400_s3126_r10201_r10210_p5175"
]
mc16e=[
"mc16_13TeV.700660.Sh_2212_ttbar_dilepton_maxHTavrgTopPT.deriv.DAOD_FTAG1.e8461_e7400_s3126_r10724_r10726_p5175",
"mc16_13TeV.700661.Sh_2212_ttbar_SingleLeptonM_maxHTavrgTopPT.deriv.DAOD_FTAG1.e8461_e7400_s3126_r10724_r10726_p5175",
"mc16_13TeV.700662.Sh_2212_ttbar_SingleLeptonP_maxHTavrgTopPT.deriv.DAOD_FTAG1.e8461_e7400_s3126_r10724_r10726_p5175"
]
saveOutNames="out_Sh2212_PFlow.txt" #a file that stores the names of the output files
DSIDs=[700660,700661,700662]
'''


mc16a=[
"mc16_13TeV.601356.PhPy8EG_A14_ttbar_hdamp258p75_Trec_ljets.deriv.DAOD_FTAG1.e8433_e7400_a875_r9364_r9315_p5231",
"mc16_13TeV.601357.PhPy8EG_A14_ttbar_hdamp258p75_Trec_dil.deriv.DAOD_FTAG1.e8433_e7400_a875_r9364_r9315_p5231"
]
mc16d=[
"mc16_13TeV.601356.PhPy8EG_A14_ttbar_hdamp258p75_Trec_ljets.deriv.DAOD_FTAG1.e8433_e7400_a875_r10201_r10210_p5231",
"mc16_13TeV.601357.PhPy8EG_A14_ttbar_hdamp258p75_Trec_dil.deriv.DAOD_FTAG1.e8433_e7400_a875_r10201_r10210_p5231"
]
mc16e=[
#"/eos/user/t/tiany/public/effMapDerivations/mc16_13TeV.601357.PhPy8EG_A14_ttbar_hdamp258p75_Trec_dil.deriv.DAOD_FTAG1.e8433_e7400_a875_r10724_r10726_p5231/DAOD_FTAG1.29763140._000800.pool.root.1"
"mc16_13TeV.601356.PhPy8EG_A14_ttbar_hdamp258p75_Trec_ljets.deriv.DAOD_FTAG1.e8433_e7400_a875_r10724_r10726_p5231",
"mc16_13TeV.601357.PhPy8EG_A14_ttbar_hdamp258p75_Trec_dil.deriv.DAOD_FTAG1.e8433_e7400_a875_r10724_r10726_p5231"
]
saveOutNames="out_PhPy8EG_bRecoil.txt" #a file that stores the names of the output files
DSIDs=[601356,601357]


# ------ ------ other parameters ------ ------
jetCol="PFlow"#"VR"
runLocal=False
#TODO when the following option is True, check if DSID exist in /cvmfs/atlas.cern.ch/repo/sw/database/GroupData/dev/AnalysisTop/TopDataPreparation/XSection-MC16-13TeV.data, and modify config file automatically
useDefaultXSection=True

userName="tiany"# grid username
version="v1"# version number. If job failed, change version number when re-submitting. Because job names can't be the same
#TODO automatically change config file if specifying PRW file in the following line
pufiles=[
#"./NTUP_PILEUP_Sh2212/merged_NTUP_PILEUP_Sh2212.root.1"
"NTUP_PILEUP.root.1"
]

# parameters that normally don't need to be changed: 
XSecFileName = "/cvmfs/atlas.cern.ch/repo/sw/database/GroupData/dev/AnalysisTop/TopDataPreparation/XSection-MC16-13TeV.data"
localXSecFileName = "XSection-MC16-13TeV.data"
generator="pythia"
CDIfile ="xAODBTaggingEfficiency/13TeV/2020-21-13TeV-MC16-CDI-2020-12-02_v2.root"#TODO this may not work yet


def theParameters():
	parameterList=[mc16a, mc16d, mc16e, jetCol, runLocal, useDefaultXSection, userName, version, CDIfile, pufiles, saveOutNames, XSecFileName, localXSecFileName, DSIDs, generator]
	return parameterList
