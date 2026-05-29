import json

# Keep only the valid scraped data (Nifty Pivots) and remove the mocked items
with open('scraped_data.json', 'r') as f:
    data = json.load(f)

# The only piece of valid non-mocked scraped data was the Nifty Pivots calculated from YF data.
valid_data = {}
if 'Nifty_Pivots' in data:
    valid_data['Nifty_Pivots'] = data['Nifty_Pivots']

with open('scraped_data.json', 'w') as f:
    json.dump(valid_data, f, indent=2)
