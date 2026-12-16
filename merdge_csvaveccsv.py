import pandas as pd
import csv
import json
n=100

dfcsv = pd.read_csv('donneedefilmavectoutlesfilmdumonde.csv')
#dfjson = pd.read_csv('donneedefilmdewikipedia.json')
datajson = json.load('donneedefilmdewikipedia.json')#dictionnaire

for j in range (len(datajson)):
    for i in range (n):
        #data = (dfcsv.iloc[i, 1])[:10]=="le trucs avec quoi on veut comparé" pour comparé de les titre mais que le debut?
        if(dfcsv.iloc[i, 1]==(datajson[j])["Title"]):
            data=dfcsv.iloc[i]
            data=data[0]+data[2]+data[8] #peux etre que ça fonctionne pas
