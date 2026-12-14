import csv
import json

# lire le CSV et convertir chaque ligne en dictionnaire
with open('input.csv', mode='r', newline='', encoding='utf-8') as csvfile:
    data = list(csv.DictReader(csvfile))

# écrire le résultat en JSON
with open('output.json', mode='w', encoding='utf-8') as jsonfile:
    json.dump(data, jsonfile, indent=4)

"""
import pandas as pd

# lire le CSV
df = pd.read_csv('input.csv')

# écrire en JSON (orientations possibles : 'records', 'split', etc.)
df.to_json('output.json', orient='records', indent=2, lines=True)
"""