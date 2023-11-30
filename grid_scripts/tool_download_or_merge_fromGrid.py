import os
import sys

# please do these setup or source setup_download.sh before running this code
#setupATLAS
#voms-proxy-init -voms atlas
#lsetup rucio

# ------ ------ configurations ------ ------

# the .txt file that contains names of datasets
txtFileList=[
#"/eos/user/t/tiany/public/effMapSamples/Sherpa2212_700660_700661_700662_PFlow/out_Sh2212_PFlow_mc16a.txt"
#"/eos/user/t/tiany/public/effMapDerivations/PhPy8EG_601356_601357/PhPy8EG_601356_601357_NTUP_PILEUP.txt"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601356_601357_Trec_PFlow/out_PhPy8EG_bRecoil.txt"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601356_601357_Trec_PFlow/out_PhPy8EG_bRecoil_dil.txt"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601356_601357_Trec_PFlow/out_PhPy8EG_bRecoil_ljets.txt"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_411320_411321_TSr2Coff_PFlow/out_411320_TSr2Coff_PFlow_ljets.txt"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_411320_411321_TSr2Coff_PFlow/out_411321_TSr2Coff_PFlow_dil.txt"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_600640_600641_TSr2Coff_PFlow/outputFileNames_600640_dil_PFlow.txt"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_600640_600641_TSr2Coff_PFlow/outputFileNames_600641_ljets_PFlow.txt"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_600638_600639_RbVaried_PFlow/out_600638_Rb_PFlow_dil.txt"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_600638_600639_RbVaried_PFlow/out_600639_Rb_PFlow_ljets.txt"
#2022-12-1
#"out_ttbb_PhPy8_bzd5_NTUP_PILEUP.txt"
#2022-12-18
#"out_PhPy8EG_Trec.txt"
#"/eos/user/t/tiany/public/effMapSamples/ttbb_PhPy8_bzd5_601226_601227_PFlow/out_ttbb_PhPy8_bzd5.txt"
#"out_ttbb_PhPy8_bzd5_v2.txt"
#"out_ttbb_PhPy8_bzd5_v2_ljets.txt"
#"out_ttbb_PhPy8_bzd5_v2_dilep.txt"
#"/eos/user/t/tiany/public/effMapSamples/ttbb_PhPy8_bzd2_600791_600792_PFlow/out_ttbb_PhPy8_bzd2_NTUP_PILEUP.txt"
#"/eos/user/t/tiany/public/effMapSamples/ttbb_PhPy8_bzd2_600737_600738_PFlow/out_ttbb_PhPy8_bzd2_dipoleRecoil_NTUP_PILEUP.txt"
#"/eos/user/t/tiany/public/effMapSamples/ttbb_PhPy8_bzd2_600791_600792_PFlow/out_ttbb_PhPy8_bzd2.txt"
#"/eos/user/t/tiany/public/effMapSamples/ttbb_PhPy8_bzd2_600737_600738_dipoleRecoil_PFlow/out_ttbb_PhPy8_bzd2_dipoleRecoil.txt"
#"/eos/user/t/tiany/public/effMapSamples/ttbb_PhPy8_bzd5_601226_601227_PFlow_noBranches/out_ttbb_PhPy8_bzd5_fastsim_NTUP_PILEUP.txt"
#"/eos/user/t/tiany/public/effMapSamples/ttbb_PhPy8_bzd5_601226_601227_PFlow_noBranches/out_ttbb_PhPy8_bzd5_fastsim.txt"
#"/eos/user/t/tiany/public/effMapDerivations/PhPy8EG_601491_601497_PFlow/out_PhPy8EG_601491_601497_NTUP_PILEUP.txt"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601491_601497_PFlow/out_PhPy8EG_601491_601497_PFlow.txt"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601491_601497_PFlow/out_PhPy8EG_601491_601497_PFlow_dilep.txt"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601491_601497_PFlow/out_PhPy8EG_601491_601497_PFlow_ljets.txt"
#"/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/out_600666_ljets.txt"
#"/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/out_600667_dilep.txt"
#"/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/out_600666_600667_PhH7EG_TOPQ1.txt"
#"/eos/user/t/tiany/public/effMapDerivations/PhPy8EG_601785_ttbar_dip_rec_PFlow/out_601785_601786_NTUP_PILEUP.txt"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601785_ttbar_dip_rec_PFlow/out_PhPy8EG_601785_601786_ttbar_dip_rec.txt"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_410470_ttbar_PFlow_TOPQ1_ttHbb_nominal/out_410470_ttHbb_nominal.txt"
#"/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/TOPQ1_v1_files/out_600666_600667_PhH7EG_TOPQ1_v1_dilep.txt"
#"/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/TOPQ1_v1_files/out_600666_600667_PhH7EG_TOPQ1_v1_ljets_mc16a.txt"
#"/eos/user/t/tiany/public/effMapSamples/PowhegHerwig713_411233_411234/out_PhH713_411233_411234.txt"
"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601356_601357_Trec_PFlow_defaultXsec_woBranches_2023-11/out_PhPy8EG_Trec_2023-11.txt"
]

