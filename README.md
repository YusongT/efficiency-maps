# Grid Config scripts

## Submit to the grid

The directory 'grid_scripts' contains the scripts that produce the derivation histogram files and the config scripts for AnalysisTop

### `config_*` are the config files

### `sample_lists.py` is the config file that the user should modify

Please specify these:
- samples, specify the name of the MC containers as lists (one list for each campaign), 3 files named `sample_list_*` that contain the name of the MC containers will be automatically generated.
- `jetCol` can be "PFlow" or "VR".
- set `runLocal` to be True if want to run locally, False if want to submit to the grid.
- `userName` should be your username for submission to the Grid.
- `version` should be changed for every submission as that indicates the version number
- if specified a specific CDI file, select the appropriate CDIfile. This functionality is not yet fully automated, needs more modification.
- variable `pufiles` includes the Pile Up Reweighting root files if one is interested in including them. They are not included by default.
- line 48, 49, 50 can be uncommented to attach a CDI file or pile-up reweighting file, or indicate the number of files that are to be ran over.

### `setup_and_submit.sh` is the file that the user should run. It sets up the necessary environment, then runs `submit.py`, which takes the option from `sample_lists.py`.

## Workflow

1. Check which samples to use, decide whether to try locally or submit to the grid

If try locally: 
- Download a file from a sample
(You will need your grid certificate and to enter your GRID pass phrase)
Write sample name in tool_get_nrandom.sh, then do:

```
source setup_download.sh
source tool_get_nrandom.sh
```

- Write in `sample_lists.py` the full path of the file in the list of its corresponding campaign e.g.
```
mc16a=[
]
mc16d=[
]
mc16e=[
"/eos/user/t/tiany/public/effMapDerivations/mc16_13TeV.601357.PhPy8EG_A14_ttbar_hdamp258p75_Trec_dil.deriv.DAOD_FTAG1.e8433_e7400_a875_r10724_r10726_p5231/DAOD_FTAG1.29763140._000800.pool.root.1"
]
```
Also fill in other parameters, e.g. `runLocal=True`
- run
```
source setup_and_submit.sh
```

To send the job to the grid, simply do the following:

```
cd grid_scripts/
source setup_and_submit.sh
```

The jobs should be sent to the Grid for processing.

### Troubleshooting
1. `ERROR:TopDataPreparation: The DSID 950208 does not have a showering algorithm defined!!! This is needed for MC/MC SF!!! ---> EXIT.`
(950208 is an example DSID)
Then the DSID is probably not included in this file: `/cvmfs/atlas.cern.ch/repo/sw/database/GroupData/dev/AnalysisTop/TopDataPreparation/XSection-MC16-13TeV.data`

Download the file and add a dummy line to get around this error. 
Put the file in the `grid_scripts` folder, then add line `TDPPath XSection-MC16-13TeV.data` in all config files.
This should not change the result.

Above isn't an ideal solution: the result is indeed not changed, but this is because this framework is not dealing with the branching ratio of dilep and ljets samples correctly. Now work is ongoing to change this.

Another possibility of this error, which happened to e.g. this DSID (now fixed in the config file):
```ERROR:TopDataPreparation: The DSID 600667 does not have a showering algorithm defined!!! This is needed for MC/MC SF!!! ---> EXIT.```

This was solved by overwriting the showering algorithm "herwigpp721". 

!!! Not by adding
```
RedefineMCMCMap sherpa228:pythia8,herwigpp713:pythia8,herwig:pythia8,sherpa21:pythia8,herwigpp:pythia8,sherpa:pythia8,amcatnlopythia8:pythia8,herwigpp721:pythia8
```
into the config files. This didn't work for some reason. But by using local XSection-MC16-13TeV.data file, and change the entry directly, e.g.: ```600666 320.1 1.1392 pythia8``` instead of ```600666 320.1 1.1392 herwigpp721``` as in default.

2. `CP::TPileupReweighting... ERROR   Unrecognised channelNumber 950208 for periodNumber 284500`
Then download the NTUP_PILEUP file correspond to your sample from the grid, then specify it in your config file (`PRWConfigFiles_FS` and `PRWConfigFiles_AF`). When you submit to the grid, you need to upload it to the grid, so specify the NTUP_PILEUP file (including the path) in your `sample_lists.py` (variable `pufile`).

## Download and merge the outputs from the grid

1. source setup_download.sh
2. in `tool_download_or_merge_fromGrid.py`, specify the .txt files that contains the name of the output files (you can either write these .txt files by yourself, or they might have been automatically generated when you submitted the jobs), whether you want to download them and merge them, the path that you would like to download the files to, the name for the merged file.

```python3 tool_download_or_merge_fromGrid.py```

# Description of Efficiency Map Production Script

The following script produces root files containing histograms based of binning type (finely or calibrated binning), by dimension in terms of efficiency, eta and pt.

The script make_effmaps.py is an automatized script that will create a config file from derivations provided, extract information to produce histograms and store them in root files, as well as pdfs of efficiency maps stacked in terms of generators.

Each component of the efficiency map process can also be individually executed.

