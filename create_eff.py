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

ROOT.gROOT.SetBatch(1)
uniform_finely_binned = True #enforce the same pt/eta binning on all sub-samples


configfile = sys.argv[1]
outputfile_prefix = sys.argv[2]

firstindex = ''
lastindex = ''
temp_suffix = ''

# if sys.argv[3] != '-1':
# firstindex = 0#int(sys.argv[3])
# lastindex = 4#int(sys.argv[4])
# temp_suffix = '_part'+str(firstindex)+'_'+str(lastindex)
temp_suffix = ''
#Choose between finely and calibrated maps
if sys.argv[3] == 'f':
	directory = 'finely_binned'
	bins = 'finely'
elif sys.argv[3] == 'c':
	directory = 'calibration_binned'
	bins = 'calibrated'
else:
	directory = 'calibration_binned'
	bins = 'calibrated'

#Choose output root file names
outputfilename = directory+'/'+outputfile_prefix+'eta_vs_pt'+temp_suffix+'.root'
outputfilenamex = directory+'/'+outputfile_prefix+'eff_vs_pt'+temp_suffix+'.root'
outputfilenamey = directory+'/'+outputfile_prefix+'eff_vs_eta'+temp_suffix+'.root'
outputfilenamec = directory+'/'+outputfile_prefix+'eta_vs_pt_cont'+temp_suffix+'.root'
outputfilenamet = directory+'/'+outputfile_prefix+'eff_vs_tw'+temp_suffix+'.root'
outputfilename_total = directory+'/'+outputfile_prefix+'total'+temp_suffix+'.root'
outputfilename_pass = directory+'/'+outputfile_prefix+'pass'+temp_suffix+'.root'
#Create directory if it exists
if not os.path.exists(directory):
	os.mkdir(directory)
#Remake root files if they already exist
if os.path.exists(outputfilename):
	os.system('rm '+outputfilename)
if os.path.exists(outputfilenamex):
	os.system('rm '+outputfilenamex)
if os.path.exists(outputfilenamey):
	os.system('rm '+outputfilenamey)
if os.path.exists(outputfilenamec):
	os.system('rm '+outputfilenamec)
if os.path.exists(outputfilenamet):
	os.system('rm '+outputfilenamet)
if os.path.exists(outputfilename_total):
	os.system('rm '+outputfilename_total)
if os.path.exists(outputfilename_pass):
	os.system('rm '+outputfilename_pass)

map_configs = json.load(open(configfile,'r')) #Read the map names out
listofmaps = [str(x) for x in map_configs.keys()] #Create a list of the map names which are the keys
print ("len(listofmaps)",len(listofmaps))

temp_outputfile = ROOT.TFile('temp'+temp_suffix+'.root','recreate')
#Enumerate the map list
if firstindex=='':
	firstindex = 0
	lastindex = len(listofmaps)