# download to or merge from&to this folder
pathList=[
#"/eos/user/t/tiany/public/effMapSamples/Sherpa2212_700660_700661_700662_PFlow/"
#"/eos/user/t/tiany/public/effMapDerivations/PhPy8EG_601356_601357/"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601356_601357_Trec_PFlow/"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_411320_411321_TSr2Coff_PFlow/"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_411320_411321_TSr2Coff_PFlow/"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_600640_600641_TSr2Coff_PFlow/"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_600640_600641_TSr2Coff_PFlow/"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_600638_600639_RbVaried_PFlow"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_600638_600639_RbVaried_PFlow"
#2022-12-1
#"/eos/user/t/tiany/public/effMapSamples/ttbb_PhPy8_bzd5_601226_601227_PFlow/"
#2022-12-18 Trec for XSection branching ratio comparison; ttbb
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601356_601357_Trec_PFlow_defaultXsec_woBranches/"
#"/eos/user/t/tiany/public/effMapSamples/ttbb_PhPy8_bzd5_601226_601227_PFlow_noBranches/"
#"/eos/user/t/tiany/public/effMapSamples/ttbb_PhPy8_bzd2_600791_600792_PFlow/"
#"/eos/user/t/tiany/public/effMapSamples/ttbb_PhPy8_bzd2_600737_600738_dipoleRecoil_PFlow/"
#"/eos/user/t/tiany/public/effMapDerivations/PhPy8EG_601491_601497_PFlow/"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601491_601497_PFlow/"
#"/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/"
#"/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/TOPQ1_v1/"
#"/eos/user/t/tiany/public/effMapDerivations/PhPy8EG_601785_ttbar_dip_rec_PFlow/"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601785_ttbar_dip_rec_PFlow/"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_410470_ttbar_PFlow_TOPQ1_ttHbb_nominal/TOPQ1_v2/"
#"/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/TOPQ1_v1_dilep/"
#"/eos/user/t/tiany/public/effMapSamples/PowhegHerwig721_600666_600667_PFlow/TOPQ1_v1_ljets/"
#"/eos/user/t/tiany/public/effMapSamples/PowhegHerwig713_411233_411234/PFlow_TOPQ1_v1"
"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_601356_601357_Trec_PFlow_defaultXsec_woBranches_2023-11/PFlow_FTAG1_v6"
]

# do you want to download these datesets?
downloadTorF=1
# do you want to merge the downloaded datasets?
mergeTorF=0

