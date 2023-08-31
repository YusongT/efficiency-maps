#sampleName="mc16_13TeV.601357.PhPy8EG_A14_ttbar_hdamp258p75_Trec_dil.deriv.DAOD_FTAG1.e8433_e7400_a875_r10724_r10726_p5231"
#sampleName="mc16_13TeV:mc16_13TeV.601226.PhPy8_A14_NNPDF31_ttbb_4FS_bzd5_dilep.deriv.DAOD_TOPQ1.e8388_a875_r9364_p5003"
#sampleName="mc16_13TeV.600791.PhPy8EG_A14_NNPDF31ME_ttbb_4FS_pTdef1_dilep.deriv.DAOD_TOPQ1.e8332_s3126_r9364_p4696"
#sampleName="mc16_13TeV.601226.PhPy8_A14_NNPDF31_ttbb_4FS_bzd5_dilep.deriv.DAOD_TOPQ1.e8388_a875_r9364_p5003"
#sampleName="mc16_13TeV.600666.PhH7EG_H7UE_tt_hdamp258p75_721_singlelep.deriv.DAOD_TOPQ1.e8312_s3126_r9364_p4514"
#sampleName="mc16_13TeV.601785.PhPy8EG_A14_ttbar_dip_rec_ljets.deriv.DAOD_TOPQ1.e8485_s3126_r9364_p4514"
sampleName="mc16_13TeV.411233.PowhegHerwig7EvtGen_tt_hdamp258p75_713_SingleLep.deriv.DAOD_TOPQ1.e7580_a875_r9364_p4514"

echo "rucio get --nrandom 1 "$sampleName
rucio get --nrandom 1 $sampleName
