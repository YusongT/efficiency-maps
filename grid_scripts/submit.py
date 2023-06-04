import os
import sys
from sample_lists import theParameters
from tool_check_DSID_in_XSec import checkDSID
from tool_check_DSID_in_XSec import addDSID
from tool_changeFile import changeFile

# helper function
def splitPath(ds):
	paths=ds.split("/")
	for i in range(len(paths)-1,-1,-1):
		if paths[i]=="" or (" " in paths[i]):
			paths.remove(paths[i])
	return paths

# assembles output file name, makes sure it's not too long 
# if running locally, maybe specified dataset name contains the path, then only leave the file name
def assembleOutFileName(username,ds,runLocal):
	if (runLocal):
		paths=splitPath(ds)
		if (len(paths)!=0):
			ds=paths[-1]

	oDS = "user."+username+"."+ds.replace("/","")+suffix
	#print (oDS+"  has length: "+str(len(oDS))+" too long if >115")
	while len(oDS) > 115 :
		splODS=oDS.split("_")
		splODS.pop(2)
		oDS="_".join(splODS)
		oDS.replace(" ","")
		#print ("final: "+oDS+"  has length: "+str(len(oDS)))
	return oDS


# returns the command for running locally or for grid submission
def assembleCommand(username,ds,config,runLocal) :
	if runLocal:
		print ("Running locally")
		tempTxtFile= open("tempSampleRunLocal.txt","w")
		tempTxtFile.write(ds)
		tempTxtFile.close()
		com = "top-xaod "+config+" tempSampleRunLocal.txt"
		oDS=assembleOutFileName(username,ds,runLocal)
	else:
		com = "prun --useAthenaPackages "
		com += "--inDS " + ds + " "
		com += "--outputs=output.root "
		com += "--writeInputToTxt=IN:in.txt "
		com += "--exec=\"top-xaod "+config+" in.txt\" "

		#com += "--extFile="+CDIfile+" "
		if pufile!="":
			com += "--extFile="+pufile+" "
		#com += "--nFiles=10 "

		oDS=assembleOutFileName(username,ds,runLocal)
		com += "--outDS "+ oDS + " "
		com += " --mergeOutput "

	return com,oDS


#------ ------ ------ ------
# main()
debug=False

# read sample names, jet collection, runLocal, etc. from .py
[mc16a, mc16d, mc16e, jetCol, runLocal, useDefaultXSection, userName, version, CDIfile, pufiles, saveOutNames, XSecFileName, localXSecFileName, DSIDs, generator]= theParameters()

# write sample names in .txt files
allSamples=[[mc16a,"sample_list_mc16a.txt"], [mc16d, "sample_list_mc16d.txt"], [mc16e,"sample_list_mc16e.txt"]]
for campaign in allSamples:
	sampleTxtFile= open(campaign[1],"w")
	for i in range(len(campaign[0])):
		sampleTxtFile.write(campaign[0][i])
		if i!=len(campaign[0])-1:
			sampleTxtFile.write("\n")
	sampleTxtFile.close()

#Create list holding sample and config file names
samples = []
campaigns=["a","d","e"]
for i in range(len(campaigns)):
	period=campaigns[i]
	if "PFlow" in jetCol:
		config="config_mc16"+period+"_PFlow.txt"
		suffix = ".PFlow.mc16"+period+"."+version
	elif "VR" in jetCol:
		config="config_mc16"+period+"_VR.txt"
		suffix = ".VR.mc16"+period+"."+version
	# If there are multiple pile-up files, modify the next lines into the loop
	if len(pufiles)==1:
		pufile=pufiles[0]
	elif len(pufiles)==3:
		pufile=pufiles[i]
	else:
		print("the option \"pufile\" should have either 1 or 3 elements (merge all NTUP_PILEUP, or use different ones for each campaign, not it has "+str(len(pufile))+"elements!\nmaking pufile=\" \"")
		pufile=""

	samplelist = "sample_list_mc16"+period+".txt"
	samples.append([userName,suffix,samplelist,config,pufile])
#print ("samples:",samples)
# 3 elements for a, d, e respectively, one element looks like this:
#['tiany', '.PFlow.mc16a.v1', 'sample_list_mc16a.txt', 'config_mc16a_PFlow.txt', '']

useLocal=False
if useDefaultXSection:
	for DSID in DSIDs:
		#print("checking if DSID "+str(DSID)+" is in the XSection file")
		DSID=str(DSID)
		alreadyIn=checkDSID(XSecFileName, DSID)
		if not alreadyIn:
			print("cannot use default XSection file!")
			useLocal=True
			break
else:
	useLocal=True

