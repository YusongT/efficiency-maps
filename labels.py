import itertools
import os
import sys

# name of the jet collection
jetCols = ["AntiKt4EMPFlowJets_BTagging201903"]
#jetCols = ["AntiKtVR30Rmax4Rmin02TrackJets_BTagging201903"]

taggers = ["DL1r"] #taggers = ["DL1","DL1r","DL1rmu"]
fixedCutWPs=["60","70","77","85"]

#[samplename, smallest DSID, hadronisation, file]
# hadronisation must all be different
infoAboutSamples=[
# VR
#["PhPy8EG","410470","Pythia8EvtGen","/eos/user/t/tiany/public/effMapSamples/PhPy8EG.VR.output.root"],
#["Sherpa2210","700122","Sherpa2210","/eos/user/t/tiany/public/effMapSamples/Sherpa2210_VR_outputs/merged.Sherpa2210.mc16a.VR.output.root"]
#["Sherpa2211","950253","Sherpa2211","/eos/user/t/tiany/public/effMapSamples/Sherpa2211_VR_outputs/merged.Sherpa2211.VR.output.root"]

# PFlow
#["PhPy8EG_nominal","410470","Pythia8EvtGen_nominal","/eos/user/t/tiany/public/effMapSamples/PhPy8EG.nominal.PFlow.output.root"],
#["PhPy8EG_s3126","410470","Pythia8EvtGen_s3126","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_410470_ttbar_PFlow/merged.PFlow.s3126.TOPQ1.root"],
#["PhPy8EG_a875","410470","Pythia8EvtGen_a875","/eos/user/t/tiany/public/effMapSamples/PP8_410470_ttbar_PFlow/merged.PFlow.a875.TOPQ1.root"],
#["PhPy8EG_8.244","950208","Pythia8EvtGen_8.244","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_950208_PFlow/merged.PP8.950208.PFlow.root"]
["PhPy8EG","410470","Pythia8EvtGen","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_410470_ttbar_PFlow_TOPQ1_ttHbb_nominal/TOPQ1_v2/"],
#["PhPy8EG_bb4l","950305","Pythia8EvtGen_bb4l","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_950305_bb4l_PFlow/merged.PhPy8EG.bb4l.PFlow.root"],
#["PhPy8EG_dil","410472","Pythia8EvtGen_dil","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_410472_dilep_PFlow/PhPy8EG_410472_dil.PFlow.root"],
#["PhPy8EG_Wt","410648","Pythia8EvtGen_Wt","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_410648_410649_Wt_PFlow/merged_PhPy8EG_PFlow_410648_410649_Wt_a875.root"]
#["PhPy8EG_dil&Wt","410472","Pythia8EvtGen_dil&Wt","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_410648_410649_Wt_PFlow/merged_PhPy8EG_PFlow_410472_410648_410649_dil_Wt_a875.root"]

#["PhPy8EG_Rb_TSr2Coff","600640","Pythia8EvtGen_Rb_TSr2Coff","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_600640_600641_TSr2Coff_PFlow/merged.PhPy8EG_TSr2Coff.PFlow.output.root"],
#["PhPy8EG_TSr2Coff_dil","600640","Pythia8EvtGen_TSr2Coff_dil","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_600640_600641_TSr2Coff_PFlow/PhPy8EG_TSr2Coff_600640_dil.PFlow.root"]
#["PhPy8EG_411320","411320","Pythia8EvtGen_411320","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_411320_411321_TSr2Coff_PFlow/PhPy8EG_411320_411321_TSr2Coff.PFlow.root"],

# Trec
#2023-11-29
["PhPy8EG_Trec","601356","Pythia8EvtGen_Trec","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601356_601357_Trec_PFlow_defaultXsec_woBranches_2023-11/PFlow_FTAG1_v6/"],
#2022-12 default XSec
["PhPy8EG_Trec_XSec_merge","601356","Pythia8EvtGen_Trec_XSec_merge","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601356_601357_Trec_PFlow_defaultXsec_woBranches/merged_PhPy8EG_601356_601357_PFlow_defaultXsec_woBranches.root"],
["PhPy8EG_Trec_XSec_noMerge","601356","Pythia8EvtGen_Trec_XSec_noMerge","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601356_601357_Trec_PFlow_defaultXsec_woBranches/PFlow_FTAG1_v5/"],
#2022-7
["PhPy8EG_Trec_dummyXSec","601356","Pythia8EvtGen_Trec_dummyXSec","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601356_601357_Trec_PFlow/merged_PhPy8EG_601356_601357_PFlow.root"],
#2022-8
#["PhPy8EG_Trec_ljets","601356","Pythia8EvtGen_Trec_ljets","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601356_601357_Trec_PFlow/merged_PhPy8EG_601356_PFlow_ljets.root"],
#["PhPy8EG_Trec_dil","601357","Pythia8EvtGen_Trec_dil","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601356_601357_Trec_PFlow/merged_PhPy8EG_601357_PFlow_dil.root"]
#2022-8 try scale
#["PhPy8EG_Tred_1","601356","Pythia8EvtGen_Trec_1","/eos/user/t/tiany/scaled.root"],
#["PhPy8EG_Tred_1","601356","Pythia8EvtGen_Trec_1","/eos/user/t/tiany/weighted.root"],
#["PhPy8EG_Tred_10","601356","Pythia8EvtGen_Trec_10","/eos/user/t/tiany/user.tiany.29820186._000001.output.root"],
#2022-8 scaled
#["PhPy8EG_Trec_BR","601356","Pythia8EvtGen_Trec_BR","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601356_601357_Trec_PFlow/merged_PhPy8EG_601356_601357_PFlow_BR.root"],
#["PhPy8EG_Trec_1E-6","601356","Pythia8EvtGen_Trec_1E-6","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601356_601357_Trec_PFlow/merged_PhPy8EG_601356_601357_PFlow_1E-6.root"]

#2022-9
#["PhPy8EG_Rb_TSr2Coff","600640","Pythia8EvtGen_Rb_TSr2Coff","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_600640_600641_TSr2Coff_PFlow/merged_PhPy8EG_600641_TSr2CoffAndRb_PFlow_ljets.root"],
#["PhPy8EG_Rb_TSr2Coff","600640","Pythia8EvtGen_Rb_TSr2Coff","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_600640_600641_TSr2Coff_PFlow/merged_PhPy8EG_600641_TSr2CoffAndRb_PFlow_E-6.root"],
#["PhPy8EG_Rb_TSr2Coff","600640","Pythia8EvtGen_Rb_TSr2Coff","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_600640_600641_TSr2Coff_PFlow/merged_PhPy8EG_600641_TSr2CoffAndRb_PFlow_ljetsAnddil0.1006.root"],
#["PhPy8EG_Rb","600638","Pythia8EvtGen_Rb","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_600638_600639_RbVaried_PFlow/merged_PhPy8EG_600638_Rb_PFlow_ljetsAnddil0.1004.root"],
#["PhPy8EG_TSr2Coff","411320","Pythia8EvtGen_TSr2Coff","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_411320_411321_TSr2Coff_PFlow/merged_PhPy8EG_411321_TSr2Coff_PFlow_ljetsAnddil0.3312.root"],
#["PhPy8EG_Trec","601356","Pythia8EvtGen_Trec","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601356_601357_Trec_PFlow/merged_PhPy8EG_601356_601357_PFlow_BR.root"],

#["Sherpa2210_singlel","700122","Sherpa2210_singlel","/eos/user/t/tiany/public/effMapSamples/Sherpa2210_700122_700123_700124_PFlow/merged_Sherpa2210_PFlow_singlel.root"],
#["Sherpa2210_dil","700124","Sherpa2210_dil","/eos/user/t/tiany/public/effMapSamples/Sherpa2210_700122_700123_700124_PFlow/merged_Sherpa2210_PFlow_dil.root"]
#["Sherpa2211_singleL","950253","Sherpa2211_singleL","/eos/user/t/tiany/public/effMapSamples/Sherpa2211_950253_950254_950255_PFlow/merged_Sherpa2211_PFlow_singleL.root"],
#["Sherpa2211_dil","950255","Sherpa2211_dil","/eos/user/t/tiany/public/effMapSamples/Sherpa2211_950253_950254_950255_PFlow/merged_Sherpa2211_PFlow_dil.root"]
#["Sherpa2212","700660","Sherpa2212","/eos/user/t/tiany/public/effMapSamples/Sherpa2212_700660_700661_700662_PFlow/merged_Sherpa2212_PFlow_all.root"],
#["Sherpa2210","700122","Sherpa2210","/eos/user/t/tiany/public/effMapSamples/Sherpa2210_700122_700123_700124_PFlow/Sherpa2210.PFlow.output.root"],
#2023-3
#["Sherpa2210_BR","700122","Sherpa2210_BR","/eos/user/t/tiany/public/effMapSamples/Sherpa2210_700122_700123_700124_PFlow/merged_Sherpa2210_PFlow_BR.root"]
#["PowhegHerwig721","600666","Herwig721","/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/merged.PowhegHerwig721.PFlow.output.root"],
#["PowhegHerwig721_BR","600666","Herwig721_BR","/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/merged_PowhegHerwig721_600666_PFlow_BR.root"]
#2023-5 trial to include XSec and sumWeight
#["PowhegHerwig721_dilep","600666","Herwig721_dilep","/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/user.tiany.600666.DAOD_TOPQ1.26688639._000258.pool.root.1.PFlow.mc16a.v1.root"],
#["PowhegHerwig721_ljets","600667","Herwig721_ljets","/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/user.tiany.600667.DAOD_FTAG1.24392704._000002.pool.root.1.PFlow.mc16a.v1.root"],
#["PowhegHerwig721_dilep","600666","Herwig721_dilep","/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/dilep_eg"],
#["PowhegHerwig721_ljets","600667","Herwig721_ljets","/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/ljets_eg"],
#["PowhegHerwig721_dilep","600666","Herwig721_dilep","/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/v4_dilep/"],
#["PowhegHerwig721_ljets","600667","Herwig721_ljets","/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/v4_ljets/"],

#["PhH721","600666","Herwig721","/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/TOPQ1_v1/"],
#["PhPy8EG_dip_rec","601785","Pythia8EvtGen_dip_rec","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601785_ttbar_dip_rec_PFlow/TOPQ1_v2/"],
#["PhH721_old","600666","Herwig721_old","/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/merged.PowhegHerwig721.PFlow.output.root"],
#["PhPy8EG_nominal","410470","Pythia8EvtGen_nominal","/eos/user/t/tiany/public/effMapSamples/PhPy8EG.nominal.PFlow.output.root"],
#["PhH713","411233","Herwig713","/eos/user/t/tiany/public/effMapSamples/PowhegHerwig713_411233_411234/PFlow_TOPQ1_v1/"],
#["PhH721_noNegMCWeight","600666","Herwig721_noNegMCWeight","/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/FTAG1_v4/"],
#["PhPy8EG_s3126","410470","Pythia8EvtGen_s3126","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_410470_ttbar_PFlow_s3126/"],#nonallhad
#["PhH721_all","600666","Herwig721_all","/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/TOPQ1_v1/"],
#["PhH721_dilep","600667","Herwig721_dilep","/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/TOPQ1_v1_dilep/"],
#["PhH721_ljets","600666","Herwig721_ljets","/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/TOPQ1_v1_ljets/"],
#["PhH721_ljets_mc16a","600666","Herwig721_ljets_mc16a","/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/TOPQ1_v1_ljets_mc16a/"],

#["Sherpa2210_mc16a","700122","Sherpa2210_mc16a","/eos/user/t/tiany/public/effMapSamples/Sherpa2210_700122_700123_700124_PFlow/merged.Sherpa2210.mc16a.PFlow.output.root"],
#["Sherpa2211_mc16a","950253","Sherpa2211_mc16a","/eos/user/t/tiany/public/effMapSamples/Sherpa2211_950253_950254_950255_PFlow/merged.Sherpa2211.PFlow.output.root"],
#["Sherpa2212_mc16a","700660","Sherpa2212_mc16a","/eos/user/t/tiany/public/effMapSamples/Sherpa2212_700660_700661_700662_PFlow/merged_Sherpa2212_PFlow_mc16a.root"]

#2022-12 ttbb
#["PhPy8EG_ttbb_bzd5","601226","Pythia8EvtGen_ttbb_bzd5","/eos/user/t/tiany/public/effMapSamples/ttbb_PhPy8_bzd5_601226_601227_PFlow_noBranches/merged_ttbb_PhPy8_bzd5_601226_601227_PFlow_noBranches.root"],
#["PhPy8EG_ttbb_bzd5_fastsim","601226","Pythia8EvtGen_ttbb_bzd5_fastsim","/eos/user/t/tiany/public/effMapSamples/ttbb_PhPy8_bzd5_601226_601227_PFlow_noBranches/merged_ttbb_PhPy8_bzd5_601226_601227_PFlow_noBranches_fastsim.root"],
#["PhPy8EG_ttbb_ljets","601227","Pythia8EvtGen_ttbb_ljets","/eos/user/t/tiany/public/effMapSamples/ttbb_PhPy8_bzd5_601226_601227_PFlow_noBranches/merged_ttbb_PhPy8_bzd5_601226_601227_PFlow_noBranches_ljets.root"],
#["PhPy8EG_ttbb_dilep","601226","Pythia8EvtGen_ttbb_dilep","/eos/user/t/tiany/public/effMapSamples/ttbb_PhPy8_bzd5_601226_601227_PFlow_noBranches/merged_ttbb_PhPy8_bzd5_601226_601227_PFlow_noBranches_dilep.root"],
#["PhPy8EG_ttbb_bzd2","600791","Pythia8EvtGen_ttbb_bzd2","/eos/user/t/tiany/public/effMapSamples/ttbb_PhPy8_bzd2_600791_600792_PFlow/merged_ttbb_PhPy8_bzd2_600791_600792_PFlow.root"],
#["PhPy8EG_ttbb_bzd2_dipole","600737","Pythia8EvtGen_ttbb_bzd2_dipole","/eos/user/t/tiany/public/effMapSamples/ttbb_PhPy8_bzd2_600737_600738_dipoleRecoil_PFlow/merged_ttbb_PhPy8_bzd2_600737_600738_dipoleRecoil_PFlow.root"],
#["PhPy8EG_pTHard","601491","Pythia8EvtGen_pTHard","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601491_601497_PFlow/merged_PhPy8EG_601491_601497_PFlow_BR.root"],
]


