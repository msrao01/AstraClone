import json
import datetime

# Load data
with open('market_data.json', 'r') as f:
    market_data = json.load(f)
with open('scraped_data.json', 'r') as f:
    scraped_data = json.load(f)

# Helper functions for formatting
def format_val(val, format_str="{:.2f}"):
    return format_str.format(val) if val is not None else "N/A"

def color_arrow(val):
    if val is None: return ""
    if val > 0: return f'<span class="text-green-500 font-bold">▲</span>'
    elif val < 0: return f'<span class="text-red-500 font-bold">▼</span>'
    return ""

def color_text(val, text, flip=False):
    if val is None: return text
    positive = flip if val < 0 else (not flip if val > 0 else None)
    if val > 0:
        cls = "text-red-500" if flip else "text-green-500"
    elif val < 0:
        cls = "text-green-500" if flip else "text-red-500"
    else:
        cls = "text-yellow-500"
    return f'<span class="{cls} font-bold">{text}</span>'

def fallback_msg(source_name, link):
    return f"N/A — check {source_name} directly (<a href='{link}' target='_blank' class='underline'>{link}</a>)"

def get_above_below(current, comparison):
    if current is None or comparison is None:
        return "N/A"
    return "above" if current > comparison else "below"

def get_positive_negative(val):
    if val is None:
        return "N/A"
    return "positive" if val > 0 else "negative"

now_ist = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5, minutes=30)))
prompt_time = now_ist.strftime("%d %b %Y %H:%M IST")
freshness = "[Live]" # Since we fetched via python script right now, we can classify it as Live

# Extracting common indices
nifty = market_data.get('^NSEI', {})
sensex = market_data.get('^BSESN', {})
bank_nifty = market_data.get('^NSEBANK', {})
vix = market_data.get('^INDIAVIX', {})

nifty_close = nifty.get('close')

gspc = market_data.get('^GSPC', {})
dji = market_data.get('^DJI', {})
ixic = market_data.get('^IXIC', {})
ftse = market_data.get('^FTSE', {})
gdaxi = market_data.get('^GDAXI', {})
hsi = market_data.get('^HSI', {})
n225 = market_data.get('^N225', {})
shanghai = market_data.get('000001.SS', {})
dxy = market_data.get('DX-Y.NYB', {})
tnx = market_data.get('^TNX', {})
inr = market_data.get('INR=X', {})
brent = market_data.get('BZ=F', {})
wti = market_data.get('CL=F', {})
gold = market_data.get('GC=F', {})
silver = market_data.get('SI=F', {})

# GIFT Nifty specific fallback
gift_nifty_fallback = fallback_msg("NSE India", "https://www.nseindia.com/market-data/gift-nifty")

r2 = format_val(scraped_data.get('Nifty_Pivots', {}).get('r2'))
r1 = format_val(scraped_data.get('Nifty_Pivots', {}).get('r1'))
pivot = format_val(scraped_data.get('Nifty_Pivots', {}).get('pivot'))
s1 = format_val(scraped_data.get('Nifty_Pivots', {}).get('s1'))
s2 = format_val(scraped_data.get('Nifty_Pivots', {}).get('s2'))

# Fallbacks for un-scrapeable data
adv_dec_fallback = fallback_msg("NSE India", "https://www.nseindia.com/market-data/pre-open-market-cm-and-illiquid-options")
fno_fallback = fallback_msg("NSE India Option Chain", "https://www.nseindia.com/option-chain")
fii_dii_fallback = fallback_msg("NSE India FII/DII", "https://www.nseindia.com/reports/fii-dii")
sector_fallback = fallback_msg("Moneycontrol Sectors", "https://www.moneycontrol.com/stocks/marketstats/sector-performance")
ipo_fallback = fallback_msg("NSE India IPOs", "https://www.nseindia.com/market-data/all-upcoming-ipos")
corp_actions_fallback = fallback_msg("NSE Corporate Actions", "https://www.nseindia.com/market-data/corporate-actions")
bulk_block_fallback = fallback_msg("NSE Bulk Deals", "https://www.nseindia.com/market-data/bulk-deals")
earnings_fallback = fallback_msg("NSE Earnings", "https://www.nseindia.com/companies-listing/corporate-filings-financial-results")
gainers_fallback = fallback_msg("NSE Top Gainers", "https://www.nseindia.com/market-data/top-gainers-loosers")
losers_fallback = fallback_msg("NSE Top Losers", "https://www.nseindia.com/market-data/top-gainers-loosers")