All explicit terms in terms of binning, flavours, taggers, jet collections are listed and can be changed in the `labels.py`.

## 0. Fully Automatized Script

`runFullyAutomated.sh` executes make_effmaps.py in this format:

```
python make_effmaps.py <map_name> <prefix for output files> <bin_type= f or c>
```
(do not include the brackets <> for what you type, this applies for the rest of the commands listed in this README.md manual)

- map_name is whatever name you choose for the map config file version.
- prefix is the prefix for the output root files and folders where your root files and pdfs will be stored.
- bin_type is the type of binning you want to use. ‘f’ is for finely binned while ‘c’ is for calibration binned. Calibration binned is the default.

Modify runFullyAutomated.sh as you need to use suitable prefix, binning etc.

To run, do:

```
source runFullyAutomated.sh
```
### Troubleshooting
#### Error ```AttributeError: module 'enum' has no attribute 'IntFlag'```
Start from new terminal

Reason of error unclear yet, the python version and root version was not different from that of a new terminal

## Config File Script
The script `create_inputs_AT.py` creates the config file for the efficiency map production from derivations. Datasets to be used need to be manually added in the datasets dictionary, where the keys correspond with the generator. The histogram_dir points to the directory containing the datasets.

The jet collection (jetCols), flavour, taggers and workingpoints used are all defined in the labels.py header file. That is the only location where these are explicitly defined. Select or write in any tagging information you feel in there.

To run this script type in your terminal:

```
python create_inputs_AT.py <map_version>
```
the map_version is optional. There is a default in case you don’t want to use your own.

## Efficiency Map Root Files
Second file that is executed is create_eff.py, this will produce the root files that the next two scripts will run over. The outputted root files are:

- 2D eta vs pt maps
- 1D efficiency vs pt maps
- 1D efficiency vs eta maps
- 3D eta vs pt continuous maps
- 1D efficiency vs tag weight (for fixed eta and pt)
- 1D total counts vs pt and eta
- 1D passed counts vs pt and eta

To run this script type in your terminal:

```
python create_eff.py <config_file> <prefix for output files> <bin_type= f or c>
```
config_file is the config file that was generated in the previous script.

When running this step, there would be a temp.root created. This will automatically disappear after this step is finished.

## Stacked Efficiency Maps for Generators
The next script produces 1D efficiency maps stacked in terms of generators as pdfs.

To run this script type in your terminal:

```
python comb_eff.py <prefix> <bin_type= f or c>
```
The prefix and bin_type are the same as were described before.

The final script 2d_maps.py produces pdfs of the 2D eta vs pt maps that were produced by create_eff.py.

To run this script type in your terminal:

```
python 2d_maps.py <prefix> <bin_type= f or c>
```

### tool_cleanup.py

This is a tool to help you move everything into one folder, keeping a clear record. Usage:

Firstly, make a folder

You can save the printout from the previous steps into a new file called ```log.txt```

Then, run:

```
python3 tool_cleanup.py <folderName>
```

The tool will move the results, save a copy of the config file and the labels.py, and move log.txt into the new folder. Then you have everything related to your result nicely put in one place.

## Validation script

This validation step is to make sure that there are not empty bins. ```validation_all.py``` is used to run the validation script ```validation.py``` over all resulting files. Some files are not needed for the CDI and normally contains empty bins, these files are not used in ```validation_all.py```. To run:

```
python3 validation_all.py
```

### validation.py
(If you want to use this script e.g. on only some results, instead of using the script ```validation_all.py``` to run over all.)

Use the script validation.py in order to determine if histograms in root files contain any empty bins. The empty bin numbers of each histogram are outputted in the terminal.

To run this script type in your terminal:

```
python validation.py <root file path>
```

## Create CDI

Use the script create_CDI.py to build a CDI. TODO: If the calibration and finely binned files are not merged, the script will merge them with hadd. This merger can be done independently.

Firstly, use the merging tool to merge the resulting root files got from the previous steps:

After specifying folders and filenames, do:

```python3 tool_merge_results.py```

Then, before running ```create_CDI.py```, do ```source setup.sh```. Otherwise you would get this error:

```
Traceback (most recent call last):
  File "create_CDI.py", line 4, in <module>
    ROOT.xAOD.Init().ignore()
  File "/usr/lib64/python2.7/site-packages/ROOT/_facade.py", line 222, in _getattr
    return getattr(self, name)
  File "/usr/lib64/python2.7/site-packages/ROOT/_facade.py", line 192, in _fallback_getattr
    raise AttributeError("Failed to get attribute {} from ROOT".format(name))
```

At last, run:

```
python create_CDI.py <input root file> <config file> <output file name>
```

### CDI Validation script (does not work yet)

Use the validation_script.py to validate the smoothed CDI.

To run the script, include on line 52 the smooth CDI file path of the script. Then type in your terminal:

```
python validation_script.py
```

# Some points to notice

It only makes sense to compare the efficiency of samples whose tops have same kinematics, e.g. compare nonAllHad with singlelep+dilep, compare dilep with dilep.
