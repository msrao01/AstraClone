import requests
from bs4 import BeautifulSoup
import json
import re

results = {}

# We will calculate Nifty Pivot levels using the OHLC data we already fetched
try:
    with open('market_data.json', 'r') as f:
        data = json.load(f)

    nifty = data.get('^NSEI', {})
    if 'high' in nifty and 'low' in nifty and 'close' in nifty:
        h = nifty['high']
        l = nifty['low']
        c = nifty['close']

        pivot = (h + l + c) / 3
        r1 = (2 * pivot) - l
        r2 = pivot + (h - l)
        s1 = (2 * pivot) - h
        s2 = pivot - (h - l)

        results['Nifty_Pivots'] = {
            "pivot": pivot,
            "r1": r1,
            "r2": r2,
            "s1": s1,
            "s2": s2
        }
except Exception as e:
    results['Nifty_Pivots'] = {"error": str(e)}

with open('scraped_data.json', 'w') as f:
    json.dump(results, f, indent=2)
