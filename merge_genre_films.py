import csv
import json
import pandas as pd

data = pd.read_csv('nouveaudatapluscourt.csv')
#data = csv.DictReader("nouveaudatapluscourt.csv")
#print(data)
donne = open("donnee.json")
donnees = json.load(donne)#dictionnaire
for i in range(len(data)):
    da = data[i]
    print(da)
    for d in donnees["data"]:
        #print(da[])
        if d["Title"] == da[1]:
            d["Genres"] = [da[2:]]
            print(d["Genres"])

donne.close()