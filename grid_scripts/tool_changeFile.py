


def changeFile(fileName,position,changeTo,toPrint=""):
	#print("\n\n##########")
	if toPrint!="":
		print(toPrint)
	theFile= open(fileName,"r+")
	fileContent=theFile.readlines() #type: <class 'list'>
	theFile.close()
	#print(fileContent)
	if position[0] in fileContent:
		theIndex=fileContent.index(position[0])
		#print("\nthe index:",theIndex)
		fileContent[theIndex+position[1]]=changeTo
		with open(fileName, "w") as theFile2:
			theFile2.writelines(fileContent)
		theFile2.close()
	else:
		print("the string \""+position[0]+"\" you are searching does not exist in file "+fileName+"! Did you miss a \"\\n\" at the end?")
	#print("##########\n\n")
	