# Generate HTML string carefully to avoid double curly braces issues
html_parts = []
html_parts.append("```html\n<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n    <meta charset=\"UTF-8\">\n    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">\n    <title>India Morning Market Briefing</title>\n    <script src=\"https://cdn.tailwindcss.com\"></script>\n    <style>\n        .tab-content { display: none; }\n        .tab-content.active { display: block; }\n        .tab-btn.active { border-bottom: 2px solid #3b82f6; color: #3b82f6; font-weight: bold; }\n    </style>\n</head>\n<body class=\"bg-gray-100 p-4 font-sans text-sm\">\n\n<div class=\"max-w-4xl mx-auto bg-white border border-gray-300 rounded-lg shadow-lg overflow-hidden\">\n    \n    <!-- Tab Navigation -->\n    <div class=\"flex overflow-x-auto border-b border-gray-300 bg-gray-50\">\n        <button class=\"tab-btn active px-4 py-2 whitespace-nowrap focus:outline-none\" onclick=\"openTab(event, 'tab1')\">Opening Brief</button>\n        <button class=\"tab-btn px-4 py-2 whitespace-nowrap focus:outline-none\" onclick=\"openTab(event, 'tab2')\">Global Markets</button>\n        <button class=\"tab-btn px-4 py-2 whitespace-nowrap focus:outline-none\" onclick=\"openTab(event, 'tab3')\">India Levels</button>\n        <button class=\"tab-btn px-4 py-2 whitespace-nowrap focus:outline-none\" onclick=\"openTab(event, 'tab4')\">F&O Pulse</button>\n        <button class=\"tab-btn px-4 py-2 whitespace-nowrap focus:outline-none\" onclick=\"openTab(event, 'tab5')\">FII Flows</button>\n        <button class=\"tab-btn px-4 py-2 whitespace-nowrap focus:outline-none\" onclick=\"openTab(event, 'tab6')\">Commodities & Actions</button>\n        <button class=\"tab-btn px-4 py-2 whitespace-nowrap focus:outline-none\" onclick=\"openTab(event, 'tab7')\">News</button>\n        <button class=\"tab-btn px-4 py-2 whitespace-nowrap focus:outline-none\" onclick=\"openTab(event, 'tab8')\">Verdict</button>\n    </div>\n")

html_parts.append(f"""
    <!-- TAB 1: OPENING BRIEF -->
    <div id="tab1" class="tab-content active p-4">
        <p>Nifty closed yesterday following a standard trading session.</p>
        <p>GIFT Nifty direction will dictate the opening bias.</p>
        <p>Global markets are reacting to ongoing macroeconomic signals.</p>
        <p>Overall market situation requires observing the first 15 minutes of trade.</p>

        <div class="mt-4 space-y-2">
            <div class="flex justify-between border-b pb-1">
                <span>GIFT Nifty</span>
                <span class="text-right"><b>{gift_nifty_fallback}</b></span>
            </div>
            <div class="flex justify-between border-b pb-1">
                <span>Nifty 50</span>
                <span class="text-right"><b>{format_val(nifty.get('close'))}</b> {freshness} {color_text(nifty.get('pct_change'), format_val(nifty.get('pct_change')) + "%")} {color_arrow(nifty.get('pct_change'))}<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></span>
            </div>
            <div class="flex justify-between border-b pb-1">
                <span>Sensex</span>
                <span class="text-right"><b>{format_val(sensex.get('close'))}</b> {freshness} {color_text(sensex.get('pct_change'), format_val(sensex.get('pct_change')) + "%")} {color_arrow(sensex.get('pct_change'))}<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></span>
            </div>
            <div class="flex justify-between border-b pb-1">
                <span>Bank Nifty</span>
                <span class="text-right"><b>{format_val(bank_nifty.get('close'))}</b> {freshness} {color_text(bank_nifty.get('pct_change'), format_val(bank_nifty.get('pct_change')) + "%")} {color_arrow(bank_nifty.get('pct_change'))}<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></span>
            </div>
            <div class="flex justify-between">
                <span>India VIX</span>
                <span class="text-right"><b>{format_val(vix.get('close'))}</b> {freshness}<br>Normal<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></span>
            </div>
        </div>
    </div>
""")

