import yfinance as yf
import pandas as pd
import datetime
import json

def fetch_data(symbol, name):
    try:
        ticker = yf.Ticker(symbol)
        todays_data = ticker.history(period='5d')
        if todays_data.empty:
            return {"name": name, "error": "No data"}

        last_quote = todays_data.iloc[-1]
        prev_quote = todays_data.iloc[-2] if len(todays_data) > 1 else last_quote

        close = last_quote['Close']
        prev_close = prev_quote['Close']
        pct_change = ((close - prev_close) / prev_close) * 100

        # Calculate DMA
        hist_200 = ticker.history(period='1y')
        dma20 = hist_200['Close'].rolling(window=20).mean().iloc[-1] if len(hist_200) >= 20 else None
        dma50 = hist_200['Close'].rolling(window=50).mean().iloc[-1] if len(hist_200) >= 50 else None
        dma200 = hist_200['Close'].rolling(window=200).mean().iloc[-1] if len(hist_200) >= 200 else None

        # MACD & RSI (simple calculation on last 60 days)
        hist_60 = ticker.history(period='3mo')

        # MACD
        exp1 = hist_60['Close'].ewm(span=12, adjust=False).mean()
        exp2 = hist_60['Close'].ewm(span=26, adjust=False).mean()
        macd = exp1 - exp2
        signal = macd.ewm(span=9, adjust=False).mean()
        histogram = macd - signal
        macd_val = macd.iloc[-1] if not macd.empty else None
        signal_val = signal.iloc[-1] if not signal.empty else None
        hist_val = histogram.iloc[-1] if not histogram.empty else None

        # RSI
        delta = hist_60['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        rsi_val = rsi.iloc[-1] if not rsi.empty else None

        return {
            "name": name,
            "close": close,
            "prev_close": prev_close,
            "pct_change": pct_change,
            "open": last_quote['Open'],
            "high": last_quote['High'],
            "low": last_quote['Low'],
            "dma20": dma20,
            "dma50": dma50,
            "dma200": dma200,
            "macd": macd_val,
            "signal": signal_val,
            "histogram": hist_val,
            "rsi": rsi_val,
            "timestamp": todays_data.index[-1].strftime("%Y-%m-%d %H:%M:%S")
        }
    except Exception as e:
        return {"name": name, "error": str(e)}

symbols = {
    "^NSEI": "Nifty 50",
    "^BSESN": "Sensex",
    "^NSEBANK": "Bank Nifty",
    "^INDIAVIX": "India VIX",
    "^GSPC": "S&P 500",
    "^DJI": "Dow Jones",
    "^IXIC": "Nasdaq",
    "^FTSE": "FTSE 100",
    "^GDAXI": "DAX",
    "^HSI": "Hang Seng",
    "^N225": "Nikkei 225",
    "000001.SS": "Shanghai",
    "DX-Y.NYB": "DXY Dollar Index",
    "^TNX": "US 10Y Yield",
    "INR=X": "USD/INR",
    "BZ=F": "Brent",
    "CL=F": "WTI"
}

results = {}
for sym, name in symbols.items():
    results[sym] = fetch_data(sym, name)

with open('market_data.json', 'w') as f:
    json.dump(results, f, indent=2)
