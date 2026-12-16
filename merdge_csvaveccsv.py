import pandas as pd
import csv
import json
#panda est possiblement pas une bonne idée mais je sais pas comment faire autrement
n=1000#en attendant que je cherche comment on a le nb de ligne on peux mettre un while sinon j'imagine
#il faut possiblement open les fichier avant si ça fonctionne pas mais je sais pas si c'est  necessaire
dfcsv = pd.read_csv('donneedefilmavectoutlesfilmdumonde.csv')
#dfjson = pd.read_csv('donneedefilmdewikipedia.json')
datajson = json.load('donneedefilmdewikipedia.json')#dictionnaire
newdata=open('nouveaudatapluscourt.csv', 'w')
with newdata as f:
    f.write(','.join(map(str, ["tconst","primaryTitle","genres"])) + '\n')#pour l'entete si ça fonctionne? je sais pas si c'est necessaire
    for j in range (len(datajson)):
        for i in range (n):
            #data = (dfcsv.iloc[i, 1])[:10]=="le trucs avec quoi on veut comparé" pour comparé de les titre mais que le debut?
            if(dfcsv.iloc[i, 1]==(datajson[j])["Title"]):
                data=dfcsv.iloc[i]#je sais pas si dfcsv.loc est mieux mais .iloc me parait mieu convenir a notre type de donnée
                data=data[0]+data[2]+data[8] #peux etre que ça fonctionne pas mais enlevé si il y a un problème c'est pas le plus important
                # Conversion en chaîne et jointure avec des virgules
                # j'ai pas les entete principaux je crois je les ai ajouter mais je sais pas si ça fonctionne
                f.write(','.join(map(str, data)) + '\n')
                break




newdata.close()
