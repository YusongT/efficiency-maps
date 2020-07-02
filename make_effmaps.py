import sys
import ROOT
from itertools import product
from binning_functions import *
from helper_functions import *
from get_hist import *
from labels import *
from plot_maker import *
import os
import json
from ROOT import gStyle
import glob
from calibration_bins import CalibrationBinning
from continuous_bins import continuous_bins


mapsversion = sys.argv[1] #Name of config file
outputfile_prefix = sys.argv[2] #Prefix of efficiency maps
index = sys.argv[3] #Write -1 for over float index
bin_type = sys.argv[4] #Choose either 'f' or 'c' for finely_binned or calibration_binned
#Create full config file name
configfilename = 'maps_config_ATofficial_'+mapsversion+'.json'

print ''
print '-------------------------'
print '---------PART 1----------'
print '    Create config file   '
print '-------------------------'
print ''
#Make config file
os.system('python create_inputs_AT2_copy.py '+configfilename)

print ''
print '-------------------------'
print '---------PART 2----------'
print '    Create histogram root files   '
print '-------------------------'
print ''
#Create root files containing the histograms for efficiency maps
os.system('python create_finely_efficiency_copy.py '+configfilename+' '+outputfile_prefix+' '+index+' '+bin_type)

print ''
print '-------------------------'
print '---------PART 3----------'
print '    Create stacked efficiency maps in directories   '
print '-------------------------'
print ''
#Create stacked efficiency maps and Scale Factors in terms of samples
os.system('python comb_eff.py')

print ''
print '-------------------------'
print '---------PART 4----------'
print '  Create 2D Histograms   '
print '-------------------------'
print ''
#Create 2D efficiency maps in directories
os.system('python 2d_maps.py '+bin_type+' '+outputfile_prefix)
