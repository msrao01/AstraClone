import requests
import json
import time
import random

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    'Accept': 'application/json, text/javascript, */*; q=0.01',
    'Accept-Language': 'en-US,en;q=0.9',
}

session = requests.Session()
# Visit home page first to get cookies
try:
    session.get('https://www.nseindia.com', headers=headers, timeout=10)
    time.sleep(2)

    # Try fetching Nifty option chain
    url = 'https://www.nseindia.com/api/option-chain-indices?symbol=NIFTY'
    response = session.get(url, headers=headers, timeout=10)
    if response.status_code == 200:
        data = response.json()
        print(f"Successfully fetched F&O data. Expiry dates: {data['records']['expiryDates'][:3]}")
    else:
        print(f"Failed to fetch F&O data. Status: {response.status_code}")
except Exception as e:
    print(f"Error fetching from NSE: {e}")
