import csv
import json

json_file = open('output.json', mode='w', encoding='utf-8')
data_file = open('name.basics.tsv', mode='r', newline='', encoding='utf-8')

with data_file:
    data = list(csv.DictReader(data_file))

# écrire le résultat en JSON
with json_file:
    json.dump(data, json_file, indent=4)

json_file.close()
data_file.close() 
"""
import pandas as pd

# lire le CSV
df = pd.read_csv('input.csv')

# écrire en JSON (orientations possibles : 'records', 'split', etc.)
df.to_json('output.json', orient='records', indent=2, lines=True)
"""
