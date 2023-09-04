import ROOT
from array import array
import math
import os

def validation(hist,histname):
	nbinsx = hist.GetXaxis().GetNbins()
	nbinsy = hist.GetYaxis().GetNbins()
	for i in range(nbinsx):
		for j in range(nbinsy):
			if (hist.GetBinContent(i,j) <= 0) and (5 < i < 500) and (j < 50):
				print ("Bins (x="+str(i)+",y="+str(j)+") in histogram "+str(histname)+" is empty!")

def validation_rebin(hist,histname):
	bin_list = []
	nbinsx = hist.GetXaxis().GetNbins()
	nbinsy = hist.GetYaxis().GetNbins()
	# print ('Number of bins '+str(nbinsx*nbinsy))
	for i in range(1,nbinsx+1):
		for j in range(1,nbinsy+1):
		# print ('Bin content '+str(hist.GetBinContent(i)))
			if (hist.GetBinContent(i,j) <= 0):
				print ("Bin ("+str(i)+"," +str(j)+") in histogram "+str(histname)+" is empty!")
				bin = '('+str(i)+','+str(j)+')'
				bin_list.append(bin)
	if len(bin_list) == 0:
		# continue
		print ("No empty bins in "+str(histname)+"!")
	else:
		print (str(len(bin_list)) + " empty bins: bins ")
		print (' '.join(bin_list))

def validation_rebin_3D(hist,histname):
	bin_list = []
	nbinsx = hist.GetXaxis().GetNbins()
	nbinsy = hist.GetYaxis().GetNbins()
	nbinsz = hist.GetZaxis().GetNbins()
	# print ('Number of bins '+str(nbinsx*nbinsy))
	for i in range(1,nbinsx):
		for j in range(1,nbinsy):
			for k in range(1,nbinsz):

			# print ('Bin content '+str(hist.GetBinContent(i)))
				if (hist.GetBinContent(i,j,k) <= 0):
					print ("Bin ("+str(i)+"," +str(j)+","+str(k)+") in histogram "+str(histname)+" is empty!")
					bin = '('+str(i)+','+str(j)+','+str(k)+')'
					bin_list.append(bin)
	if len(bin_list) == 0:
		# continue
		print ("No empty bins in "+str(histname)+"!")
	else:
		print (str(len(bin_list)) + " empty bins: bins ")
		print (' '.join(bin_list))

def load_hist_list(outputfile, hist_list):
	h_list = []
	for idx, (filename,histname) in enumerate(hist_list):
		h_list.append(load_hist(outputfile,filename,histname,idx))

	for idx in range(1,len(h_list)):
		h_list[0].Add(h_list[idx])
	return h_list[0]

# below are modifications for taking XSec into account
def get_xsec(dsid):
	"""
	Read the cross section and kfactor of the sample based on TopDataPreparation file
	using the DSID.

	Args
	----
		dsid:
			ATLAS dataset identifier of the sample

	Returns:
		filterEff:
			Cross section of the sample
		kfactor:
			k-factor of the sample

	"""
	#print("finding filterEff and kfactor for DSID:",dsid)
	# TODO might need to be adjusted at some point
	with open(
		"/cvmfs/atlas.cern.ch/repo/sw/database/GroupData/dev/AnalysisTop/TopDataPreparation/XSection-MC16-13TeV.data", "r"
		#"/eos/user/t/tiany/efficiency-maps/grid_scripts/XSection-MC16-13TeV.data", "r"
		#"/home/users/e/ehrke/XSection-MC15-13TeV.data", "r"
	) as txtfile:
		full_file = txtfile.readlines()

	for line in full_file:
		trimmed = " ".join(line.split()).split()
		if len(trimmed) > 0:
			if trimmed[0] == str(dsid):
				filterEff = float(trimmed[1])
				kfactor = float(trimmed[2])
				#print("!!! !!! filterEff =",filterEff,"kfactor =",kfactor)
	return filterEff, kfactor


# Constant luminosity values used for the different MC campaigns
LUMI_1516 = 36207.66
LUMI_17 = 44307.4
LUMI_18 = 58450.1