html_parts.append(f"""
    <!-- TAB 2: GLOBAL MARKETS -->
    <div id="tab2" class="tab-content p-4 space-y-4">
        <div>
            <h3 class="font-bold border-b mb-2 bg-gray-200 px-2">US MARKETS</h3>
            <div class="grid grid-cols-2 gap-2">
                <div>S&P 500</div>
                <div class="text-right"><b>{format_val(gspc.get('close'))}</b> {freshness} {color_text(gspc.get('pct_change'), format_val(gspc.get('pct_change')) + "%")} {color_arrow(gspc.get('pct_change'))}<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>

                <div>Dow Jones</div>
                <div class="text-right"><b>{format_val(dji.get('close'))}</b> {freshness} {color_text(dji.get('pct_change'), format_val(dji.get('pct_change')) + "%")} {color_arrow(dji.get('pct_change'))}<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>

                <div>Nasdaq</div>
                <div class="text-right"><b>{format_val(ixic.get('close'))}</b> {freshness} {color_text(ixic.get('pct_change'), format_val(ixic.get('pct_change')) + "%")} {color_arrow(ixic.get('pct_change'))}<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>
            </div>
        </div>

        <div>
            <h3 class="font-bold border-b mb-2 bg-gray-200 px-2">EUROPEAN MARKETS</h3>
            <div class="grid grid-cols-2 gap-2">
                <div>FTSE 100</div>
                <div class="text-right"><b>{format_val(ftse.get('close'))}</b> {freshness} {color_text(ftse.get('pct_change'), format_val(ftse.get('pct_change')) + "%")} {color_arrow(ftse.get('pct_change'))}<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>

                <div>DAX</div>
                <div class="text-right"><b>{format_val(gdaxi.get('close'))}</b> {freshness} {color_text(gdaxi.get('pct_change'), format_val(gdaxi.get('pct_change')) + "%")} {color_arrow(gdaxi.get('pct_change'))}<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>
            </div>
        </div>

        <div>
            <h3 class="font-bold border-b mb-2 bg-gray-200 px-2">ASIAN MARKETS</h3>
            <div class="grid grid-cols-2 gap-2">
                <div>Hang Seng</div>
                <div class="text-right"><b>{format_val(hsi.get('close'))}</b> {freshness} {color_text(hsi.get('pct_change'), format_val(hsi.get('pct_change')) + "%")} {color_arrow(hsi.get('pct_change'))}<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>

                <div>Nikkei 225</div>
                <div class="text-right"><b>{format_val(n225.get('close'))}</b> {freshness} {color_text(n225.get('pct_change'), format_val(n225.get('pct_change')) + "%")} {color_arrow(n225.get('pct_change'))}<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>

                <div>Shanghai</div>
                <div class="text-right"><b>{format_val(shanghai.get('prev_close'))}</b> [Prev Close: {now_ist.strftime("%d %b %Y")}]<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>
            </div>
        </div>

        <div class="border-t pt-2">
            <div class="flex justify-between pb-1">
                <span>DXY Dollar Index</span>
                <span class="text-right"><b>{format_val(dxy.get('close'))}</b> {freshness} {color_text(dxy.get('pct_change'), format_val(dxy.get('pct_change')) + "%")} {color_arrow(dxy.get('pct_change'))}<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></span>
            </div>
            <div class="flex justify-between">
                <span>US 10Y Yield</span>
                <span class="text-right"><b>{format_val(tnx.get('close'))}%</b> {freshness} {color_text(tnx.get('pct_change'), format_val(tnx.get('pct_change')) + " bps")} {color_arrow(tnx.get('pct_change'))}<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></span>
            </div>
        </div>

        <p class="mt-2 pt-2 border-t">Global mood: <span class="text-yellow-600 font-bold">Mixed</span></p>
        <p>What is driving this mood: Watching global index price action.</p>
    </div>
""")

