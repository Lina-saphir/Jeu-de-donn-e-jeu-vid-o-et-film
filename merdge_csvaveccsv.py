import pandas as pd
import csv
import json

dfcsv = pd.read_csv("title.basics.tsv", sep="\t", usecols=["tconst", "primaryTitle", "genres"])
with open("donnee.json", encoding="utf-8") as f:
    donnees = json.load(f)

films_par_titre = (
    dfcsv.drop_duplicates(subset="primaryTitle")
    .set_index("primaryTitle")
)

with open("nouveaudatapluscourt.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerow(["tconst", "primaryTitle", "genres"])
    for film in donnees["data"]:
        titre = film["Title"]
        if titre not in films_par_titre.index:
            continue

        ligne = films_par_titre.loc[titre]
        genres = "" if pd.isna(ligne["genres"]) else ligne["genres"]
        writer.writerow([ligne["tconst"], titre, genres])
