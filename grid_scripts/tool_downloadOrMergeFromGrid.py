import os
import sys

# Before running this file, please do these setup or source setupDownload.sh
#setupATLAS
#voms-proxy-init -voms atlas
#lsetup rucio

# ------ ------ configurations ------ ------

# the .txt file that contains names of datasets
txtFileList=[
"./NTUP_PILEUP_Sh2212.txt"
]

# download to or merge from&to this folder
pathList=[
"./NTUP_PILEUP_Sh2212"
]

# do you want to download these datesets?
downloadTorF=False
# do you want to merge the downloaded datasets?
mergeTorF=True

mergeFileNameList=[#TODO: add .root if not specified
"merged_NTUP_PILEUP_Sh2212.root.1"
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
			command=command+" "+ds+"/*.root.1"#extension of NTUP_PILEUP files is .root.1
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