# ------ ------ parameters that normally don't change ------ ------

print (infoAboutSamples)
sample_ids = {}
for aSample in infoAboutSamples:
	sample_ids[aSample[0]]=[aSample[1],aSample[2]]
print (sample_ids)


def data_extract():
	datasets={}
	for aSample in infoAboutSamples:
		datasets[aSample[0]]=aSample[3]
	return datasets


def labels():
	#categories = ["maps_a","maps_d","maps_e"]
	workingPoints = ["FixedCutBEff_"+x for x in fixedCutWPs]+["Continuous"]
	flavours = ["B","C","L","T"]

	sample_names = []
	for aSample in infoAboutSamples:
		sample_names.append(aSample[0])

	if "PFlow" in jetCols[0]:#Binning for PFlow and VR is different
		twbins = {
		"DL1":["[-100-0.365]","[0.365-2.015]","[2.015-3.095]","[3.095-4.415]","[4.415-100]"],
		"DL1r":["[-100-0.665]","[0.665-2.195]","[2.195-3.245]","[3.245-4.565]","[4.565-100]"],
		"DL1rmu":["[-100-0.785]","[0.785-2.195]","[2.195-3.155]","[3.155-4.445]","[4.445-100]"]
		}
	else:
		twbins = {
		"DL1":["[-100-0.785]","[0.785-2.375]","[2.375-3.365]","[3.365-4.625]","[4.625-100]"],
		"DL1r":["[-100-1.085]","[1.085-2.585]","[2.585-3.515]","[3.515-4.805]","[4.805-100]"],
		"DL1rmu":["[-100-1.175]","[1.175-2.525]","[2.525-3.455]","[3.455-4.685]","[4.685-100]"]
		}
	return jetCols, taggers, workingPoints, flavours, sample_names, twbins