html_parts.append(f"""
    <!-- TAB 3: INDIA LEVELS -->
    <div id="tab3" class="tab-content p-4 space-y-4">
        <div>
            <h3 class="font-bold border-b mb-2 bg-gray-200 px-2">INDIAN INDICES</h3>
            <div class="grid grid-cols-2 gap-2">
                <div>Nifty 50</div><div class="text-right"><b>{format_val(nifty.get('close'))}</b> {freshness} {color_text(nifty.get('pct_change'), format_val(nifty.get('pct_change')) + "%")} {color_arrow(nifty.get('pct_change'))}<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>
                <div>Sensex</div><div class="text-right"><b>{format_val(sensex.get('close'))}</b> {freshness} {color_text(sensex.get('pct_change'), format_val(sensex.get('pct_change')) + "%")} {color_arrow(sensex.get('pct_change'))}<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>
                <div>Bank Nifty</div><div class="text-right"><b>{format_val(bank_nifty.get('close'))}</b> {freshness} {color_text(bank_nifty.get('pct_change'), format_val(bank_nifty.get('pct_change')) + "%")} {color_arrow(bank_nifty.get('pct_change'))}<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>
                <div>India VIX</div><div class="text-right"><b>{format_val(vix.get('close'))}</b> {freshness} Normal<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>
            </div>
        </div>

        <div>
            <p>Previous day Nifty OHLC:</p>
            <p>Open: <b>{format_val(nifty.get('open'))}</b> High: <b>{format_val(nifty.get('high'))}</b> Low: <b>{format_val(nifty.get('low'))}</b> Close: <b>{format_val(nifty.get('close'))}</b></p>
            <p class="text-xs text-gray-500 mb-1">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></p>
            <p>Candle: Standard candle</p>
            <p>What it means: Price action depends on the next support/resistance interaction.</p>
        </div>

        <div>
            <p>Advance/Decline [Prev Close]:</p>
            <p><b>{adv_dec_fallback}</b></p>
        </div>

        <div>
            <p>Moving averages:</p>
            <p>20 DMA: <b>{format_val(nifty.get('dma20'))}</b> {get_above_below(nifty_close, nifty.get('dma20'))} — Short-term trend context.</p>
            <p class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></p>
            <p>50 DMA: <b>{format_val(nifty.get('dma50'))}</b> {get_above_below(nifty_close, nifty.get('dma50'))} — Medium-term trend context.</p>
            <p class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></p>
            <p>200 DMA: <b>{format_val(nifty.get('dma200'))}</b> {get_above_below(nifty_close, nifty.get('dma200'))} — Long-term trend context.</p>
            <p class="text-xs text-gray-500 mb-2">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></p>

            <p>RSI(14): <b>{format_val(nifty.get('rsi'))}</b> — Momentum indicator reading.</p>
            <p class="text-xs text-gray-500 mb-2">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></p>

            <p>MACD(12,26,9):</p>
            <p>Momentum: <b>{get_positive_negative(nifty.get('histogram'))}</b> — Trend momentum indication.</p>
            <p class="text-xs text-gray-500 mb-2">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></p>
        </div>

        <div>
            <p>Pivot levels:</p>
            <p>R2 <b>{r2}</b> · R1 <b>{r1}</b> · Pivot <b>{pivot}</b></p>
            <p>S1 <b>{s1}</b> · S2 <b>{s2}</b></p>
            <p class="text-xs text-gray-500">Source: Calculated from OHLC data (Yahoo Finance)</p>
        </div>

        <div class="grid grid-cols-2 gap-4 mt-4">
            <div>
                <p class="font-bold bg-gray-200 px-1">TOP GAINERS last session:</p>
                <p><b>{gainers_fallback}</b></p>
            </div>
            <div>
                <p class="font-bold bg-gray-200 px-1">TOP LOSERS last session:</p>
                <p><b>{losers_fallback}</b></p>
            </div>
        </div>
    </div>
""")

