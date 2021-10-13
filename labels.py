import itertools
import os
import sys

#jetCols is the name of the jet collection, it is defined here and all other functions use it
def defJetCols():
	jetCols = ['AntiKt4EMPFlowJets_BTagging201903']
	#jetCols = ['AntiKtVR30Rmax4Rmin02TrackJets_BTagging201903']
	return jetCols

def labels():
	jetCols=defJetCols()
	categories = ['maps_a','maps_d','maps_e']
	taggers = ['DL1','DL1r','DL1rmu']
	workingPoints = ['FixedCutBEff_'+x for x in ['60','70','77','85']]+['Continuous']
	flavours = ['B','C','L','T']
	#sample_names = ['PhPy8EG','Sherpa2210','Sherpa2211']
	sample_names = ['Sherpa2210','Sherpa2211']
	if 'PFlow' in jetCols[0]:#Binning for PFlow and VR is different
		twbins = {
		'DL1':['[-100-0.365]','[0.365-2.015]','[2.015-3.095]','[3.095-4.415]','[4.415-100]'],
		'DL1r':['[-100-0.665]','[0.665-2.195]','[2.195-3.245]','[3.245-4.565]','[4.565-100]'],
		'DL1rmu':['[-100-0.785]','[0.785-2.195]','[2.195-3.155]','[3.155-4.445]','[4.445-100]']
		}
	else:
		twbins = {
		'DL1':['[-100-0.785]','[0.785-2.375]','[2.375-3.365]','[3.365-4.625]','[4.625-100]'],
		'DL1r':['[-100-1.085]','[1.085-2.585]','[2.585-3.515]','[3.515-4.805]','[4.805-100]'],
		'DL1rmu':['[-100-1.175]','[1.175-2.525]','[2.525-3.455]','[3.455-4.685]','[4.685-100]']
		}
	return jetCols, taggers, workingPoints, flavours, sample_names, twbins
#jetCols, taggers, workingPoints, flavours, sample_names, twbins=labels()
#print jetCols, taggers, workingPoints, flavours, sample_names, twbins

def binning(flav,bins = 'calibrated'):
	jetCols=defJetCols()
	if 'PFlow' in jetCols[0]:
		if bins == 'calibrated':
			if flav == 'L':
				ptbinning,etabinning = [[20.0, 50.0, 100.0, 150.0, 300.0],[0.0, 2.5]]
			elif flav == 'B':
				ptbinning,etabinning = [[20.0, 30.0, 40.0, 60.0, 85.0, 110.0, 140.0, 175.0, 250.0, 400.0],[0.0, 2.5]]
			elif flav == 'C':
				ptbinning,etabinning = [[20.0, 40.0, 65.0, 140.0, 250.0],[0.0, 2.5]]
			else:
				ptbinning,etabinning = [[20.0, 40.0, 65.0, 140.0, 250.0],[0.0, 2.5]]
		elif bins == 'finely':
			if flav == 'L':
				ptbinning,etabinning = [20.0, 50.0, 100.0, 150.0, 300.0],[0.0, 0.6, 1.2, 1.8, 2.5]
			elif flav == 'B':
				ptbinning,etabinning = [20.0, 30.0, 40.0, 60.0, 85.0, 110.0, 140.0, 175.0, 250.0, 400.0],[0.0, 0.6, 1.2, 1.8, 2.5]
			elif flav == 'C':
				ptbinning,etabinning = [20.0, 40.0, 65.0, 140.0, 250.0],[0.0, 0.6, 1.2, 1.8, 2.5]
			elif flav == 'T':
				ptbinning,etabinning = [20.0, 40.0, 65.0, 140.0, 250.0],[0.0, 0.6, 1.2, 1.8, 2.5]
	else:#When 'PFlow' not in jetCols[0]
		if bins == 'calibrated':
			if flav == 'L':
				ptbinning,etabinning = [[10.0,30.0,60.0,150.0,300.0],[0.0,2.5]]
			elif flav == 'B':
				ptbinning,etabinning = [[10.0,20.0,30.0,60.0,100.0,250.0],[0.0,2.5]]
			elif flav == 'C':
				ptbinning,etabinning = [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
			else:
				ptbinning,etabinning = [[10.0,20.0,40.0,65.0,140.0],[0.0,2.5]]
		elif bins == 'finely':
			if flav == 'L':
				ptbinning,etabinning = [10.0,20.0,30.0,40.0,60.0,80.0,110.0,140.0,160.0,200.0,400.0],[0.0,1.0,2.5]
			elif flav == 'T':
				ptbinning,etabinning = [10.0,20.0,30.0,40.0,60.0,80.0,110.0,140.0,160.0,240.0,400.0],[0.0,1.0,2.5]
			else:
				ptbinning,etabinning = [10.0,20.0,30.0,40.0,60.0,80.0,110.0,140.0,160.0,200.0,260.0,320.0,400.0],[0.0,1.0,1.5,2.5]
	return ptbinning,etabinning

def data_extract():
	jetCols=defJetCols()
	datasets = {
	#'PhPy8EG':'/eos/user/t/tiany/public/effMapSamples/merged_PowhegPythia8.root',
	#'PhPy8EG':'/eos/user/t/tiany/public/effMapSamples/PhPy8EG.VR.output.root',
	'Sherpa2210':'/eos/user/t/tiany/public/effMapSamples/Sherpa2210_PFlow_outputs/merged.Sherpa2210.mc16a.PFlow.output.root',
	'Sherpa2211':'/eos/user/t/tiany/public/effMapSamples/Sherpa2211_PFlow_outputs/merged.Sherpa2211.PFlow.output.root'
	}
	return datasets

sample_ids = {
	#'PhPy8EG':['410470','Pythia8EvtGen'],
	'Sherpa2210':['700122','Sherpa2210'],
	'Sherpa2211':['950253','Sherpa2211']
}
#ptbinning,etabinning=binning('B')
#print ptbinning,etabinning
