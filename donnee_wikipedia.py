import json

def formatage(string):
    """fait en sorte que les dates apparaissent bien, que les liens ne soient plus la,
    enleve la chaine de caractere '&nbsp et enlève les [[]]'"""
    res = ""
    i = 1
    while i < len(string):
        match(string[i]):
            case '<':
                if string[i:i+4] == "<ref":
                    i += 4
                    while string[i] != '<' and i < len(string):
                        i += 1
                    if string[i] == '<' and string[i+1] == "/":
                        i += 5
                elif string[i:i+4] == "<hr>":
                    i+=3
                    res += ' '
            case '[':
                i += 1
                continue
            case ']':
                i += 1
                continue
            case '\'':
                if string[i+1] == '\'':
                    i+=1
                else:
                    res+=string[i]
            case '&':
                if string[i:i+5] == '&nbsp':
                    i += 5
            case '{':
                if string[i:i+1] == '{' :
                    while string[i] != '|':
                        i+=1
                    i+=1
                    while string[i] != '}':
                        res += string[i]
                        i+=1
                    i+=1
            case '\n':
                i += 1
                continue
            case 'r':
                if string[i:i+7]=='rowspan':
                    while string[i] != '|':
                        i+=1
                else:
                    res += string[i]
            case _:
                res += string[i]
        i += 1
    return res


json_file = open('donnee.json', 'w')
data_file = open('donnee_film_wiki.txt', 'r')

#faire un truc pour que les dates apparaissent bien
#faire un truc pour faire en sorte que le texte entre <ref> et </ref> ne soit pas pris en compte
#pareil pour la chaine de caratère '&nbsp'
film = {}
for ligne in data_file:
    if ligne[1] == '-':
        #Ligne entre les lignes
        continue
    new_ligne = formatage(ligne)
    if ligne[0] == '!':
        #Ligne des titres
        liste_titre = formatage(ligne[1::]).split('!!')
    else:
        liste_elt = formatage(ligne[1::]).split('||')
        for i in range(len(liste_elt)):
            film[liste_titre[i]] = liste_elt[i]
    print(json.dumps(film, indent=4))


json_file.close()
data_file.close() 