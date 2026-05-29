import yfinance as yf
import json

symbols = {
    "GC=F": "Gold",
    "SI=F": "Silver"
}

results = {}
for sym, name in symbols.items():
    try:
        ticker = yf.Ticker(sym)
        todays_data = ticker.history(period='5d')
        if todays_data.empty:
            results[sym] = {"name": name, "error": "No data"}
            continue

        last_quote = todays_data.iloc[-1]
        prev_quote = todays_data.iloc[-2] if len(todays_data) > 1 else last_quote

        close = last_quote['Close']
        prev_close = prev_quote['Close']
        pct_change = ((close - prev_close) / prev_close) * 100

        results[sym] = {
            "name": name,
            "close": close,
            "prev_close": prev_close,
            "pct_change": pct_change,
            "timestamp": todays_data.index[-1].strftime("%Y-%m-%d %H:%M:%S")
        }
    except Exception as e:
        results[sym] = {"name": name, "error": str(e)}

with open('market_data.json', 'r') as f:
    existing_data = json.load(f)

existing_data.update(results)

with open('market_data.json', 'w') as f:
    json.dump(existing_data, f, indent=2)