def binning(flav,bins = "calibrated"):
	if "PFlow" in jetCols[0]:
		if bins == "calibrated":
			if flav == "L":
				ptbinning,etabinning = [[20.0, 50.0, 100.0, 150.0, 300.0],[0.0, 2.5]]
			elif flav == "B":
				ptbinning,etabinning = [[20.0, 30.0, 40.0, 60.0, 85.0, 110.0, 140.0, 175.0, 250.0, 400.0],[0.0, 2.5]]
			elif flav == "C":
				ptbinning,etabinning = [[20.0, 40.0, 65.0, 140.0, 250.0],[0.0, 2.5]]
			else:
				ptbinning,etabinning = [[20.0, 40.0, 65.0, 140.0, 250.0],[0.0, 2.5]]
		elif bins == "finely":
			if flav == "L":
				ptbinning,etabinning = [20.0, 50.0, 100.0, 150.0, 300.0],[0.0, 0.6, 1.2, 1.8, 2.5]
			elif flav == "B":
				ptbinning,etabinning = [20.0, 30.0, 40.0, 60.0, 85.0, 110.0, 140.0, 175.0, 250.0, 400.0],[0.0, 0.6, 1.2, 1.8, 2.5]
			elif flav == "C":
				ptbinning,etabinning = [20.0, 40.0, 65.0, 140.0, 250.0],[0.0, 0.6, 1.2, 1.8, 2.5]
			elif flav == "T":
				ptbinning,etabinning = [20.0, 40.0, 65.0, 140.0, 250.0],[0.0, 0.6, 1.2, 1.8, 2.5]
	else:# if "PFlow" not in jetCols[0]
		if bins == "calibrated":
			if flav == "L":
				ptbinning,etabinning = [[10.0,30.0,60.0,150.0,300.0],[0.0,2.5]]
			elif flav == "B":
				ptbinning,etabinning = [[10.0,20.0,30.0,60.0,100.0,250.0],[0.0,2.5]]
			elif flav == "C":
				ptbinning,etabinning = [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
			else:
				ptbinning,etabinning = [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
		elif bins == "finely":
			if flav == "L":
				ptbinning,etabinning = [10.0,20.0,30.0,40.0,60.0,80.0,110.0,140.0,160.0,200.0,400.0],[0.0,1.0,2.5]
			elif flav == "T":
				ptbinning,etabinning = [10.0,20.0,30.0,40.0,60.0,80.0,110.0,140.0,160.0,240.0,400.0],[0.0,1.0,2.5]
			else:
				ptbinning,etabinning = [10.0,20.0,30.0,40.0,60.0,80.0,110.0,140.0,160.0,200.0,260.0,320.0,400.0],[0.0,1.0,1.5,2.5]
	return ptbinning,etabinning

# pseudo-continuous working point binning
# used in create_inputs_AT.py and make_effmaps.py
continuous_bins = {
'Continuous_AntiKtVR30Rmax4Rmin02TrackJets_BTagging201903_DL1' : [-100,0.785,2.375,3.365,4.625,100],
'Continuous_AntiKtVR30Rmax4Rmin02TrackJets_BTagging201903_DL1r' : [-100,1.085,2.585,3.515,4.805,100],
'Continuous_AntiKtVR30Rmax4Rmin02TrackJets_BTagging201903_DL1rmu' : [-100,1.175,2.525,3.455,4.685,100],
'Continuous_AntiKt4EMPFlowJets_BTagging201903_DL1' : [-100,0.365,2.015,3.095,4.415,100],
'Continuous_AntiKt4EMPFlowJets_BTagging201903_DL1r' : [-100,0.665,2.195,3.245,4.565,100],
'Continuous_AntiKt4EMPFlowJets_BTagging201903_DL1rmu' : [-100,0.785,2.195,3.155,4.445,100],
}

# used in create_inputs_AT.py and make_effmaps.py
CalibrationBinning = {
'AntiKt2PV0TrackJets_MV2c10_FixedCutBEff_60_L' : [[10.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_DL1_FixedCutBEff_60_L' : [[10.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_MV2c10_FixedCutBEff_60_L' : [[20.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_DL1_FixedCutBEff_70_L' : [[20.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_DL1_FixedCutBEff_77_L' : [[20.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_FixedCutBEff_70_L' : [[10.0,30.0,60.0,150.0,300.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_FixedCutBEff_70_B' : [[10.0,20.0,30.0,60.0,100.0,250.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_FixedCutBEff_70_C' : [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_DL1_FixedCutBEff_70_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_MV2c10_FixedCutBEff_60_B' : [[10.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_DL1_FixedCutBEff_85_L' : [[10.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_MV2c10_FixedCutBEff_85_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_DL1_FixedCutBEff_70_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_DL1_FixedCutBEff_70_B' : [[20.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_DL1_FixedCutBEff_70_L' : [[20.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_FixedCutBEff_70_T' : [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_MV2c10_FixedCutBEff_85_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_MV2c10_FixedCutBEff_85_B' : [[20.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_DL1_FixedCutBEff_70_B' : [[20.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_DL1_FixedCutBEff_70_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_MV2c10_FixedCutBEff_85_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_Continuous_C' : [[0.0,2.5],[10.0,20.0,40.0,65.0,140.0]]
,'AntiKt2PV0TrackJets_MV2c10_FixedCutBEff_85_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_MV2c10_FixedCutBEff_85_B' : [[10.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_DL1_FixedCutBEff_70_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_MV2c10_FixedCutBEff_77_L' : [[20.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_DL1_Continuous_L' : [[0.0,2.5],[20.0,50.0,100.0,150.0,300.0]]
,'AntiKt4EMTopoJets_DL1_FixedCutBEff_60_B' : [[20.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_DL1_FixedCutBEff_60_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_DL1_FixedCutBEff_60_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_FixedCutBEff_60_T' : [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_MV2c10_FixedCutBEff_77_L' : [[10.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_FixedCutBEff_60_B' : [[10.0,20.0,30.0,60.0,100.0,250.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_DL1_FixedCutBEff_70_L' : [[10.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_DL1_FixedCutBEff_60_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_MV2c10_FixedCutBEff_70_L' : [[20.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_MV2c10_FixedCutBEff_70_B' : [[20.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_MV2c10_FixedCutBEff_70_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_MV2c10_FixedCutBEff_85_L' : [[20.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_DL1_FixedCutBEff_60_B' : [[20.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_DL1_FixedCutBEff_85_L' : [[20.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_DL1_FixedCutBEff_85_B' : [[10.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_DL1_FixedCutBEff_85_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
#,'AntiKt2PV0TrackJets_MV2c10_FixedCutBEff_70_L' : [[10.0,20.0, 40.0, 60.0, 80.0, 100.0, 120.0, 160.0, 200.0, 250.0, 300.0, 400.0, 500.0],[0.0,2.5] ]
,'AntiKt2PV0TrackJets_MV2c10_FixedCutBEff_70_L' :[[10.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_DL1_FixedCutBEff_85_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_MV2c10_FixedCutBEff_60_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_FixedCutBEff_60_L' : [[10.0,30.0,60.0,150.0,300.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_DL1_FixedCutBEff_77_L' : [[10.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_DL1_FixedCutBEff_77_B' : [[20.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_MV2c10_FixedCutBEff_77_B' : [[10.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_MV2c10_FixedCutBEff_77_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_MV2c10_FixedCutBEff_70_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_FixedCutBEff_60_C' : [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_FixedCutBEff_77_B' : [[10.0,20.0,30.0,60.0,100.0,250.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_DL1_FixedCutBEff_60_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_MV2c10_FixedCutBEff_70_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_MV2c10_FixedCutBEff_70_B' : [[10.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_MV2c10_FixedCutBEff_77_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_FixedCutBEff_77_C' : [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_MV2c10_FixedCutBEff_85_B' : [[20.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_MV2c10_FixedCutBEff_85_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_MV2c10_FixedCutBEff_60_B' : [[20.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_MV2c10_FixedCutBEff_60_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_FixedCutBEff_85_T' : [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_MV2c10_FixedCutBEff_85_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_DL1_FixedCutBEff_77_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_FixedCutBEff_85_C' : [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_FixedCutBEff_85_B' : [[10.0,20.0,30.0,60.0,100.0,250.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_MV2c10_FixedCutBEff_60_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_MV2c10_FixedCutBEff_70_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_MV2c10_FixedCutBEff_70_B' : [[20.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_DL1_FixedCutBEff_85_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_DL1_FixedCutBEff_85_B' : [[20.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_FixedCutBEff_85_T' : [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_MV2c10_FixedCutBEff_70_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_FixedCutBEff_85_B' : [[10.0,20.0,30.0,60.0,100.0,250.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_FixedCutBEff_85_C' : [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_DL1_FixedCutBEff_85_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_DL1_FixedCutBEff_60_L' : [[20.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_MV2c10_FixedCutBEff_77_B' : [[20.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_MV2c10_FixedCutBEff_77_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_MV2c10_FixedCutBEff_77_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_FixedCutBEff_77_T' : [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_MV2c10_FixedCutBEff_77_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_MV2c10_FixedCutBEff_77_B' : [[20.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_DL1_FixedCutBEff_77_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_DL1_FixedCutBEff_77_B' : [[10.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_FixedCutBEff_85_L' : [[10.0,30.0,60.0,150.0,300.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_FixedCutBEff_77_B' : [[10.0,20.0,30.0,60.0,100.0,250.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_FixedCutBEff_77_C' : [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_MV2c10_Continuous_L' : [[0.0,2.5],[20.0,50.0,100.0,150.0,300.0]]
,'AntiKt2PV0TrackJets_DL1_FixedCutBEff_77_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_MV2c10_FixedCutBEff_77_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_MV2c10_FixedCutBEff_60_L' : [[20.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_DL1_FixedCutBEff_85_B' : [[20.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_DL1_FixedCutBEff_85_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_MV2c10_FixedCutBEff_85_L' : [[10.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_DL1_Continuous_B' : [[0.0,2.5],[20.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0]]
,'AntiKt4EMPFlowJets_DL1_FixedCutBEff_85_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_DL1_FixedCutBEff_77_L' : [[20.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_FixedCutBEff_77_L' : [[10.0,30.0,60.0,150.0,300.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_MV2c10_FixedCutBEff_70_L' : [[20.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_DL1_FixedCutBEff_60_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_DL1_FixedCutBEff_60_B' : [[10.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_FixedCutBEff_70_L' : [[10.0,30.0,60.0,150.0,300.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_FixedCutBEff_77_L' : [[10.0,30.0,60.0,150.0,300.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_MV2c10_FixedCutBEff_77_L' : [[20.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_DL1_FixedCutBEff_60_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_MV2c10_Continuous_C' : [[0.0,2.5],[20.0,40.0,65.0,140.0,250.0]]
,'AntiKt4EMTopoJets_MV2c10_Continuous_B' : [[0.0,2.5],[20.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_Continuous_L' : [[0.0,2.5],[10.0,30.0,60.0,150.0,300.0]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_Continuous_B' : [[0.0,2.5],[5.0,10.0,20.0,30.0,60.0,100.0,250.0]]
,'AntiKt4EMTopoJets_MV2c10_Continuous_T' : [[0.0,2.5],[20.0,40.0,65.0,140.0,250.0]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_Continuous_T' : [[0.0,2.5],[10.0,20.0,40.0,65.0,140.0]]
,'AntiKt4EMTopoJets_DL1_FixedCutBEff_77_B' : [[20.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_DL1_FixedCutBEff_77_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_DL1_FixedCutBEff_70_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_FixedCutBEff_77_T' : [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_FixedCutBEff_70_T' : [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_DL1_FixedCutBEff_77_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_DL1_FixedCutBEff_85_L' : [[20.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_DL1_FixedCutBEff_70_B' : [[10.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_DL1_FixedCutBEff_70_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_MV2c10_FixedCutBEff_85_L' : [[20.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_MV2c10_FixedCutBEff_70_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_Continuous_L' : [[0.0,2.5],[10.0,30.0,60.0,150.0,300.0]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_FixedCutBEff_85_L' : [[10.0,30.0,60.0,150.0,300.0],[0.0,2.5]]
,'AntiKt2PV0TrackJets_MV2c10_FixedCutBEff_60_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMPFlowJets_DL1_FixedCutBEff_77_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_FixedCutBEff_70_C' : [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_FixedCutBEff_70_B' : [[10.0,20.0,30.0,60.0,100.0,250.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_FixedCutBEff_60_L' : [[10.0,30.0,60.0,150.0,300.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_Continuous_C' : [[0.0,2.5],[10.0,20.0,40.0,65.0,140.0]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_Continuous_B' : [[0.0,2.5],[5.0,10.0,20.0,30.0,60.0,100.0,250.0]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_FixedCutBEff_60_T' : [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_DL1_FixedCutBEff_60_L' : [[20.0,50.0,100.0,150.0,300.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_DL1_Continuous_C' : [[0.0,2.5],[20.0,40.0,65.0,140.0,250.0]]
,'AntiKt4EMTopoJets_MV2c10_FixedCutBEff_60_C' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_MV2c10_FixedCutBEff_60_B' : [[20.0,30.0,40.0,60.0,85.0,110.0,140.0,175.0,250.0,600.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_FixedCutBEff_60_B' : [[10.0,20.0,30.0,60.0,100.0,250.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_MV2c10_FixedCutBEff_60_C' : [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
,'AntiKtVR30Rmax4Rmin02TrackJets_DL1_Continuous_T' : [[0.0,2.5],[10.0,20.0,40.0,65.0,140.0]]
,'AntiKt4EMTopoJets_MV2c10_FixedCutBEff_60_T' : [[20.0,40.0,65.0,140.0,250.0],[0.0,2.5]]
,'AntiKt4EMTopoJets_DL1_Continuous_T' : [[0.0,2.5],[20.0,40.0,65.0,140.0,250.0]]
}

