import json
import sys
import ROOT
ROOT.xAOD.Init().ignore()

from ROOT import *


inputfilename = sys.argv[1]
configfile = sys.argv[2]
outputfile_name = sys.argv[3]


inputfile = ROOT.TFile(inputfilename,'read')

map_configs = json.load(open(configfile,'r'))

listofmaps = [x for x in map_configs.keys()]

for map_i in range(len(listofmaps)):

	map_name = listofmaps[map_i]
	map_name = str(map_name)

	config = map_configs[map_name]

	tagger 		 	= str(config['tagger'])
	wp 			 	= str(config['wp'])
	flav 		 	= str(config['flav'])
	jetcol 		 	= str(config['jetcol'])
	samplelist 	 	= [str(x) for x in config['sample_names']]
	nominal_sample 	= samplelist[0]

	flav_name = flav
	if flav_name=='L':
		flav_name='Light'



	for sample_i, sample_name in enumerate(samplelist):

		outfile = ROOT.TFile(outputfile_name,'update')

		defaultSample = sample_i==0

		#Extract histogram from file and process into a CDI
		h = inputfile.Get(tagger+'/'+jetcol+'/'+wp+'/'+flav+'/'+sample_name)
		if not h:
			outfile.Close()
			continue
		cnt = Analysis.CalibrationDataHistogramContainer(sample_name+'_Eff')
		cnt.setResult(h)
		cnt.setComment('efficiencies from sample '+sample_name)
		cnt.restrictToRange(True)
		cnt.setInterpolated(True)
		cnt.setHadronisation(sample_name)

		isRef = False
		print jetcol, flav, wp, tagger
		Analysis.addContainer(cnt, outfile, tagger, jetcol, wp, flav_name, sample_name+'_Eff', isRef)

		#if this is the default sample, create another copy of the eff map named default_Eff
		if defaultSample:
			cnt.setComment('default efficiencies from sample '+sample_name)
			Analysis.addContainer(cnt, outfile, tagger, jetcol, wp, flav_name, 'default_Eff', isRef)


		outfile.Close()
