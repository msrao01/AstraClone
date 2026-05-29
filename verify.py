import json

with open('market_data.json', 'r') as f:
    market = json.load(f)
with open('scraped_data.json', 'r') as f:
    scraped = json.load(f)

print(f"Indices fetched: {len(market)}")
print(f"Nifty Close: {market.get('^NSEI', {}).get('close')}")
print(f"Nifty Pivots: {scraped.get('Nifty_Pivots', {}).get('pivot')}")
print("Verification complete.")
