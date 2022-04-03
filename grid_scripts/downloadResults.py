import os
import sys

# Before running this file, please do these setup or source setupDownload.sh
#setupATLAS
#voms-proxy-init -voms atlas
#lsetup rucio

# ------ ------ configurations ------ ------

# the .txt file that contains names of datasets
txtFileList=[
#"outputFileNames600641_ljets_PFlow.txt"
#"outputFileNames410472.txt"
#"outputFileNames_411320_411321_TSr2Coff.txt"
#"outputFileNames_410648_410649_410470.txt"
"out_Sherpa2210_PFlow_dil.txt",
"out_Sherpa2210_PFlow_singlel.txt"
#"outputFileNames_Sherpa2211_diL_PFlow.txt",
#"outputFileNames_Sherpa2211_singleL_PFlow.txt"
]

# download to or merge from&to this folder
pathList=[
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_600640_600641_TSr2Coff_PFlow/"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_410472_dilep_PFlow/"
#"/eos/user/t/tiany/public/effMapSamples/PhPy8EG_411320_411321_TSr2Coff_PFlow/"
"/eos/user/t/tiany/public/effMapSamples/Sherpa2210_700122_700123_700124_PFlow/",
"/eos/user/t/tiany/public/effMapSamples/Sherpa2210_700122_700123_700124_PFlow/"
#"/eos/user/t/tiany/public/effMapSamples/Sherpa2211_950253_950254_950255_PFlow",
#"/eos/user/t/tiany/public/effMapSamples/Sherpa2211_950253_950254_950255_PFlow"
]

# do you want to download these datesets?
downloadTorF=False
# do you want to merge the downloaded datasets?
mergeTorF=True

mergeFileNameList=[#TODO: add .root if not specified
#"PhPy8EG_TSr2Coff_600641_ljets.PFlow.root"
#"PhPy8EG_410472_dil.PFlow.root"
#"PhPy8EG_411320_411321_TSr2Coff.PFlow.root"
#"PhPy8EG_411320_411321_TSr2Coff.PFlow.root"
"merged_Sherpa2210_PFlow_dil.root",
"merged_Sherpa2210_PFlow_singlel.root"
#"Sherpa2211_dil_PFlow.root",
#"Sherpa2211_singlel_PFlow.root"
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
		if ("mc" not in ds) or ("user." not in ds):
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
			print "folder",thePath,"found!"
	else:
		os.makedirs(thePath)
		os.chdir(thePath)
		print "folder",thePath,"does not exist, created!"


def downloadDatasets(dsList):
	for ds in dsList:
		command="rucio download "+ds
		print "downloading, command:",command
		os.system(command)
	print "\n\n"


def mergeDatasets(dsList,mergedFileName):
	command="hadd "+mergedFileName
	for ds in dsList:
		command=command+" "+ds+"/*.root"
	print "merging the downloaded datasets!\nhaddCommand:",command
	os.system(command)
	print "\n\n"


# ------ ------ main() ------ ------
originalWorkingDirectory=os.getcwd()
#print originalWorkingDirectory
for i in range(len(txtFileList)):
	txtFileWithNames=txtFileList[i]
	onePath=pathList[i]
	mergedFileName=mergeFileNameList[i]

	dsListFile=open(txtFileWithNames,"r")
	dsList=dsListFile.readlines()

	#print "dslist:",dsList
	dsList=cleanDatasetList(dsList)
	#print "dslist after cleaning:",dsList
	if (downloadTorF and mergeTorF):
		print len(dsList),"dataset(s) to be downloaded and merged!"
	elif downloadTorF:
		print len(dsList),"dataset(s) to be downloaded!"
	elif mergeTorF:
		print len(dsList),"dataset(s) to be merged!"
	else:
		print "both downloadTorF and mergeTorF are False, nothing will actually be done!"
	print "target folder:",onePath

	cdPath(onePath,originalWorkingDirectory)
	if downloadTorF:
		downloadDatasets(dsList)
	if mergeTorF:
		mergeDatasets(dsList,mergedFileName)
	cdPath(originalWorkingDirectory,originalWorkingDirectory)
