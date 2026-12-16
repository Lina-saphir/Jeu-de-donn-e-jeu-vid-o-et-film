import json

def loadjeu(titrejeu, file_donneesfilms, file_donneesfinales):
    """à lancer sur tous les jeux de la bdd (file donneesfilms et ffile donnees finales sont le meme fichier mais traites différemment)
    exemple : loadjeu("Lara Croft", "donnees.json", "donnee.json")
    """
    donnees_films_f = open(file_donneesfilms,"r") #json
    donnees_films = json.load(donnees_films_f)
    for film in donnees_films:
        if titrejeu in film["titre"]:
            film["jeu"] = titrejeu
    with open(file_donneesfinales, "w", encoding="utf-8") as f:
        json.dump(donnees_films, f, ensure_ascii=False, indent=2)

