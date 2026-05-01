from fastapi import FastAPI
from fastapi import HTTPException
import yfinance as yf
import pandas as pd
import pandas_ta as ta
from datetime import datetime, timedelta
import feedparser
from fastapi.responses import HTMLResponse

app = FastAPI()

# Stock analysis endpoint
@app.get("/analyze")
def analyze_stock(ticker: str):
    
    df = yf.download(ticker, period="30d", interval="1d")
    df.columns = df.columns.get_level_values(0)

    if df.empty:
        raise HTTPException(status_code=404, detail="No data for specified stock or incorrect stock name")

    # Indicators
    df["RSI"] = ta.rsi(df["Close"], length=14)
    macd = ta.macd(df["Close"])
    df = pd.concat([df, macd], axis=1)
    df["SMA_20"] = ta.sma(df["Close"], length=20)

    df = df.dropna()

    if df.empty:
        raise HTTPException(status_code=400, detail="Not enough valid indicator data")

    latest = df.iloc[-1]

    rsi = float(latest["RSI"])
    close = float(latest["Close"])
    sma = float(latest["SMA_20"])

    signals = {
        "RSI": ("Oversold" if rsi < 30 else "Overbought" if rsi > 70 else "Neutral", rsi),
        "Trend": ("Uptrend" if close > sma else "Downtrend", sma)
    }

    return {
        "ticker": ticker,
        "price": float(latest["Close"]),
        "signals": signals
    }


# Google News Fetcher
def fetch_google_news(query, days=30, limit=5):

    url = f"https://news.google.com/rss/search?q={query}&hl=en-IN&gl=IN&ceid=IN:en"
    feed = feedparser.parse(url)

    cutoff = datetime.now() - timedelta(days=days)

    results = []

    for entry in feed.entries:
        try:
            published = datetime(*entry.published_parsed[:6])

            if published >= cutoff:
                results.append({
                    "title": entry.title,
                    "link": entry.link,
                    "source": entry.source.title if "source" in entry else "Google News",
                    "date": published.strftime("%Y-%m-%d")
                })
        except Exception:
            continue

        if len(results) >= limit:
            break

    return results


# Company News
def get_company_news(ticker):
    query = f"{ticker}+share+India+stock"
    return fetch_google_news(query)

# Sector News
def get_sector_news(sector):
    query = f"{sector}+sector+India+stock+market"
    return fetch_google_news(query)

# Future Outlook
def get_sector_outlook(sector):
    query = f"{sector}+sector+India+future+outlook+growth+forecast"
    return fetch_google_news(query)


# News endpoint
@app.get("/analysis/news")
def get_news(ticker: str, sector: str):

    company_news = get_company_news(ticker)
    sector_news = get_sector_news(sector)
    outlook_news = get_sector_outlook(sector)

    return {
        "company_news": company_news,
        "sector_news": sector_news,
        "outlook": outlook_news
    }




# ========== MAIN PAGE ==========
@app.get("/", response_class=HTMLResponse)
async def main_page():
    """Serve the main dashboard page"""
    with open("home.html", "r", encoding="utf-8") as file:
        html_content = file.read()
    return HTMLResponse(content=html_content)

# ========== ENDPOINT 1: Personal Finance and Tax ==========
@app.get("/personal-finance-tax", response_class=HTMLResponse)
async def personal_finance_tax():
    """Redirect to Personal Finance and Tax HTML page"""
    try:
        with open("per-fin_UI.html", "r", encoding="utf-8") as file:
            html_content = file.read()
        return HTMLResponse(content=html_content)
    except FileNotFoundError:
        return HTMLResponse(content="<h1>Error: personal_finance_tax.html not found</h1>", status_code=404)

# ========== ENDPOINT 2: Stock Analysis ==========
@app.get("/stock-analysis", response_class=HTMLResponse)
async def stock_analysis():
    """Redirect to Stock Analysis HTML page"""
    try:
        with open("stock_ui.html", "r", encoding="utf-8") as file:
            html_content = file.read()
        return HTMLResponse(content=html_content)
    except FileNotFoundError:
        return HTMLResponse(content="<h1>Error: stock_analysis.html not found</h1>", status_code=404)

# ========== ENDPOINT 3: Stock Portfolio Management ==========
@app.get("/portfolio-management", response_class=HTMLResponse)
async def portfolio_management():
    """Redirect to Stock Portfolio Management HTML page"""
    try:
        with open("portfolio.html", "r", encoding="utf-8") as file:
            html_content = file.read()
        return HTMLResponse(content=html_content)
    except FileNotFoundError:
        return HTMLResponse(content="<h1>Error: portfolio_management.html not found</h1>", status_code=404)

# ========== ENDPOINT 4: Personalised Chat ==========
@app.get("/personalised-chat", response_class=HTMLResponse)
async def personalised_chat():
    """Redirect to Personalised Chat HTML page"""
    try:
        with open("chat.html", "r", encoding="utf-8") as file:
            html_content = file.read()
        return HTMLResponse(content=html_content)
    except FileNotFoundError:
        return HTMLResponse(content="<h1>Error: personalised_chat.html not found</h1>", status_code=404)