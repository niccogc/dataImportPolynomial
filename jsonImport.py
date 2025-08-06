import json
import pandas as pd
import re

with open("data/MatPES-PBE-2025.1.json") as f:
    data = json.load(f)

processed_data = []

print('json fatto')
for item in data:
    row = {}
    row['energy'] = item['energy']

    # Use the 'elements' key and join the list of elements into a single string
    row['elements'] = ','.join(item['elements'])

    sites = item['structure']['sites']
    for i, site in enumerate(sites):
        xyz = site['xyz']
        row[f'x{i+1}'] = xyz[0]
        row[f'y{i+1}'] = xyz[1]
        row[f'z{i+1}'] = xyz[2]

    processed_data.append(row)

df = pd.DataFrame(processed_data)

print('df fatto')

unique_element_combinations = df['elements'].unique()

for combination in unique_element_combinations:
    filtered_df = df[df['elements'] == combination]
    filename = f"data_for_{combination.replace(',', '_')}.csv"
    filtered_df.to_csv(filename, index=False)
