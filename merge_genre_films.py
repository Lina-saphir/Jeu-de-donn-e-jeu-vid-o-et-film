import csv
import json

FICHIER_CSV = "nouveaudatapluscourt.csv"
FICHIER_JSON = "donnee.json"

with open(FICHIER_CSV, newline="", encoding="utf-8") as f:
    lecteur = csv.DictReader(f)
    champs_requis = {"primaryTitle", "genres"}
    if lecteur.fieldnames is None or not champs_requis.issubset(lecteur.fieldnames):
        raise ValueError(f"Colonnes requises absentes dans {FICHIER_CSV}")

    genres_par_titre = {}
    for ligne in lecteur:
        genres = ligne["genres"].strip()
        genres_par_titre[ligne["primaryTitle"].strip()] = (
            [] if not genres or genres == r"\N"
            else [genre.strip() for genre in genres.split(",")]
        )

with open(FICHIER_JSON, encoding="utf-8") as f:
    donnees = json.load(f)

films_sans_genre = []
for film in donnees["data"]:
    titre = film["Title"]
    if titre in genres_par_titre:
        film["Genres"] = genres_par_titre[titre]
    else:
        films_sans_genre.append(titre)

with open(FICHIER_JSON, "w", encoding="utf-8") as f:
    json.dump(donnees, f, ensure_ascii=False, indent=2)

print(f"{len(donnees['data']) - len(films_sans_genre)} films enrichis avec leurs genres.")
if films_sans_genre:
    print("Titres absents du CSV :", films_sans_genre)
