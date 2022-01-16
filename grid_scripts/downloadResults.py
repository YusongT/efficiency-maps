import os
import sys

# before running this file, please do these setup:
#setupATLAS
#voms-proxy-init -voms atlas
#lsetup rucio

# ------ ------ configurations ------ ------

# the .txt file that contains names of datasets
txtFileList=["outFiles410470_TOPQ1_a875.txt","outFiles410470_TOPQ1_s3126.txt"]
# do you want to download these datesets?
downloadTorF=True
# download to this folder
downloadPathList=["/eos/user/t/tiany/public/effMapSamples/PP8_410470_ttbar/","/eos/user/t/tiany/public/effMapSamples/PP8_410470_ttbar/"]
# do you want to merge the downloaded datasets?
mergeTorF=True
mergeFileNameList=["merged.PFlow.a875.TOPQ1.root","merged.PFlow.s3126.TOPQ1.root"]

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

def cdPath(thePath):
	if os.path.exists(thePath):
		os.chdir(thePath)
	else:
		os.makedirs(thePath)
		os.chdir(thePath)
		print "folder",thePath,"does not exist, created!"


def downloadDatasets(dsList):
	for ds in dsList:
		command="rucio download "+ds
		print "Downloading, command:",command
		os.system(command)


def mergeDatasets(dsList,mergedFileName):
	command="hadd "+mergedFileName
	for ds in dsList:
		command=command+" "+ds+"/*.root"
	print "Merging the downloaded datasets!\nhaddCommand:",command
	os.system(command)


# ------ ------ main() ------ ------
originalWorkingDirectory=os.getcwd()
#print originalWorkingDirectory
for i in range(len(txtFileList)):
	txtFileWithNames=txtFileList[i]
	downloadPath=downloadPathList[i]
	mergedFileName=mergeFileNameList[i]

	dsListFile=open(txtFileWithNames,"r")
	dsList=dsListFile.readlines()

	#print "dslist:",dsList
	dsList=cleanDatasetList(dsList)
	#print "dslist after cleaning:",dsList
	print len(dsList),"dataset(s) to be downloaded!"
	print "target folder:",downloadPath

	cdPath(downloadPath)
	if downloadTorF:
		downloadDatasets(dsList)
	if mergeTorF:
		mergeDatasets(dsList,mergedFileName)
	cdPath(originalWorkingDirectory)