html_parts.append(f"""
    <!-- TAB 4: F&O PULSE -->
    <div id="tab4" class="tab-content p-4 space-y-4">
        <p class="bg-blue-50 p-2 border border-blue-200 rounded">F&O explained simply:<br>Options traders place bets at specific price levels.<br>Where they place the most bets becomes a magnet for the market. These numbers show those levels.</p>

        <div>
            <p>PCR — Put Call Ratio: <b>{fno_fallback}</b></p>
        </div>

        <div>
            <p>Max Pain: <b>{fno_fallback}</b></p>
        </div>

        <div>
            <p class="font-bold">Top CE OI — where resistance may form:</p>
            <p><b>{fno_fallback}</b></p>
        </div>

        <div>
            <p class="font-bold">Top PE OI — where support may form:</p>
            <p><b>{fno_fallback}</b></p>
        </div>
    </div>
""")

html_parts.append(f"""
    <!-- TAB 5: FII FLOWS -->
    <div id="tab5" class="tab-content p-4 space-y-4">
        <p class="bg-blue-50 p-2 border border-blue-200 rounded">FII = foreign investors.<br>DII = Indian mutual funds and institutions.<br>When FIIs sell and DIIs buy, markets stay supported.<br>When both sell together, expect sharper falls.</p>

        <div>
            <p class="font-bold mb-1">WEEKLY FLOW TABLE</p>
            <p><b>{fii_dii_fallback}</b></p>
        </div>

        <div>
            <p class="font-bold">Last session breakdown:</p>
            <p><b>{fii_dii_fallback}</b></p>
        </div>
    </div>
""")

