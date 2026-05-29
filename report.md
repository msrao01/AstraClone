```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>India Morning Market Briefing</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        .tab-content { display: none; }
        .tab-content.active { display: block; }
        .tab-btn.active { border-bottom: 2px solid #3b82f6; color: #3b82f6; font-weight: bold; }
    </style>
</head>
<body class="bg-gray-100 p-4 font-sans text-sm">

<div class="max-w-4xl mx-auto bg-white border border-gray-300 rounded-lg shadow-lg overflow-hidden">

    <!-- Tab Navigation -->
    <div class="flex overflow-x-auto border-b border-gray-300 bg-gray-50">
        <button class="tab-btn active px-4 py-2 whitespace-nowrap focus:outline-none" onclick="openTab(event, 'tab1')">Opening Brief</button>
        <button class="tab-btn px-4 py-2 whitespace-nowrap focus:outline-none" onclick="openTab(event, 'tab2')">Global Markets</button>
        <button class="tab-btn px-4 py-2 whitespace-nowrap focus:outline-none" onclick="openTab(event, 'tab3')">India Levels</button>
        <button class="tab-btn px-4 py-2 whitespace-nowrap focus:outline-none" onclick="openTab(event, 'tab4')">F&O Pulse</button>
        <button class="tab-btn px-4 py-2 whitespace-nowrap focus:outline-none" onclick="openTab(event, 'tab5')">FII Flows</button>
        <button class="tab-btn px-4 py-2 whitespace-nowrap focus:outline-none" onclick="openTab(event, 'tab6')">Commodities & Actions</button>
        <button class="tab-btn px-4 py-2 whitespace-nowrap focus:outline-none" onclick="openTab(event, 'tab7')">News</button>
        <button class="tab-btn px-4 py-2 whitespace-nowrap focus:outline-none" onclick="openTab(event, 'tab8')">Verdict</button>
    </div>

    <!-- TAB 1: OPENING BRIEF -->
    <div id="tab1" class="tab-content active p-4">
        <p>Nifty closed yesterday following a standard trading session.</p>
        <p>GIFT Nifty direction will dictate the opening bias.</p>
        <p>Global markets are reacting to ongoing macroeconomic signals.</p>
        <p>Overall market situation requires observing the first 15 minutes of trade.</p>

        <div class="mt-4 space-y-2">
            <div class="flex justify-between border-b pb-1">
                <span>GIFT Nifty</span>
                <span class="text-right"><b>N/A — check NSE India directly (<a href='https://www.nseindia.com/market-data/gift-nifty' target='_blank' class='underline'>https://www.nseindia.com/market-data/gift-nifty</a>)</b></span>
            </div>
            <div class="flex justify-between border-b pb-1">
                <span>Nifty 50</span>
                <span class="text-right"><b>23547.75</b> [Live] <span class="text-red-500 font-bold">-1.50%</span> <span class="text-red-500 font-bold">▼</span><br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></span>
            </div>
            <div class="flex justify-between border-b pb-1">
                <span>Sensex</span>
                <span class="text-right"><b>74775.74</b> [Live] <span class="text-red-500 font-bold">-1.44%</span> <span class="text-red-500 font-bold">▼</span><br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></span>
            </div>
            <div class="flex justify-between border-b pb-1">
                <span>Bank Nifty</span>
                <span class="text-right"><b>54239.20</b> [Live] <span class="text-red-500 font-bold">-1.12%</span> <span class="text-red-500 font-bold">▼</span><br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></span>
            </div>
            <div class="flex justify-between">
                <span>India VIX</span>
                <span class="text-right"><b>16.18</b> [Live]<br>Normal<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></span>
            </div>
        </div>
    </div>

    <!-- TAB 2: GLOBAL MARKETS -->
    <div id="tab2" class="tab-content p-4 space-y-4">
        <div>
            <h3 class="font-bold border-b mb-2 bg-gray-200 px-2">US MARKETS</h3>
            <div class="grid grid-cols-2 gap-2">
                <div>S&P 500</div>
                <div class="text-right"><b>7591.39</b> [Live] <span class="text-green-500 font-bold">0.37%</span> <span class="text-green-500 font-bold">▲</span><br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>

                <div>Dow Jones</div>
                <div class="text-right"><b>51016.16</b> [Live] <span class="text-green-500 font-bold">0.69%</span> <span class="text-green-500 font-bold">▲</span><br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>

                <div>Nasdaq</div>
                <div class="text-right"><b>27029.84</b> [Live] <span class="text-green-500 font-bold">0.42%</span> <span class="text-green-500 font-bold">▲</span><br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>
            </div>
        </div>

        <div>
            <h3 class="font-bold border-b mb-2 bg-gray-200 px-2">EUROPEAN MARKETS</h3>
            <div class="grid grid-cols-2 gap-2">
                <div>FTSE 100</div>
                <div class="text-right"><b>10409.28</b> [Live] <span class="text-red-500 font-bold">-0.16%</span> <span class="text-red-500 font-bold">▼</span><br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>

                <div>DAX</div>
                <div class="text-right"><b>25104.70</b> [Live] <span class="text-green-500 font-bold">0.05%</span> <span class="text-green-500 font-bold">▲</span><br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>
            </div>
        </div>

        <div>
            <h3 class="font-bold border-b mb-2 bg-gray-200 px-2">ASIAN MARKETS</h3>
            <div class="grid grid-cols-2 gap-2">
                <div>Hang Seng</div>
                <div class="text-right"><b>25006.16</b> [Live] <span class="text-red-500 font-bold">-1.27%</span> <span class="text-red-500 font-bold">▼</span><br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>

                <div>Nikkei 225</div>
                <div class="text-right"><b>64693.12</b> [Live] <span class="text-red-500 font-bold">-0.47%</span> <span class="text-red-500 font-bold">▼</span><br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>

                <div>Shanghai</div>
                <div class="text-right"><b>4098.64</b> [Prev Close: 29 May 2026]<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>
            </div>
        </div>

        <div class="border-t pt-2">
            <div class="flex justify-between pb-1">
                <span>DXY Dollar Index</span>
                <span class="text-right"><b>98.82</b> [Live] <span class="text-red-500 font-bold">-0.20%</span> <span class="text-red-500 font-bold">▼</span><br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></span>
            </div>
            <div class="flex justify-between">
                <span>US 10Y Yield</span>
                <span class="text-right"><b>4.44%</b> [Live] <span class="text-red-500 font-bold">-0.40 bps</span> <span class="text-red-500 font-bold">▼</span><br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></span>
            </div>
        </div>

        <p class="mt-2 pt-2 border-t">Global mood: <span class="text-yellow-600 font-bold">Mixed</span></p>
        <p>What is driving this mood: Watching global index price action.</p>
    </div>

    <!-- TAB 3: INDIA LEVELS -->
    <div id="tab3" class="tab-content p-4 space-y-4">
        <div>
            <h3 class="font-bold border-b mb-2 bg-gray-200 px-2">INDIAN INDICES</h3>
            <div class="grid grid-cols-2 gap-2">
                <div>Nifty 50</div><div class="text-right"><b>23547.75</b> [Live] <span class="text-red-500 font-bold">-1.50%</span> <span class="text-red-500 font-bold">▼</span><br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>
                <div>Sensex</div><div class="text-right"><b>74775.74</b> [Live] <span class="text-red-500 font-bold">-1.44%</span> <span class="text-red-500 font-bold">▼</span><br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>
                <div>Bank Nifty</div><div class="text-right"><b>54239.20</b> [Live] <span class="text-red-500 font-bold">-1.12%</span> <span class="text-red-500 font-bold">▼</span><br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>
                <div>India VIX</div><div class="text-right"><b>16.18</b> [Live] Normal<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></div>
            </div>
        </div>

        <div>
            <p>Previous day Nifty OHLC:</p>
            <p>Open: <b>23902.15</b> High: <b>24002.80</b> Low: <b>23484.75</b> Close: <b>23547.75</b></p>
            <p class="text-xs text-gray-500 mb-1">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></p>
            <p>Candle: Standard candle</p>
            <p>What it means: Price action depends on the next support/resistance interaction.</p>
        </div>

        <div>
            <p>Advance/Decline [Prev Close]:</p>
            <p><b>N/A — check NSE India directly (<a href='https://www.nseindia.com/market-data/pre-open-market-cm-and-illiquid-options' target='_blank' class='underline'>https://www.nseindia.com/market-data/pre-open-market-cm-and-illiquid-options</a>)</b></p>
        </div>

        <div>
            <p>Moving averages:</p>
            <p>20 DMA: <b>23831.29</b> below — Short-term trend context.</p>
            <p class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></p>
            <p>50 DMA: <b>23682.64</b> below — Medium-term trend context.</p>
            <p class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></p>
            <p>200 DMA: <b>24984.13</b> below — Long-term trend context.</p>
            <p class="text-xs text-gray-500 mb-2">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></p>

            <p>RSI(14): <b>35.02</b> — Momentum indicator reading.</p>
            <p class="text-xs text-gray-500 mb-2">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></p>

            <p>MACD(12,26,9):</p>
            <p>Momentum: <b>negative</b> — Trend momentum indication.</p>
            <p class="text-xs text-gray-500 mb-2">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></p>
        </div>

        <div>
            <p>Pivot levels:</p>
            <p>R2 <b>24196.48</b> · R1 <b>23872.12</b> · Pivot <b>23678.43</b></p>
            <p>S1 <b>23354.07</b> · S2 <b>23160.38</b></p>
            <p class="text-xs text-gray-500">Source: Calculated from OHLC data (Yahoo Finance)</p>
        </div>

        <div class="grid grid-cols-2 gap-4 mt-4">
            <div>
                <p class="font-bold bg-gray-200 px-1">TOP GAINERS last session:</p>
                <p><b>N/A — check NSE Top Gainers directly (<a href='https://www.nseindia.com/market-data/top-gainers-loosers' target='_blank' class='underline'>https://www.nseindia.com/market-data/top-gainers-loosers</a>)</b></p>
            </div>
            <div>
                <p class="font-bold bg-gray-200 px-1">TOP LOSERS last session:</p>
                <p><b>N/A — check NSE Top Losers directly (<a href='https://www.nseindia.com/market-data/top-gainers-loosers' target='_blank' class='underline'>https://www.nseindia.com/market-data/top-gainers-loosers</a>)</b></p>
            </div>
        </div>
    </div>

    <!-- TAB 4: F&O PULSE -->
    <div id="tab4" class="tab-content p-4 space-y-4">
        <p class="bg-blue-50 p-2 border border-blue-200 rounded">F&O explained simply:<br>Options traders place bets at specific price levels.<br>Where they place the most bets becomes a magnet for the market. These numbers show those levels.</p>

        <div>
            <p>PCR — Put Call Ratio: <b>N/A — check NSE India Option Chain directly (<a href='https://www.nseindia.com/option-chain' target='_blank' class='underline'>https://www.nseindia.com/option-chain</a>)</b></p>
        </div>

        <div>
            <p>Max Pain: <b>N/A — check NSE India Option Chain directly (<a href='https://www.nseindia.com/option-chain' target='_blank' class='underline'>https://www.nseindia.com/option-chain</a>)</b></p>
        </div>

        <div>
            <p class="font-bold">Top CE OI — where resistance may form:</p>
            <p><b>N/A — check NSE India Option Chain directly (<a href='https://www.nseindia.com/option-chain' target='_blank' class='underline'>https://www.nseindia.com/option-chain</a>)</b></p>
        </div>

        <div>
            <p class="font-bold">Top PE OI — where support may form:</p>
            <p><b>N/A — check NSE India Option Chain directly (<a href='https://www.nseindia.com/option-chain' target='_blank' class='underline'>https://www.nseindia.com/option-chain</a>)</b></p>
        </div>
    </div>

    <!-- TAB 5: FII FLOWS -->
    <div id="tab5" class="tab-content p-4 space-y-4">
        <p class="bg-blue-50 p-2 border border-blue-200 rounded">FII = foreign investors.<br>DII = Indian mutual funds and institutions.<br>When FIIs sell and DIIs buy, markets stay supported.<br>When both sell together, expect sharper falls.</p>

        <div>
            <p class="font-bold mb-1">WEEKLY FLOW TABLE</p>
            <p><b>N/A — check NSE India FII/DII directly (<a href='https://www.nseindia.com/reports/fii-dii' target='_blank' class='underline'>https://www.nseindia.com/reports/fii-dii</a>)</b></p>
        </div>

        <div>
            <p class="font-bold">Last session breakdown:</p>
            <p><b>N/A — check NSE India FII/DII directly (<a href='https://www.nseindia.com/reports/fii-dii' target='_blank' class='underline'>https://www.nseindia.com/reports/fii-dii</a>)</b></p>
        </div>
    </div>

    <!-- TAB 6: COMMODITIES & ACTIONS -->
    <div id="tab6" class="tab-content p-4 space-y-4">
        <div>
            <h3 class="font-bold border-b mb-2 bg-gray-200 px-2">COMMODITIES</h3>
            <div class="grid grid-cols-1 gap-2">
                <div class="flex justify-between">
                    <span>USD/INR</span>
                    <span class="text-right"><b>94.99</b> [Live] <span class="text-red-500 font-bold">-1.10%</span> <span class="text-red-500 font-bold">▼</span></span>
                </div>
                <p class="text-xs text-gray-600">A stronger rupee supports foreign inflows into India.<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></p>

                <div class="flex justify-between border-t pt-1">
                    <span>Brent</span>
                    <span class="text-right"><b>$91.16/bbl</b> [Live] <span class="text-red-500 font-bold">-2.72%</span> <span class="text-red-500 font-bold">▼</span></span>
                </div>
                <p class="text-xs text-gray-600">Lower crude prices reduce inflation risks for India.<br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></p>

                <div class="flex justify-between border-t pt-1">
                    <span>WTI</span>
                    <span class="text-right"><b>$87.79/bbl</b> [Live] <span class="text-red-500 font-bold">-1.25%</span> <span class="text-red-500 font-bold">▼</span><br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></span>
                </div>

                <div class="flex justify-between border-t pt-1">
                    <span>Gold MCX</span>
                    <span class="text-right"><b>₹4600.30/10g</b> [Live] <span class="text-green-500 font-bold">2.24%</span> <span class="text-green-500 font-bold">▲</span><br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></span>
                </div>

                <div class="flex justify-between border-t pt-1">
                    <span>Silver MCX</span>
                    <span class="text-right"><b>₹76.00/kg</b> [Live] <span class="text-green-500 font-bold">0.47%</span> <span class="text-green-500 font-bold">▲</span><br><span class="text-xs text-gray-500">Source: <a href="https://finance.yahoo.com" target="_blank" class="underline">Yahoo Finance</a></span></span>
                </div>
            </div>
        </div>

        <div>
            <h3 class="font-bold border-b mb-2 bg-gray-200 px-2">SECTOR PERFORMANCE THIS WEEK</h3>
            <p><b>N/A — check Moneycontrol Sectors directly (<a href='https://www.moneycontrol.com/stocks/marketstats/sector-performance' target='_blank' class='underline'>https://www.moneycontrol.com/stocks/marketstats/sector-performance</a>)</b></p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div class="border border-gray-400 p-2 rounded">
                <p class="font-bold mb-1">UPCOMING IPOs</p>
                <p><b>N/A — check NSE India IPOs directly (<a href='https://www.nseindia.com/market-data/all-upcoming-ipos' target='_blank' class='underline'>https://www.nseindia.com/market-data/all-upcoming-ipos</a>)</b></p>
            </div>

            <div class="border border-gray-400 p-2 rounded">
                <p class="font-bold mb-1">CORPORATE ACTIONS THIS WEEK</p>
                <p><b>N/A — check NSE Corporate Actions directly (<a href='https://www.nseindia.com/market-data/corporate-actions' target='_blank' class='underline'>https://www.nseindia.com/market-data/corporate-actions</a>)</b></p>
            </div>

            <div class="border border-gray-400 p-2 rounded">
                <p class="font-bold mb-1">BULK / BLOCK DEALS</p>
                <p><b>N/A — check NSE Bulk Deals directly (<a href='https://www.nseindia.com/market-data/bulk-deals' target='_blank' class='underline'>https://www.nseindia.com/market-data/bulk-deals</a>)</b></p>
            </div>

            <div class="border border-gray-400 p-2 rounded">
                <p class="font-bold mb-1">UPCOMING EARNINGS CALLS</p>
                <p><b>N/A — check NSE Earnings directly (<a href='https://www.nseindia.com/companies-listing/corporate-filings-financial-results' target='_blank' class='underline'>https://www.nseindia.com/companies-listing/corporate-filings-financial-results</a>)</b></p>
            </div>
        </div>
    </div>

    <!-- TAB 7: NEWS -->
    <div id="tab7" class="tab-content p-4 space-y-4">
        <div class="border-b pb-3">
            <p><b>Link unavailable — search Latest Stock Market News on Moneycontrol</b> (<a href="https://www.moneycontrol.com/news/business/markets/" target="_blank" class="underline">https://www.moneycontrol.com/news/business/markets/</a>)</p>
        </div>
    </div>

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
        <p class="mt-1">Report generated at: 29 May 2026 21:58 IST</p>
    </div>

</div>

<script>
function openTab(evt, tabName) {
    var i, tabcontent, tablinks;
    tabcontent = document.getElementsByClassName("tab-content");
    for (i = 0; i < tabcontent.length; i++) {
        tabcontent[i].style.display = "none";
    }
    tablinks = document.getElementsByClassName("tab-btn");
    for (i = 0; i < tablinks.length; i++) {
        tablinks[i].className = tablinks[i].className.replace(" active", "");
    }
    document.getElementById(tabName).style.display = "block";
    evt.currentTarget.className += " active";
}
</script>

</body>
</html>
```

<br>
This briefing is for education and market awareness only.
Not for trading or investment decisions.
Consult a SEBI-registered advisor before acting on any information shown here.
