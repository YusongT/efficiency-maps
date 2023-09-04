import os
import sys
from helper_functions import cdPath
from helper_functions import standardiseFolderList

# This file assembles a command that merges the resulting root files of the SFs. Command example:
#hadd /eos/user/t/tiany/efficiency-maps/results_ttHbb_PhH713/merged_ttHbb_PFlow.root /eos/user/t/tiany/efficiency-maps/results_ttHbb_PhH713/calibration_binned/* /eos/user/t/tiany/efficiency-maps/results_ttHbb_PhH713/finely_binned/*

# ------ ------ configurations ------ ------
# folder name of the folder that contain the different results (contains the calibration_binned and finely_ginned folders)
# despite a list, should have only 1 element (same goes for the rest, except for binningTypes
foN=[
"/eos/user/t/tiany/efficiency-maps/result_ttHbb_PhH713/",
]

mergePath=foN

merged_fiN=[
"merged_ttHbb_PFlow.root"
]

binningTypes=[
"calibration_binned","finely_binned"
]



# ------ ------ main() ------ ------
# add / at the end if there isn't one already
foN=standardiseFolderList(foN,1)
mergePath=standardiseFolderList(mergePath,1)
binningTypes=standardiseFolderList(binningTypes,1)

print(foN,mergePath,binningTypes)
theCom="hadd "+mergePath[0]+merged_fiN[0]
for i in range(len(binningTypes)):
	theCom=theCom+" "+foN[0]+binningTypes[i]+"*"
print(theCom)

os.system(theCom)