if useLocal:
	configFileList=[]
	for aSample in samples:
		#print("aSample: ",aSample)
		configFileList.append(aSample[3])
	#print(configFileList)
	for DSID in DSIDs:
		addDSID(localXSecFileName, str(DSID), generator)
	#configFileList=["config_mc16a_PFlow_copy.txt", "config_mc16d_PFlow_copy.txt", "config_mc16e_PFlow_copy.txt"]
	for aConfigFile in configFileList:
		changeFile(aConfigFile,["# showering algorithm\n",1],"TDPPath "+localXSecFileName+"\n","modifying config file \""+aConfigFile+"\" to add local XSection file")

# default pile-up reweighting tool, mc16a, mc16d, mc16e
defaultPUfile=[
"PRWConfigFiles_FS dev/AnalysisTop/PileupReweighting/user.iconnell.Top.PRW.MC16a.FS.v2/prw.merged.root\nPRWConfigFiles_AF dev/AnalysisTop/PileupReweighting/user.iconnell.Top.PRW.MC16a.AF.v2/prw.merged.root\nPRWLumiCalcFiles GoodRunsLists/data15_13TeV/20170619/PHYS_StandardGRL_All_Good_25ns_276262-284484_OflLumi-13TeV-008.root GoodRunsLists/data16_13TeV/20180129/PHYS_StandardGRL_All_Good_25ns_297730-311481_OflLumi-13TeV-009.root",

"PRWConfigFiles_AF dev/AnalysisTop/PileupReweighting/user.iconnell.Top.PRW.MC16d.AF.v2/prw.merged.root\nPRWConfigFiles_FS dev/AnalysisTop/PileupReweighting/user.iconnell.Top.PRW.MC16d.FS.v2/prw.merged.root\nPRWActualMu_AF GoodRunsLists/data17_13TeV/20180619/physics_25ns_Triggerno17e33prim.actualMu.OflLumi-13TeV-010.root\nPRWActualMu_FS GoodRunsLists/data17_13TeV/20180619/physics_25ns_Triggerno17e33prim.actualMu.OflLumi-13TeV-010.root\nPRWLumiCalcFiles GoodRunsLists/data17_13TeV/20180619/physics_25ns_Triggerno17e33prim.lumicalc.OflLumi-13TeV-010.root",
"PRWConfigFiles_FS dev/AnalysisTop/PileupReweighting/user.iconnell.Top.PRW.MC16e.FS.v2/prw.merged.root\nPRWConfigFiles_AF dev/AnalysisTop/PileupReweighting/user.iconnell.Top.PRW.MC16e.AF.v2/prw.merged.root\nPRWActualMu_FS GoodRunsLists/data18_13TeV/20190318/physics_25ns_Triggerno17e33prim.actualMu.OflLumi-13TeV-010.root\nPRWActualMu_AF GoodRunsLists/data18_13TeV/20190318/physics_25ns_Triggerno17e33prim.actualMu.OflLumi-13TeV-010.root\nPRWLumiCalcFiles GoodRunsLists/data18_13TeV/20190318/ilumicalc_histograms_None_348885-364292_OflLumi-13TeV-010.root"
]

outFiles= open(saveOutNames,"w")
for i in range(len(samples)):
	sample=samples[i]
	suffix    = sample[1] #".pflow.v0"
	username  = sample[0] #os.getenv("USER")
	inputlist = sample[2] #"sample_list_beam_spot.txt"
	config    = sample[3] #"config_mc16e_Pflow.txt"
	pufile    = sample[4]
	#print ("sample:",sample)

	if pufile!="":#TODO change "changeFile": check whether it's already like that first, if different, change config file
		print("specified pufile! Did you remember to change the config file to use the local one?")
		#changeFile(aConfigFile,["# showering algorithm\n",1],"TDPPath "+localXSecFileName+"\n","modifying config file \""+aConfigFile+"\" to add local XSection file")
	else:
		print("used default PU file:",defaultPUfile[i])

	dsList=open(inputlist,"r")
	lines=dsList.readlines()
	#print ("len(lines):",len(lines))

	#Identify the mc files in the sample lists
	for ds in lines:
		if "#" in ds :
			continue
		if "mc" not in ds and "valid" not in ds and "group" not in ds and "data" not in ds:
			continue

		if runLocal:
			print ("Dataset:", ds)
		command,oDS=assembleCommand(username,ds.replace("\n",""),config,runLocal)
		print ("Command:", command)

		# ------ ------ ------ ------
		if not debug:
			os.system(command)# runs the command
			#print("not executing command")

		#tidy up: if ran locally, change the output file name;
		if runLocal and os.path.isfile("output.root"):
			os.rename("output.root",oDS+".root")
			print ("Output:",oDS+".root")
		elif runLocal:
			print ("Somehow running locally but no output.root file, maybe you are in debug mode?")
		outFiles.write(oDS+"_output.root")
		outFiles.write("\n")
		print ("\n\n")
outFiles.close()
if runLocal:
	os.remove("tempSampleRunLocal.txt")
