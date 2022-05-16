import os
import sys
from sampleLists import theParameters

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
		#com += "--extFile="+pufile+" "#Uncomment this if downloaded NTUP_PILEUP file by yourself
		#com += "--nFiles=10 "

		oDS=assembleOutFileName(username,ds,runLocal)
		com += "--outDS "+ oDS + " "
		com += " --mergeOutput "

	return com,oDS



# main()

# read sample names, jet collection, runLocal, etc. from .py
parameterList=theParameters()
[mc16a, mc16d, mc16e, jetCol, runLocal, userName, version, CDIfile, pufiles, saveOutNames]=parameterList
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
for period in ["a","d","e"]:
	if "PFlow" in jetCol:
		config="config_mc16"+period+"_PFlow.txt"
		suffix = ".PFlow.mc16"+period+"."+version
	elif "VR" in jetCol:
		config="config_mc16"+period+"_VR.txt"
		suffix = ".VR.mc16"+period+"."+version
	# If there are multiple pile-up files, modify the next lines into the loop
	if len(pufiles)!=0:
		pufile=pufiles[0]
	else:
		pufile=""

	samplelist = "sample_list_mc16"+period+".txt"
	samples.append([userName,suffix,samplelist,config,pufile])
#print ("samples:",samples)


outFiles= open(saveOutNames,"w")
for sample in samples:
	suffix    = sample[1] #".pflow.v0"
	username  = sample[0] #os.getenv("USER")
	inputlist = sample[2] #"sample_list_beam_spot.txt"
	config    = sample[3] #"config_mc16e_Pflow.txt"
	pufile = sample[4]
	#print ("inputlist:",inputlist)

	dsList=open(inputlist,"r")
	lines=dsList.readlines()
	#print ("len(lines):",len(lines))

	#Identify the mc files in the sample lists
	for ds in lines:
		if "#" in ds :
			continue
		if "mc" not in ds and "valid" not in ds and "group" not in ds and "data" not in ds:
			continue

		print ("Dataset:", ds)
		command,oDS=assembleCommand(username,ds.replace("\n",""),config,runLocal)
		print ("Command:", command)

		# ------ ------ ------ ------
		os.system(command)# runs the command

		if runLocal and os.path.isfile("output.root"):
			os.rename("output.root",oDS+".root")
			print ("Output:",oDS+".root")
		elif runLocal:
			print ("Somehow running locally but no output.root file")
		outFiles.write(oDS+"_output.root")
		outFiles.write("\n")
		print ("\n\n")
outFiles.close()	
if runLocal:
	os.remove("tempSampleRunLocal.txt")
