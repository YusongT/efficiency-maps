import os
import sys
from datetime import datetime

def checkDSID(XSecFileName,DSID,printOut=True):
	alreadyIn=True
	#with open(XSecFileName,encoding='utf-8') as XSecFile:
	with open(XSecFileName) as XSecFile:
		#print("Is it a file?",os.path.isfile(XSecFileName))
		#print("type: ",type(XSecFile.read()))#type:  <class 'str'>
		if DSID in XSecFile.read():
			if printOut:
				print("the DSID "+DSID+" exist in "+XSecFileName+"! :D")
		else:
			alreadyIn=False
			if printOut:
				print("the DSID "+DSID+" does not exist in "+XSecFileName+"!")
	return alreadyIn


def addDSID(XSecFileName, DSID, generator):
	alreadyIn=checkDSID(XSecFileName,DSID)
	if not alreadyIn:
		timeNow = datetime.now()
		dateToday = timeNow.date()
		XSecFile= open(XSecFileName,"a")
		XSecFile.write("#"+str(dateToday)+"\n")
		XSecFile.write(DSID+" 1 1 "+generator+"\n")
		XSecFile.close()
		print("added: "+DSID+" 1 1 "+generator)


# this code is used in submit.py, but could be ran alone also
if sys.argv[0]!="submit.py":
	# sanitary check
	#print(sys.argv)
	nofArgs=len(sys.argv)
	if nofArgs<3:
		print("how to run this code:")
		print("    1. to check if a DSID is in a Xsec file:\n       python3 <codeName> <fileName> <DSID>\n       - i.e. at least 3 arguments should be given\n       - the number of arguments you gave is not enough")
		print("    2. to check and add the DSID with dummy values:\n       python3 <codeName> <fileName> <DSID> <generato>\n       - i.e. at least 4 arguments should be given\n    - example command:\n      python3 checkDSIDinXSec.py XSection-MC16-13TeV.data 700662 sherpa2212")
		exit()

	XSecFileName=sys.argv[1]
	DSID = sys.argv[2]
	#XSecFileName="XSection-MC16-13TeV_copy.data"
	#DSID="700662"
	if nofArgs==3:
		alreadyIn=checkDSID(XSecFileName,DSID)
	elif nofArgs>3:
		generator = sys.argv[3]
		#generator="sherpa2212"
		addDSID(XSecFileName, DSID, generator)