for map_i in range(firstindex,lastindex):
	map_name = listofmaps[map_i] #Get key for the map
	map_name = str(map_name)
	print (str(map_i)+'   '+map_name)

	config = map_configs[map_name] #Get all the items for each map as one term
	#Get all the map properties isolated
	tagger 		 	= str(config['tagger'])
	wp 			 	= str(config['wp'])
	flav 		 	= str(config['flav'])
	jetcol 		 	= str(config['jetcol'])
	samplelist 	 	= [str(x) for x in config['sample_names']]
	print ("samplelist:",samplelist) #e.g. ['PhH721_all', 'PhH721_ljets_mc16a']
	sample_hadronisations = [str(x) for x in config['sample_hadronisations']]
	nominal_sample 	= samplelist[0] #Choose PhPy8EG as the nominal sample
	print ("nominal sample:",nominal_sample)
	ptbinning,etabinning = binning(flav,bins) #Choose the binnings for pt and eta

	if wp == 'Continuous':
		tagweight_bins = config["tagweight_bins"]
	l_pt=len(ptbinning)
	l_eta=len(etabinning)
	#Get total and passed histograms from output files and temporarily store them in an outfile
	#uses function load_hist_list, which uses load_hist, which is where the normalisation happens
	#what is temp_outputfile used for? Added to or read from?
	t_h, p_h = get_hists(temp_outputfile, config)
	#print(t_h) #dict using items in samplelist as key, then 5 addresses of TH2Ds
	#Validation check - if bins are empty

	total_histogram = []
	pass_histograms = []
	#Loop over sample names
	for sample_i, sample_name in enumerate(samplelist):
		h_total_nom = t_h[nominal_sample]
		h_total = ''
		if wp =='Continuous':
			h_total = t_h[sample_name][0]
			pass_histograms = []
			for bin_i in range(5):
				# total_histogram.append( t_h[sample_name][0].Clone('total_'+str(bin_i)) )
				pass_histograms.append( p_h[sample_name][bin_i] )
				# print (str(len(total_histogram))+'  '+str(len(pass_histograms))+'  '+str(len(samplelist)))
			# print ('Length of passed hist'+str(len(pass_histograms)))
			h_total_nom = h_total_nom[0]
			#print (h_total_nom)
			h_ref = rebin2D('_ref',h_total_nom,ptbinning, etabinning)
			h_t = rebin2D('_total',h_total,ptbinning, etabinning)
			for h in pass_histograms:
				print(h.Print(),'before h integral =',h.Integral())
			h_p = [ rebin2D('_pass'+str(sample_i)+'_'+str(bin_i),pass_histograms[bin_i],ptbinning, etabinning) for bin_i in range(5)]
			for h in h_p:
				print(h.Print(),'after h integral =',h.Integral())
			weights = getWeights(h_ref,h_t)
			print("weights is of type",type(weights),"weights =",weights,"weights.Integral() =",weights.Integral())
			h_total = applyWeights(weights,h_t)
			print("h_total is of type",type(h_total),"\nh_total =",h_total,'\nh_total.Integral() =',h_total.Integral())
			for i in range(len(h_p)):
				print('h_p[i] is of type',type(h_p[i]),"h_p[i] =",h_p[i],'h_p[i].Integral() =',h_p[i].Integral())
			h_pass =  [ applyWeights(weights,h_p_i) for h_p_i in h_p ]
			for i in range(len(h_pass)):
				print('h_pass[i] is of type',type(h_pass[i]),"\nh_pass[i] =",h_pass[i],'h_pass[i].Integral() =',h_pass[i].Integral())
			h_t = rebin2D('_total',h_total,ptbinning, etabinning)
			h_p = [ rebin2D('_pass_'+str(bin_i),h_pass[bin_i],ptbinning, etabinning) for bin_i in range(5)]

			effs = [ h_t.Clone('eff_'+str(bin_i)) for bin_i in range(5)]
			Title = ('%s_%s_%s_%s_%s')%(tagger,wp,flav,sample_name,bins)

			for bin_i in range(5):
				effs[bin_i].Divide(h_p[bin_i], h_t,1.0,1.0,"B")
			eff_cont = create_3d_hist(effs,tagweight_bins,ptbinning,etabinning) #Create 3D continuous maps
			#Map formatting
			# print ('Continuous sample: '+sample_name)
			eff_cont.SetTitle(Title)
			eff_cont.GetXaxis().SetTitle('pt')
			eff_cont.GetYaxis().SetTitle('abseta')
			eff_cont.GetZaxis().SetTitle('tagweight')
			eff_cont.SetStats(0)
			write_outfile(outputfilename,
				eff_cont,'hist_'+str(Title)+'_Eff',bins,tagger,jetcol,wp,flav,sample_name) #Write out rootfile of 3D efficiency maps
			for bin_i in range(len(h_p)):
				tb = '['+str(tagweight_bins[bin_i])+'-'+str(tagweight_bins[bin_i+1])+']' #name the tagweight bin range
				efft = eff_cont.Clone('efft')
				efft.GetZaxis().SetRange(bin_i+1,bin_i+1)
				efft2d = efft.Project3D('yx')
				Titlet = 'Eta vs Pt'+'_'+tagger+'_'+wp+'_'+flav+'_'+sample_name+'_'+tb+'_'+bins #title of hists in root file
				efft2d.SetTitle(Titlet)
				efft2d.GetXaxis().SetTitle('pt')
				efft2d.GetYaxis().SetTitle('abseta')
				write_outfile(outputfilenamec,
					efft2d,'hist_'+str(Title)+'_Eff',bins,tagger,jetcol,wp,flav,tb,sample_name)
				del efft
				del efft2d
				for i in range(l_eta-1):
					feffx = eff_cont.ProjectionX('px',i+1,i+1,bin_i+1,bin_i+1) #Choose 2D efficiency maps of pt range for specific eta bins
					binx='eta={'+str(etabinning[i])+'-'+str(etabinning[i+1])+'}' #Create bin name
					Titlex = 'Efficiency vs Pt'+'_'+tagger+'_'+wp+'_'+flav+'_'+sample_name+binx+'_'+tb #title of hists in root file
					# print (Titlex)
					feffx.SetTitle(Titlex)
					feffx.GetYaxis().SetRangeUser(0.0,1.0)
					feffx.GetXaxis().SetTitle('pt')
					feffx.GetYaxis().SetTitle('Efficiency')
					feffx.SetStats(0)
					write_outfile(outputfilenamex,
						feffx,'hist_'+str(sample_name)+'_Eff',bins,tagger,jetcol,wp,flav,binx,tb,sample_name) #Write out 2D efficiency map
					del feffx
				for j in range(l_pt-1):
					feffy = eff_cont.ProjectionY('py',j+1,j+1,bin_i+1,bin_i+1) #Choose 2D efficiency maps of eta range for specific pt bins
					biny='pt={'+str(ptbinning[j])+'-'+str(ptbinning[j+1])+'}' #Create bin name
					Titley = 'Efficiency vs Eta'+'_'+tagger+'_'+wp+'_'+flav+'_'+sample_name+biny+'_'+tb #title of hists in root file
					# print (Titley)
					feffy.SetTitle(Titley)
					feffy.GetYaxis().SetRangeUser(0.0,1.0)
					feffy.GetXaxis().SetTitle('eta')
					feffy.GetYaxis().SetTitle('Efficiency')
					feffy.SetStats(0)
					write_outfile(outputfilenamey,
						feffy,'hist_'+str(sample_name)+'_Eff',bins,tagger,jetcol,wp,flav,biny,tb,sample_name) #Write out 2D efficiency map
					del feffy
			eff_t = eff_cont.Project3D('xz') #Choose tagweight and pt axis
			for j in range(l_pt-1):
				feffx = eff_t.ProjectionX('px',j+1,j+1) #Select efficiency vs tagweight
				binx='pt={'+str(ptbinning[j])+'-'+str(ptbinning[j+1])+'}' #Pt bin
				Titlex = 'Efficiency vs TW'+'_'+tagger+'_'+wp+'_'+flav+'_'+sample_name+'_'+binx #title of hists in root file
				# print (Titley)
				feffx.SetTitle(Titlex)
				feffx.GetYaxis().SetRangeUser(0.0,1.0)
				feffx.GetXaxis().SetTitle('Operating Point Bin')
				feffx.GetYaxis().SetTitle('Efficiency')
				feffx.SetStats(0)
				write_outfile(outputfilenamet,
					feffx,'hist_cont'+str(sample_name)+'_Eff',bins,tagger,jetcol,wp,flav,binx,sample_name) #Write out 1D efficiency map
				del feffx
			for h in effs:
				del h
			del h_t
			del eff_cont
			del h_p
			del h_total
			del weights
			del h_pass
			del h_ref

		else:
			h_total = t_h[sample_name] #Total hits histogram
			h_pass = p_h[sample_name] #Passed hits histogram
			ht_clone = h_total.Clone('ht_clone')
			Title0 = 'Total_'+tagger+'_'+wp+'_'+flav+'_'+sample_name #title of hists in root file
			print('!!!!!! !!!!!! !!!!!! h_total.Integral(),h_pass.Integral() =',h_total.Integral(),h_pass.Integral())
			#ht_clone.SetTitle(Title0)
			bin0 = ht_clone.ProjectionX('px',0,-1)
			entries = bin0.GetEntries()
			print('Title0: ',Title0,'bin0.Integral() =',bin0.Integral())
			print ('%s entries: %s'%(sample_name,str(entries)))
			# bin0 = h_total
			bin0.SetTitle(Title0)
			# bin0.GetXaxis().SetTitle('pt')
			# bin0.GetYaxis().SetTitle('Total')
			#Validate
			write_outfile(outputfilename_total,
				bin0,'hist_'+str(Title0)+'_Eff',bins,tagger,jetcol,wp,flav,sample_name)
			hp_clone = h_pass.Clone('hp_clone')
			bin1 = hp_clone.ProjectionX('px',0,-1)
			Title1 = 'Passed_'+tagger+'_'+wp+'_'+flav+'_'+sample_name #title of hists in root file
			# bin1 = h_pass
			bin1.SetTitle(Title1)
			print('Title1: ',Title1,'bin1.Integral() =',bin1.Integral())
			# bin1.GetXaxis().SetTitle('pt')
			# bin1.GetYaxis().SetTitle('Passed')
			# validation(bin1,Title1)
			write_outfile(outputfilename_pass,
				bin1,'hist_'+str(Title1)+'_Eff',bins,tagger,jetcol,wp,flav,sample_name)
			del bin0
			del bin1
			# print ('Made it here ' + str(map_i))
			h_ref = rebin2D('_ref',h_total_nom,ptbinning,etabinning) #Rebin reference histogram
			h_t = rebin2D('_total',h_total,ptbinning, etabinning) #Rebin total histogram
			h_p = rebin2D('_pass',h_pass,ptbinning, etabinning) #Rebin pass histogram
			print('h_ref.Integral() =',h_ref.Integral(),'h_t.Integral() =',h_t.Integral(),'h_p.Integral() =',h_p.Integral())

			if not uniform_finely_binned:
				ptbinning,etabinning = findPtEtaBinning(flav,jetcol,[h_p],[h_t],
									   eta_range=[0,2.5],eta_step=0.2)
				print ("sample_name",sample_name)
				print ("ptbinning",ptbinning)
				print ("etabinning",etabinning)
				print ('-----------')
				h_t = rebin2D('_total',h_t,ptbinning,etabinning)
				h_p = rebin2D('_pass',h_p,ptbinning,etabinning)

			weights = getWeights(h_ref,h_t) #Obtain the weights
			print("weights is of type",type(weights),"weights =",weights,"weights.Integral() =",weights.Integral())
			h_total = applyWeights(weights,h_t) #Apply the weights on the total histogram
			print("h_total is of type",type(h_total),"\nh_total =",h_total,'\nh_total.Integral() =',h_total.Integral())
			print('h_p is of type',type(h_p),"h_p =",h_p,'h_p.Integral() =',h_p.Integral())#it was a list, but here it's a hist
			h_pass =  applyWeights(weights,h_p) #Apply the weights on the pass histogram
			print('h_pass is of type',type(h_pass),"\nh_pass =",h_pass,'h_pass.Integral() =',h_pass.Integral())
			h_t = rebin2D('_total',h_total,ptbinning,etabinning) #Rebin total histogram
			h_p = rebin2D('_pass',h_pass,ptbinning,etabinning) #Rebin pass histogram

			eff = h_t.Clone('eff') #Clone the total histogram
			eff.Divide(h_p, h_t,1.0,1.0,"B") #Get the ratio between the pass and total histograms to get efficiency map
			#Eta vs pt 2D efficiency maps
			Title = ('%s_%s_%s_%s_%s')%(tagger,wp,flav,sample_name,bins)
			eff.SetTitle(Title)
			eff.GetXaxis().SetTitle('pt')
			eff.GetYaxis().SetTitle('abseta')
			# eff.GetZaxis().SetTitle('tagweight')
			eff.SetStats(0)
			write_outfile(outputfilename,
				eff,'hist_'+str(Title)+'_Eff',bins,tagger,jetcol,wp,flav,sample_name)
			# write_outputfile_reg(outputfilename,
			# 	eff,tagger,jetcol,wp,flav,sample_name,'hist_'+str(Title)+'_Eff')

			l_pt=len(ptbinning)
			l_eta=len(etabinning)
			for i in range(l_eta-1):
				feffx = eff.ProjectionX('px',i+1,i+1)
				binx='eta={'+str(etabinning[i])+'-'+str(etabinning[i+1])+'}'
				Titlex = 'Efficiency vs Pt'+'_'+tagger+'_'+wp+'_'+flav+'_'+sample_name+binx #title of hists in root file
				# print (Titlex)
				feffx.SetTitle(Titlex)
				feffx.GetYaxis().SetRangeUser(0.0,1.0)
				feffx.GetXaxis().SetTitle('pt')
				feffx.GetYaxis().SetTitle('Efficiency')
				feffx.SetStats(0)
				write_outfile(outputfilenamex,
					feffx,'hist_'+str(sample_name)+'_Eff',bins,tagger,jetcol,wp,flav,binx,sample_name)
				# write_outputfile(outputfilenamex,
				# 	feffx,tagger,jetcol,wp,flav,binx,sample_name,'hist_'+str(sample_name)+'_Eff')
				del feffx
			for j in range(l_pt-1):
				feffy = eff.ProjectionY('py',j+1,j+1)
				biny='pt={'+str(ptbinning[j])+'-'+str(ptbinning[j+1])+'}'
				Titley = 'Efficiency vs Eta'+'_'+tagger+'_'+wp+'_'+flav+'_'+sample_name+biny #title of hists in root file
				# print (Titley)
				feffy.SetTitle(Titley)
				feffy.GetYaxis().SetRangeUser(0.0,1.0)
				feffy.GetXaxis().SetTitle('eta')
				feffy.GetYaxis().SetTitle('Efficiency')
				feffy.SetStats(0)
				write_outfile(outputfilenamey,
					feffy,'hist_'+str(sample_name)+'_Eff',bins,tagger,jetcol,wp,flav,biny,sample_name)
				# write_outputfile(outputfilenamey,
				# 	feffy,tagger,jetcol,wp,flav,biny,sample_name,'hist_'+str(sample_name)+'_Eff')
				del feffy
			# write_outputfile_reg(outputfilename_total,
			# 	bin0,tagger,jetcol,wp,flav,sample_name,'hist_'+str(Title0)+'_Eff')
			# write_outputfile_reg(outputfilename_pass,
			# 	bin1,tagger,jetcol,wp,flav,sample_name,'hist_'+str(Title1)+'_Eff')
			# del bin0
			# del bin1

			del eff
			del h_t
			del h_p
			del h_ref

			del h_pass
	for h in total_histogram+pass_histograms:
		del h

	del h_total_nom

temp_outputfile.Close()
os.system('rm '+'temp'+temp_suffix+'.root')
