import json

json_file = open('donnee.json', 'w')
data_file = open('donnee_film_wiki.txt', 'r')

#faire un truc pour que les dates apparaissent bien
#faire un truc pour faire en sorte que le texte entre <ref> et </ref> ne soit pas pris en compte
#pareil pour la chaine de caratère '&nsb'

for ligne in data_file:
    if ligne[1] == '-':
        #Ligne entre les lignes
        continue
    if ligne[0] == '!':
        #Ligne des titres
        pass 



json_file.close()
data_file.close()