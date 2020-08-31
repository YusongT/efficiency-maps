import os
import ROOT
import sys
from get_hist import *
from plotting_tools import *

ROOT.gROOT.SetBatch(1)

filename = sys.argv[1]

file = ROOT.TFile.Open(filename)

k=0
maps = {}
rent = []

hist_list, name_list = readdir(maps,file,k,rent)

for name in name_list:
    validation_rebin(hist_list[name],name)


file.Close()
