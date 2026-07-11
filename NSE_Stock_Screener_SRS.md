# Software Requirements Specification (SRS)
## NSE Institutional Accumulation Screener

### 1. Introduction

#### 1.1 Purpose
The purpose of this document is to define the software requirements for the "NSE Institutional Accumulation Screener." This desktop application is designed to automate the process of scanning National Stock Exchange (NSE) listed stocks to identify high-probability swing trading opportunities based on institutional accumulation patterns.

#### 1.2 Document Conventions
This document follows standard IEEE format for SRS. Priorities for features are defined as Must Have, Should Have, and Could Have.

#### 1.3 Intended Audience and Reading Suggestions
This document is intended for developers, project managers, and swing traders interested in using or contributing to the application. It outlines the functional and non-functional requirements to serve as a blueprint for modular development.

#### 1.4 Product Scope
The application will drastically reduce the manual screening process for traders from hours to minutes. It will connect to a stock data source, scan predefined or custom lists of NSE stocks, apply specific technical and volume-based criteria to identify accumulation, and display the results in an interactive, transparent desktop interface. The system will be built modularly to allow for future strategy enhancements and data source swaps.

### 2. Overall Description

#### 2.1 Product Perspective
This is a new, standalone desktop application. It will operate independently of web browsers but will require an active internet connection to fetch end-of-day (EOD) or live stock data from external APIs.

#### 2.2 Product Functions
- **Data Ingestion:** Fetch historical and current price/volume data for NSE stocks.
- **Scanning Engine:** Apply algorithmic rules to detect accumulation (e.g., price consolidation with volume spikes, moving average crossovers).
- **Interactive UI:** Display qualified stocks in a table format with sortable and filterable columns.
- **Transparency Module:** Provide a detailed breakdown (rationale) for each qualified stock, explaining exactly which criteria were met.
- **Export/Save:** Allow users to export the screened list to CSV or save it to a local watchlist.

#### 2.3 User Classes and Characteristics
- **Retail Swing Traders:** Users with basic to intermediate knowledge of technical analysis who want to automate their daily EOD screening routine.

#### 2.4 Operating Environment
- **Platform:** Cross-platform desktop application (Windows, macOS, Linux).
- **Framework Environment:** Python (with Tkinter, PyQt, or similar) or Electron.

#### 2.5 Design and Implementation Constraints
- The application must rely on free or low-cost APIs (e.g., Yahoo Finance `yfinance`, NSE India public endpoints) for data, which may impose rate limits.
- Must handle the processing of 500-2000 stock tickers efficiently without freezing the UI.

### 3. System Features (Modular Architecture)

The system will be built in a modular manner, separating the UI, data fetching, and screening logic.

#### 3.1 Module 1: Data Acquisition Engine
- **Description:** Responsible for fetching and standardizing stock data.
- **Requirements:**
  - Must accept a list of NSE tickers (e.g., Nifty 50, Nifty 500).
  - Must fetch daily OHLCV (Open, High, Low, Close, Volume) data for at least the past 200 trading sessions.
  - Must handle API rate limits and connection errors gracefully.
  - Must cache historical data locally to minimize API calls and speed up subsequent scans.

#### 3.2 Module 2: The Screener (Logic Engine)
- **Description:** The core module that evaluates stock data against accumulation criteria.
- **Requirements:**
  - Must calculate required technical indicators (e.g., 50-day SMA, 200-day SMA, 20-day Average Volume, RSI).
  - Must evaluate stocks against specific accumulation rules, such as:
    - Price is within X% of a major moving average (consolidation).
    - Recent trading sessions show volume at least Y% above the average volume on up days.
    - Price has not already broken out beyond a target threshold.
  - Must generate a "Score" or "Probability" metric based on the number/strength of criteria met.
  - Must generate a textual "Rationale Report" for each matched stock detailing the exact indicators that triggered the match.

#### 3.3 Module 3: Desktop User Interface (UI)
- **Description:** The interactive front-end for the user.
- **Requirements:**
  - Must provide a dashboard to start, pause, or stop a scan.
  - Must display scan progress via a progress bar.
  - Must present results in a Data Grid/Table with columns: Ticker, Current Price, Volume Surge %, Score, and Sector.
  - Must include a "Details Panel." When a user clicks a row, this panel displays the "Rationale Report" (e.g., "Qualified because Volume was 250% above average while price held the 50 SMA").
  - Should include basic charting capabilities to visualize the accumulation pattern.

### 4. Non-Functional Requirements

#### 4.1 Performance Requirements
- A full scan of 500 stocks must complete within 2-5 minutes (dependent on network speed and API limits).
- The UI must remain responsive during the scanning process (using asynchronous operations or multithreading).

#### 4.2 Usability
- The application should be intuitive enough that a user can run a scan with a single click after initial setup.
- The rationale for why a stock was picked must be written in plain English, avoiding black-box algorithmic outputs.

#### 4.3 Reliability and Error Handling
- If a stock ticker is invalid or data cannot be fetched, the application should log the error and proceed to the next ticker without crashing.

#### 4.4 Modularity and Maintainability
- Code must be decoupled. Adding a new scanning strategy (e.g., "Wyckoff Spring") should not require changes to the Data Acquisition or UI modules.

### 5. Future Enhancements (Phase 2)
- **Live Scanning:** Intraday scanning using real-time WebSockets.
- **Broker Integration:** Direct execution of trades or bracket orders via broker APIs (e.g., Zerodha Kite Connect).
- **Custom Strategy Builder:** A UI feature allowing users to define their own parameters (e.g., change the SMA period from 50 to 20) without editing code.