mergeFileNameList=[#remember to include extension like .root
"mergedNotNeeded.root"
#"NTUP_PILEUP.root.1"
#"merged_Sherpa2212_PFlow_mc16a.root"
#"merged_PhPy8EG_601356_601357_PFlow_dil.root"
#"merged_PhPy8EG_601356_601357_PFlow_ljets.root"
#"merged_PhPy8EG_411320_TSr2Coff_PFlow_ljets.root"
#"merged_PhPy8EG_411321_TSr2Coff_PFlow_dil.root"
#"merged_PhPy8EG_600640_TSr2CoffAndRb_PFlow_dil.root"
#"merged_PhPy8EG_600641_TSr2CoffAndRb_PFlow_ljets.root"
#"merged_PhPy8EG_600638_Rb_PFlow_dil.root"
#"merged_PhPy8EG_600639_Rb_PFlow_ljets.root"
#2022-12-18
#"merged_PhPy8EG_601356_601357_PFlow_defaultXsec_woBranches.root"
#"merged_ttbb_PhPy8_bzd5_601226_601227_PFlow_noBranches.root"
#"merged_ttbb_PhPy8_bzd5_601226_601227_PFlow_noBranches_ljets.root"
#"merged_ttbb_PhPy8_bzd5_601226_601227_PFlow_noBranches_dilep.root"
#"merged_ttbb_PhPy8_bzd2_600791_600792_PFlow.root"
#"merged_ttbb_PhPy8_bzd2_600737_600738_dipoleRecoil_PFlow.root"
#"merged_ttbb_PhPy8_bzd5_601226_601227_PFlow_noBranches_fastsim.root"
#"merged_PhPy8EG_601491_601497_PFlow_ljets.root"
#"merged_PowhegHerwig721_600666_PFlow_ljets.root"
#"merged_PowhegHerwig721_600667_PFlow_dilep.root"
#"merged_PowhegHerwig721_600666_600667_PFlow_TOPQ1.root"
#"merged_PhPy8EG_410470_ttbar_ttHbbNominal_PFlow.root"
#"merged_PowhegHerwig721_600666_600667_PFlow_TOPQ1_ljets_mc16a.root"
]

# ------ ------ def functions ------ ------
# dsList may contain unwanted characters or lines
# this func leaves only a list of ds names
def cleanDatasetList(dsList):
	cleanedList=[]
	#Identify the mc files in the sample lists
	for ds in dsList:
		if "#" in ds :
			continue
		if ("mc" not in ds) or (("user." not in ds) and ("NTUP_PILEUP" not in ds)):
			continue
		ds=ds.replace("\n","")
		ds=ds.replace("/","")
		ds=ds.replace(" ","")
		cleanedList.append(ds)
	return cleanedList

def cdPath(thePath,homePath=os.getcwd()):
	if os.path.exists(thePath):
		os.chdir(thePath)
		if thePath!=originalWorkingDirectory:
			print ("folder",thePath,"found!")
	else:
		os.makedirs(thePath)
		os.chdir(thePath)
		print ("folder",thePath,"does not exist, created!")


def downloadDatasets(dsList):
	for ds in dsList:
		command="rucio download "+ds
		print ("downloading, command:",command)
		os.system(command)
	print ("\n\n")


def mergeDatasets(dsList,mergedFileName):
	command="hadd "+mergedFileName
	for ds in dsList:
		if "NTUP_PILEUP" in ds:
			command=command+" "+ds+"/*.root.1"#extension of NTUP_PILEUP files is .root.1, for some reason
		else:
			command=command+" "+ds+"/*.root"
	print ("merging the downloaded datasets!\nhaddCommand:",command)
	os.system(command)
	print ("\n\n")


# ------ ------ main() ------ ------
originalWorkingDirectory=os.getcwd()
#print (originalWorkingDirectory)
for i in range(len(txtFileList)):
	txtFileWithNames=txtFileList[i]
	onePath=pathList[i]

	dsListFile=open(txtFileWithNames,"r")
	dsList=dsListFile.readlines()

	#print ("dslist:",dsList)
	dsList=cleanDatasetList(dsList)
	#print ("dslist after cleaning:",dsList)
	if (downloadTorF and mergeTorF):
		print (len(dsList),"dataset(s) to be downloaded and merged!")
	elif downloadTorF:
		print (len(dsList),"dataset(s) to be downloaded!")
	elif mergeTorF:
		print (len(dsList),"dataset(s) to be merged!")
	else:
		print ("both downloadTorF and mergeTorF are False, nothing will actually be done!")
	print ("target folder:",onePath)

	cdPath(onePath,originalWorkingDirectory)
	if downloadTorF:
		downloadDatasets(dsList)
	if mergeTorF:
		mergedFileName=mergeFileNameList[i]
		mergeDatasets(dsList,mergedFileName)
	cdPath(originalWorkingDirectory,originalWorkingDirectory)