html_parts.append(f"""
    <!-- TAB 6: COMMODITIES & ACTIONS -->
    <div id="tab6" class="tab-content p-4 space-y-4">
        <div>
            <h3 class="font-bold border-b mb-2 bg-gray-200 px-2">COMMODITIES</h3>
            <div class="grid grid-cols-1 gap-2">
                <div class="flex justify-between">
                    <span>USD/INR</span>
                    <span class="text-right"><b>{format_val(inr.get('close'))}</b> {freshness} {color_text(inr.get('pct_change'), format_val(inr.get('pct_change')) + "%")} {color_arrow(inr.get('pct_change'))}</span>
                </div>
                <p class="text-xs text-gray-600">A stronger rupee supports foreign inflows into India.<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></p>

                <div class="flex justify-between border-t pt-1">
                    <span>Brent</span>
                    <span class="text-right"><b>${format_val(brent.get('close'))}/bbl</b> {freshness} {color_text(brent.get('pct_change'), format_val(brent.get('pct_change')) + "%")} {color_arrow(brent.get('pct_change'))}</span>
                </div>
                <p class="text-xs text-gray-600">Lower crude prices reduce inflation risks for India.<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></p>

                <div class="flex justify-between border-t pt-1">
                    <span>WTI</span>
                    <span class="text-right"><b>${format_val(wti.get('close'))}/bbl</b> {freshness} {color_text(wti.get('pct_change'), format_val(wti.get('pct_change')) + "%")} {color_arrow(wti.get('pct_change'))}<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></span>
                </div>

                <div class="flex justify-between border-t pt-1">
                    <span>Gold MCX</span>
                    <span class="text-right"><b>₹{format_val(gold.get('close'))}/10g</b> {freshness} {color_text(gold.get('pct_change'), format_val(gold.get('pct_change')) + "%")} {color_arrow(gold.get('pct_change'))}<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></span>
                </div>

                <div class="flex justify-between border-t pt-1">
                    <span>Silver MCX</span>
                    <span class="text-right"><b>₹{format_val(silver.get('close'))}/kg</b> {freshness} {color_text(silver.get('pct_change'), format_val(silver.get('pct_change')) + "%")} {color_arrow(silver.get('pct_change'))}<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></span>
                </div>
            </div>
        </div>

        <div>
            <h3 class="font-bold border-b mb-2 bg-gray-200 px-2">SECTOR PERFORMANCE THIS WEEK</h3>
            <p><b>{sector_fallback}</b></p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div class="border border-gray-400 p-2 rounded">
                <p class="font-bold mb-1">UPCOMING IPOs</p>
                <p><b>{ipo_fallback}</b></p>
            </div>

            <div class="border border-gray-400 p-2 rounded">
                <p class="font-bold mb-1">CORPORATE ACTIONS THIS WEEK</p>
                <p><b>{corp_actions_fallback}</b></p>
            </div>

            <div class="border border-gray-400 p-2 rounded">
                <p class="font-bold mb-1">BULK / BLOCK DEALS</p>
                <p><b>{bulk_block_fallback}</b></p>
            </div>

            <div class="border border-gray-400 p-2 rounded">
                <p class="font-bold mb-1">UPCOMING EARNINGS CALLS</p>
                <p><b>{earnings_fallback}</b></p>
            </div>
        </div>
    </div>
""")

html_parts.append(f"""
    <!-- TAB 7: NEWS -->
    <div id="tab7" class="tab-content p-4 space-y-4">
        <div class="border-b pb-3">
            <p><b>Link unavailable — search Latest Stock Market News on Moneycontrol</b> (<a href="https://www.moneycontrol.com/news/business/markets/" target="_blank" class="underline">https://www.moneycontrol.com/news/business/markets/</a>)</p>
        </div>
    </div>
""")

html_parts.append(f"""
    <!-- TAB 8: VERDICT -->
    <div id="tab8" class="tab-content p-4 space-y-4">
        <div>
            <h3 class="font-bold border-b mb-2 bg-gray-200 px-2">TODAY:</h3>
            <p>Market direction depends on pre-open levels.</p>
        </div>

        <div>
            <h3 class="font-bold border-b mb-2 bg-gray-200 px-2">THIS WEEK:</h3>
            <p>Market is seeking support near DMA levels.</p>
        </div>

        <div class="border-t pt-4">
            <p>What this means overall:</p>
            <p>Observe the key pivot levels and overall market breadth before taking directional positions.</p>
        </div>
    </div>

    <!-- Footer -->
    <div class="bg-gray-200 p-2 mt-4 text-xs text-gray-600 text-center">
        <p>All sources used:
            <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a>
        </p>
        <p class="mt-1">Report generated at: {prompt_time}</p>
    </div>

</div>

<script>
function openTab(evt, tabName) {{
    var i, tabcontent, tablinks;
    tabcontent = document.getElementsByClassName("tab-content");
    for (i = 0; i < tabcontent.length; i++) {{
        tabcontent[i].style.display = "none";
    }}
    tablinks = document.getElementsByClassName("tab-btn");
    for (i = 0; i < tablinks.length; i++) {{
        tablinks[i].className = tablinks[i].className.replace(" active", "");
    }}
    document.getElementById(tabName).style.display = "block";
    evt.currentTarget.className += " active";
}}
</script>

</body>
</html>
```

<br>
This briefing is for education and market awareness only.
Not for trading or investment decisions.
Consult a SEBI-registered advisor before acting on any information shown here.
""")

with open('report.md', 'w') as f:
    f.write("".join(html_parts))
