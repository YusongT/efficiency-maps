import sys

sys.dont_write_bytecode = True

import ROOT
from binning_functions import *
from helper_functions import *
from get_hist import *
import os
import json
from ROOT import gStyle
from labels import *
from plotting_tools import *

#Get bin type and name of file for 2D maps
type = sys.argv[1]
name = sys.argv[2]

if type == 'f':
    dir_type = 'finely_binned'
elif type == 'c':
    dir_type = 'calibration_binned'
else:
    dir_type = 'calibration_binned'
k=0
maps = {}
rent = []

ROOT.gROOT.SetBatch(1)
#Open file location
file = '/afs/cern.ch/work/d/dstarko/DarijTutorial/ftagefficiencymaps/CreateMaps/'+dir_type+'/'+name+'eta_vs_pt.root'
f = ROOT.TFile.Open(file)
ROOT.gErrorIgnoreLevel = ROOT.kWarning
h = readdir(maps,f,k,rent) #Create dictionary of all the maps
#Create respective directories for binned maps
makedir('vr_maps_2D')
makedir('vr_maps_2D',dir_type)
dir = 'vr_maps_2D/'+dir_type

jetCols,taggers,workingPoints,flavours,sample_names,twbin_list = labels() #Get the names of labels
b=0
c=0

for tagger,jetcol,wp,flav,sample in product(taggers,jetCols,workingPoints,flavours,sample_names):
    if wp == 'Continuous':
        continue
        # c = ROOT.TCanvas('c','c',1000,750)
        # pathname = '/'.join([tagger,jetcol,wp,flav]) #Dictionary key name
        # plotname = '_'.join([tagger,jetcol,wp,flav])
        # h[pathname].Draw()
        # save_plot_reg(plot,main,tagger,jetCol,wp,flav,plotname)
    else:
        c = ROOT.TCanvas('c','c',1000,750)
        pathname = '/'.join([tagger,jetcol,wp,flav,sample]) #Dictionary key name
        plotname = '_'.join([tagger,jetcol,wp,flav,sample]) #Name of plot
        h[pathname].Draw('col') #Draw the histogram in colour
        save_plot_reg(c,dir,tagger,jetcol,wp,flav,sample,plotname) #Save the 2D map in pdf format
        b=b+1
        if b % 30 == 0:
            print b #Print out the number of maps being saved
    del c
    del pathname
    del plotname
