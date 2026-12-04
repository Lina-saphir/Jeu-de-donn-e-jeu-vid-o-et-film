"""DO NOT RUN TWICE"""
#permet de télécharger les données depuis la base de kagglehub
#EXTREMEMENT LOURD -> on devrait trier les données avant de les télécharger mais pas trouvé comment faire
#le path est donné suite à l'exécution, faut aller chercher dans les fichiers pour trouver ce qu'on veut

import kagglehub
from kagglehub import KaggleDatasetAdapter

# Download latest version
path = kagglehub.dataset_download("ashirwadsangwan/imdb-dataset")

print("Path to IMDB dataset (= donnees films) files:", path)

path = kagglehub.dataset_download("fronkongames/steam-games-dataset")

print("Path to Steam dataset (= donnees jeux) files:", path)
