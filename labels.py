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
["PhPy8EG_bb4l","950305","Pythia8EvtGen_bb4l","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_950305_bb4l_PFlow/merged.PhPy8EG.bb4l.PFlow.root"],
["PhPy8EG_dil","410472","Pythia8EvtGen_dil","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_410472_dilep_PFlow/PhPy8EG_410472_dil.PFlow.root"],
["PhPy8EG_Wt","410648","Pythia8EvtGen_Wt","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_410648_410649_Wt_PFlow/merged_PhPy8EG_PFlow_410648_410649_Wt_a875.root"]
#["PhPy8EG_dil&Wt","410472","Pythia8EvtGen_dil&Wt","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_410648_410649_Wt_PFlow/merged_PhPy8EG_PFlow_410472_410648_410649_dil_Wt_a875.root"]

#["PhPy8EG_TSr2Coff","600640","Pythia8EvtGen_TSr2Coff","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_600640_600641_TSr2Coff_PFlow/merged.PhPy8EG_TSr2Coff.PFlow.output.root"],
#["PhPy8EG_TSr2Coff_dil","600640","Pythia8EvtGen_TSr2Coff_dil","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_600640_600641_TSr2Coff_PFlow/PhPy8EG_TSr2Coff_600640_dil.PFlow.root"]
#["PhPy8EG_411320","411320","Pythia8EvtGen_411320","/eos/user/t/tiany/public/effMapSamples/PhPy8EG_411320_411321_TSr2Coff_PFlow/PhPy8EG_411320_411321_TSr2Coff.PFlow.root"]

#["Sherpa2210_singlel","700122","Sherpa2210_singlel","/eos/user/t/tiany/public/effMapSamples/Sherpa2210_700122_700123_700124_PFlow/merged_Sherpa2210_PFlow_singlel.root"],
#["Sherpa2210_dil","700124","Sherpa2210_dil","/eos/user/t/tiany/public/effMapSamples/Sherpa2210_700122_700123_700124_PFlow/merged_Sherpa2210_PFlow_dil.root"]
#["Sherpa2211_singleL","950253","Sherpa2211_singleL","/eos/user/t/tiany/public/effMapSamples/Sherpa2211_950253_950254_950255_PFlow/merged_Sherpa2211_PFlow_singleL.root"],
#["Sherpa2211_dil","950255","Sherpa2211_dil","/eos/user/t/tiany/public/effMapSamples/Sherpa2211_950253_950254_950255_PFlow/merged_Sherpa2211_PFlow_dil.root"]
]

sample_ids = {}
for aSample in infoAboutSamples:
	sample_ids[aSample[0]]=[aSample[1],aSample[2]]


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

