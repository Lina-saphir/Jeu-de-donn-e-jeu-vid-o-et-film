import pandas as pd
import csv
import json
#panda est possiblement pas une bonne idée mais je sais pas comment faire autrement
n=1000#en attendant que je cherche comment on a le nb de ligne on peux mettre un while sinon j'imagine
#il faut possiblement open les fichier avant si ça fonctionne pas mais je sais pas si c'est  necessaire
dfcsv = pd.read_csv('title.basics.tsv', sep="\t")
#dfjson = pd.read_csv('donneedefilmdewikipedia.json')
donne = open("donnee.json")
datajson = json.load(donne)#dictionnaire
newdata=open('nouveaudatapluscourt.csv', 'w')
with newdata as f:
    f.write(','.join(map(str, ["tconst","primaryTitle","genres"])) + '\n')#pour l'entete si ça fonctionne? je sais pas si c'est necessaire
    films_par_titre = (dfcsv.drop_duplicates(subset="primaryTitle").set_index("primaryTitle"))

    for elt in datajson["data"]:
        #data = (dfcsv.iloc[i, 1])[:10]=="le trucs avec quoi on veut comparé" pour comparé de les titre mais que le debut?
        titre = elt["Title"]
        if titre in films_par_titre.index:
            ligne = films_par_titre.loc[titre]
            datas = [ligne["tconst"], titre, ligne["genres"]]
        #if(dfcsv.iloc[i, 1]==(elt["Title"])):
            #data=dfcsv.iloc[i]#je sais pas si dfcsv.loc est mieux mais .iloc me parait mieu convenir a notre type de donnée
            #datas=[data[0],data[2],data[8]] #peux etre que ça fonctionne pas mais enlevez si il y a un problème c'est pas le plus important
            # Conversion en chaîne et jointure avec des virgules
            # j'ai pas les entete principaux je crois je les ai ajouter mais je sais pas si ça fonctionne
            f.write(','.join(map(str, datas)) + '\n')



donne.close()
newdata.close()
