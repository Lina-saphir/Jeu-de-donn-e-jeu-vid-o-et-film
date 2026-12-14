import json

def formatage(string):
    """fait en sorte que les dates apparaissent bien, que les liens ne soient plus la,
    enleve la chaine de caractere '&nbsp et enlève les [[]]'"""
    res = ""
    i = 0
    while i < len(string):
        match(string[i]):
            case '<':
                if string[i:i+5] == "<ref>":
                    i += 4
                    while string[i] != '<' and i < len(string):
                        i += 1
                    if string[i] == '<' and string[i+1] == "/":
                        i += 5
            case '[':
                i += 1
                continue
            case ']':
                i += 1
                continue
            case '&':
                if string[i:i+5] == '&nbsp':
                    i += 4
            case '{':
                if string[i:i+6] == '{dts|' :
                    while string[i] != '}':
                        res += string[i]
                        i+=1
            case _:
                res += string[i]
        i += 1
    return res


print(formatage('! Title !! Director !! Release date !! Budget !! Worldwide box office !! [[Rotten Tomatoes]] !! [[Metacritic]] !! [[CinemaScore]]<ref> name="CinemaScore"{{cite web |url=https://www.cinemascore.com/ |title=CinemaScore |publisher=[[CinemaScore]] |access-date=April 14, 2022 |archive-url= https://web.archive.org/web/20220413083139/https://www.cinemascore.com/ |archive-date=April 13, 2022 |url-status=live }}</ref>!! Distributor !! Original game publisher|-'))

""" 
json_file = open('donnee.json', 'w')
data_file = open('donnee_film_wiki.txt', 'r')

#faire un truc pour que les dates apparaissent bien
#faire un truc pour faire en sorte que le texte entre <ref> et </ref> ne soit pas pris en compte
#pareil pour la chaine de caratère '&nbsp'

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
"""