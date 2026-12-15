import json

def formatage(string):
    """fait en sorte que les dates apparaissent bien, que les liens ne soient plus la,
    enleve la chaine de caractere '&nbsp et enlève les [[]]'"""
    res = ""
    i = 0
    while i < len(string):
        match(string[i]):
            case '<':
                if string[i:i+4] == "<ref":
                    while string[i:i+6] != "</ref>":
                        i += 1
                    i += 5
                elif string[i:i+4] == "<hr>":
                    i += 3
                    res += ', '
            case '[':
                if string[i:i+2] == '[[':
                    i += 2
                    lien = ""
                    while string[i:i+2] != ']]':
                        if string[i] == '|':
                            lien = ""
                        elif string[i:i+2] == "''":
                            i += 1
                        else:
                            lien += string[i]
                        i += 1
                    res += lien
                    i += 1
            case '\'':
                if string[i:i+2] == "''":
                    i += 1
                else:
                    res += string[i]
            case '&':
                if string[i:i+6] == '&nbsp;':
                    res += ' '
                    i += 5
                else:
                    res += string[i]
            case '{':
                i += 2
                nom = ""
                while string[i] != '|':
                    nom += string[i]
                    i += 1
                i += 1
                contenu = ""
                while string[i] != '}':
                    contenu += string[i]
                    i += 1
                i += 1
                if nom == 'dts':
                    annee, mois, jour = contenu.split('|')
                    contenu = annee + '-' + mois.zfill(2) + '-' + jour.zfill(2)
                res += contenu
            case '\n':
                pass
            case _:
                res += string[i]
        i += 1
    return res


data_file = open('donnee_film_wiki.txt', 'r', encoding='utf-8')
#faire un truc pour que les dates apparaissent bien
#faire un truc pour faire en sorte que le texte entre <ref> et </ref> ne soit pas pris en compte
#pareil pour la chaine de caratère '&nbsp'
films = []
reste = {}
for ligne in data_file:
    if ligne.startswith('|-'):
        continue
    if ligne[0] == '!':
        liste_titre = [t.strip() for t in formatage(ligne[1:]).split('!!')]
    else:
        liste_elt = formatage(ligne[1:]).split('||')
        film = {}
        k = 0
        for titre in liste_titre:
            if titre in reste and reste[titre][1] > 0:
                film[titre] = reste[titre][0]
                reste[titre][1] -= 1
            else:
                elt = liste_elt[k].strip()
                k += 1
                if elt.startswith('rowspan'):
                    debut, elt = elt.split('|', 1)
                    elt = elt.strip()
                    reste[titre] = [elt, int(debut.split('"')[1]) - 1]
                film[titre] = elt
        films.append(film)

data_file.close()

json_file = open('donnee.json', 'w', encoding='utf-8')
json.dump(films, json_file, indent=4, ensure_ascii=False)
json_file.close()
