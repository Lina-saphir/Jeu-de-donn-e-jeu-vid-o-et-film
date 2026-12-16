import json
import pandas as pd

FICHIER_STEAM = "games.csv"            # le gros fichier Steam (chemin donné par kagglehub)
FICHIER_DONNEES = "donnee.json"        # ton fichier de films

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


with open(FICHIER_DONNEES, encoding="utf-8") as f:
    donnees = json.load(f)

# ETAPE 1 : les jeux sont conservés directement dans donnee.json après le premier filtrage
if "jeux" in donnees:
    jeux = donnees["jeux"]
else:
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
    donnees["jeux"] = jeux
    print(len(jeux), "jeux enregistrés dans", FICHIER_DONNEES)


# ETAPE 2 : relier les films aux jeux enregistrés dans donnee.json
jeux_par_franchise = {}
for jeu in jeux:
    if "jeu" in jeu:
        jeux_par_franchise.setdefault(jeu["jeu"], []).append(jeu)

for film in donnees["data"]:
    film["jeu"] = None
    for jeu in JEUX:
        if minuscule(jeu) in minuscule(film["Title"]):
            film["jeu"] = jeu
            break
    film["jeux_associes"] = jeux_par_franchise.get(film["jeu"], [])

donnees["jeux"] = jeux  # chaque jeu a un champ "jeu" qui permet de le relier aux films

with open(FICHIER_DONNEES, "w", encoding="utf-8") as f:
    json.dump(donnees, f, ensure_ascii=False, indent=2)

# petit bilan
print("films sans jeu trouvé :", [f["Title"] for f in donnees["data"] if f["jeu"] is None])
print("mots-clés sans jeu Steam :", [j for j in JEUX if j not in {x["jeu"] for x in jeux}])
