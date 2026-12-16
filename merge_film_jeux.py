import json
import os
import pandas as pd

FICHIER_STEAM = "games.csv"            # le gros fichier Steam (chemin donné par kagglehub)
FICHIER_FILTRE = "jeux_filtres.json"   # petit fichier créé à l'étape 1
FICHIER_DONNEES = "donnee.json"        # ton fichier de films
FICHIER_FINAL = "donnee_finale.json"

# on ne garde que ces colonnes du gros fichier (le reste, ex: "About the game", est lourd et inutile)
COLONNES = ["AppID", "Name", "Release date", "Estimated owners", "Price",
            "Metacritic score", "Positive", "Negative",
            "Genres", "Developers", "Publishers"]

# un mot-clé par jeu : sert à retrouver le jeu dans Steam ET le film dans donnee.json
JEUX = ["Super Mario", "Double Dragon", "Street Fighter", "Mortal Kombat", "Wing Commander",
        "Tomb Raider", "Resident Evil", "House of the Dead", "Alone in the Dark", "Doom",
        "BloodRayne", "Silent Hill", "Dead or Alive", "Postal", "Hitman", "Dungeon Siege",
        "Far Cry", "Max Payne", "Tekken", "Prince of Persia", "Need for Speed", "Warcraft",
        "Assassin's Creed", "Rampage", "Dead Trigger", "Pokémon", "Sonic", "Monster Hunter",
        "Werewolves Within", "Uncharted", "Five Nights at Freddy's", "Borderlands",
        "Minecraft", "Until Dawn", "Iron Lung"]


def minuscule(texte):
    return str(texte).lower().replace("’", "'")


# ETAPE 1 : filtrer le gros fichier (une seule fois, le résultat est gardé dans FICHIER_FILTRE)
if not os.path.exists(FICHIER_FILTRE):
    morceaux = []
    # on lit le fichier par paquets de 20000 lignes au lieu de tout charger d'un coup
    for paquet in pd.read_csv(FICHIER_STEAM, usecols=COLONNES, chunksize=20000):
        noms = paquet["Name"].fillna("").map(minuscule)
        garde = pd.Series(False, index=paquet.index)
        for jeu in JEUX:
            garde = garde | noms.str.contains(minuscule(jeu), regex=False)
        morceaux.append(paquet[garde])

    jeux = json.loads(pd.concat(morceaux).to_json(orient="records"))
    for j in jeux:
        for jeu in JEUX:
            if minuscule(jeu) in minuscule(j["Name"]):
                j["jeu"] = jeu
                break
    with open(FICHIER_FILTRE, "w", encoding="utf-8") as f:
        json.dump(jeux, f, ensure_ascii=False, indent=2)
    print(len(jeux), "jeux gardés dans", FICHIER_FILTRE)


# ETAPE 2 : fusionner avec donnee.json
with open(FICHIER_DONNEES, encoding="utf-8") as f:
    donnees = json.load(f)
with open(FICHIER_FILTRE, encoding="utf-8") as f:
    jeux = json.load(f)

for film in donnees["data"]:
    film["jeu"] = None
    for jeu in JEUX:
        if minuscule(jeu) in minuscule(film["Title"]):
            film["jeu"] = jeu
            break

donnees["jeux"] = jeux  # chaque jeu a un champ "jeu" qui permet de le relier aux films

with open(FICHIER_FINAL, "w", encoding="utf-8") as f:
    json.dump(donnees, f, ensure_ascii=False, indent=2)

# petit bilan
print("films sans jeu trouvé :", [f["Title"] for f in donnees["data"] if f["jeu"] is None])
print("mots-clés sans jeu Steam :", [j for j in JEUX if j not in {x["jeu"] for x in jeux}])
