import json

def formatage(string):
    """fait en sorte que les dates apparaissent bien, que les liens ne soient plus la,
    enleve la chaine de caractere '&nsb et enlève les [[]]'"""
    res = ""
    for i in range(len(string)):
        match(string[i]):
            case '<':
                pass
            case '[':
                pass
            case '&':
                pass
            case '{':
                pass
            case _:
                res += string[i]


json_file = open('donnee.json', 'w')
data_file = open('donnee_film_wiki.txt', 'r')

#faire un truc pour que les dates apparaissent bien
#faire un truc pour faire en sorte que le texte entre <ref> et </ref> ne soit pas pris en compte
#pareil pour la chaine de caratère '&nsb'

for ligne in data_file:
    if ligne[1] == '-':
        #Ligne entre les lignes
        continue
    new_ligne = formatage(ligne)
    if ligne[0] == '!':
        #Ligne des titres
        pass




json_file.close()
data_file.close()