#original load_hist
def load_hist(outputfile,filename,histname,hist_index):
	DEBUG=0
	if os.path.isdir(filename):
		if DEBUG: print ("fdibello ------ ------ ------ ------>", filename)
		hist_final = None
		#filen is the folder that contains files, normally 1 folder correspond to 1 DSID and 1 campaign
		for i, filen in enumerate(os.listdir(filename)):
			#print('filename =',filename)
			#the folder that contains all downloaded containers (normally 6: 3 campaigns, dil or ljets
			if DEBUG: print(i)
			#print('filen =',filen)
			#the 6 containers: 3 campaigns, dil or ljets
			idx = -1
			n_entries = 0
			hist_int = None
			filterEff = 0
			kfactor=0
			xsec=0
			sum_of_weights = 0
			f = os.path.join(filename, filen)
			#print('f =',f)#from eos to the 6 containers
			isFolfer = os.path.isdir(f)
			if isFolfer:
				idx = idx + 1
				for idx1,subF in enumerate(os.listdir(f)):
					idx = idx + 1
					f_f = os.path.join(f, subF)
					infile = ROOT.TFile(f_f,'read')
					outputfile.cd()
					if idx == 1:
						hist_int = infile.Get(str(histname)).Clone('hint_'+str(hist_index))
						# hist_int.Sumw2()
						if DEBUG: print('*** *** f_f:',f_f)#full path from eos to file like xxx_000001.output.root
						if DEBUG: print ("*** *** start histos:",histname)
					else:
						if DEBUG: print('*** *** f_f:',f_f)
						if DEBUG: print('*** *** more hists:',histname)
						hist = infile.Get(str(histname)).Clone('hint_'+str(hist_index))
						hist_int.Add(hist)
					dsid = -1
					for event in infile.sumWeights:
						sum_of_weights += event.totalEventsWeighted
						dsid = event.dsid
					filterEff, kfactor = get_xsec(dsid)
					#print("!!! !!! filterEff =",filterEff,"kfactor =",kfactor,"filterEff*kfactor =",filterEff * kfactor)
					xsec=filterEff * kfactor
				if "_r9364_" in filen:
					lumi = LUMI_1516
				elif "_r10201_" in filen:
					lumi = LUMI_17
				elif "_r10724_" in filen:
					lumi = LUMI_18
				if DEBUG: print('hist_int.Integral() =',hist_int.Integral(),'xsec * lumi / sum_of_weights =',xsec * lumi / sum_of_weights)
				hist_int.Scale(xsec * lumi / sum_of_weights)
				if hist_final is None and hist_int is not None:
					hist_final = hist_int.Clone('h' + str(hist_index))
					# hist_final.Sumw2()
				else:
					hist_final.Add(hist_int)

			if DEBUG: print('hist_final.Integral() =',hist_final.Integral(),'xsec * lumi / sum_of_weights =',xsec * lumi / sum_of_weights)
		return hist_final
	else:
		infile = ROOT.TFile(filename,'read')
		outputfile.cd()
		if DEBUG: print ("histname: ",histname)
		hist = infile.Get(str(histname)).Clone('h_'+str(hist_index))
		# validation(hist,histname)
		return hist


def get_hists(outputfile, config, DEBUG=0):
	wp 			 	= str(config['wp'])
	tagger 		 	= str(config['tagger'])
	flav 		 	= str(config['flav'])
	samplelist 	 	= [str(x) for x in config['sample_names']]
	sample_ids 	 	= [str(x) for x in config['sample_hadronisations']]

	total_hists = config['total_hists']
	passed_hists = config['passed_hists']

	total_histograms = {}
	pass_histograms = {}

	for sample_i, sample_name in enumerate(samplelist):

		total_histograms[sample_name] = []
		pass_histograms[sample_name] = []

		t_h = total_hists[sample_name]
		p_h = passed_hists[sample_name]

		for sublist in t_h:
			total_histograms[sample_name].append(load_hist_list(outputfile,sublist))
			if DEBUG: print('#total histogram =',len(total_histograms))
		for sublist in p_h:
			pass_histograms[sample_name].append(load_hist_list(outputfile,sublist))
			if DEBUG: print('#pass histogram =',len(pass_histograms))

		if wp=='Continuous':
			working_points = ['FixedCutBEff_'+x for x in ['85','77','70','60']]
			wp0 = working_points[0]
			t_h = []
			p_h = []
			for cont_bin in range(len(working_points)+1):
				t_h.append(total_histograms[sample_name][0])
				# print ('Total hit of tagweight bin '+str(cont_bin)+' of '+tagger+'_'+flav+'_'+sample_name+' '+str(total_histograms[sample_name][0].Integral()))
				if cont_bin==0:
					passed_hist = total_histograms[sample_name][0].Clone('ph_'+str(cont_bin))
					passed_hist.Add(pass_histograms[sample_name][0],-1)
				elif cont_bin==len(working_points):
					passed_hist = pass_histograms[sample_name][-1]
				else:
					passed_hist = pass_histograms[sample_name][cont_bin-1].Clone('ph_'+str(cont_bin))
					passed_hist.Add(pass_histograms[sample_name][cont_bin],-1)
				# print ('Passed hit of tagweight bin '+str(cont_bin)+' of '+tagger+'_'+flav+'_'+sample_name+' '+str(passed_hist.Integral()))
				p_h.append(passed_hist)
			total_histograms[sample_name] = t_h
			pass_histograms[sample_name] = p_h
		else:
			total_histograms[sample_name] = total_histograms[sample_name][0]
			pass_histograms[sample_name] = pass_histograms[sample_name][0]
			# if wp=='FixedCutBEff_60':
			# 	print (type(total_histograms[sample_name][0]))
			# 	print (type(pass_histograms[sample_name][0]))
			# 	print ('Total hit of FixedCutBEff_60_'+tagger+'_'+flav+'_'+sample_name+' '+str(total_histograms[sample_name].Integral()))
			# 	print ('Passed hit of FixedCutBEff_60_'+tagger+'_'+flav+'_'+sample_name+' '+str(pass_histograms[sample_name].Integral()))
	print('#total histogram, #pass histogram =',len(total_histograms),len(pass_histograms))
	return total_histograms, pass_histograms
