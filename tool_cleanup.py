import sys
import ROOT
from itertools import product
import os
import json
from ROOT import gStyle
import glob

def executeCom(command):
	print (command)
	os.system(command)

folderName = sys.argv[1] #Name of folder that is already made
if os.path.isdir(folderName):
	print("folder "+folderName+" exists!")
else:
	print("making folder "+folderName)
	os.mkdir(folderName)

command="mv eff_maps* "+folderName
executeCom(command)

command="mv calibration_binned "+folderName
executeCom(command)

command="mv finely_binned "+folderName
executeCom(command)

command="mv maps_config_ATofficial_PFlow.json "+folderName
executeCom(command)

command="cp labels.py "+folderName
executeCom(command)

command="mv log.txt "+folderName
executeCom(command)
