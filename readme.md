# Finwise - Smart money decisions, powered by AI.

A FastAPI-based stock analysis and finance dashboard app with news aggregation, technical indicators, portfolio management, and a personalized chat interface.

## Features

- Stock analysis using Yahoo Finance data
- Technical indicators: RSI, MACD, SMA-20
- Company news, sector news, and market outlook from Google News RSS
- Dashboard pages for:
  - Stock analysis
  - Portfolio management
  - Personal finance and tax guidance
  - Personalized stock chat assistant

## Built With

- Python
- FastAPI
- yfinance
- pandas
- pandas-ta
- feedparser
- Uvicorn

## Requirements

- Python 3.10+ (recommended)
- `mavenv` virtual environment (included)

## Installation

1. Open a terminal in the project folder. Create virtual environment mavenv.
2. Activate the virtual environment:
   - Windows PowerShell:
     ```powershell
     .\mavenv\Scripts\Activate.ps1
     ```
   - Windows CMD:
     ```cmd
     .\mavenv\Scripts\activate.bat
     ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Run the App

Start the FastAPI server with Uvicorn:

```bash
uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

Then open the app in your browser:

- Main dashboard: `http://127.0.0.1:8000/`
- Stock analysis page: `http://127.0.0.1:8000/stock-analysis`
- Portfolio management page: `http://127.0.0.1:8000/portfolio-management`
- Personal finance page: `http://127.0.0.1:8000/personal-finance-tax`
- Personalized chat page: `http://127.0.0.1:8000/personalised-chat`

## API Endpoints

### Analyze Stock

`GET /analyze?ticker={SYMBOL}`

Returns technical signals for the given stock ticker:

- `ticker`
- `price`
- `signals` (RSI status and trend compared to SMA-20)

Example:

```bash
curl "http://127.0.0.1:8000/analyze?ticker=AAPL"
```

### News Analysis

`GET /analysis/news?ticker={SYMBOL}&sector={SECTOR}`

Returns:

- `company_news`
- `sector_news`
- `outlook`

Example:

```bash
curl "http://127.0.0.1:8000/analysis/news?ticker=RELIANCE&sector=energy"
```

## Project Files

- `app.py` — FastAPI application and endpoints
- `home.html` — main dashboard page
- `stock_ui.html` — stock analysis interface
- `portfolio.html` — portfolio management interface
- `per-fin_UI.html` — personal finance UI
- `chat.html` — personalized chat page
- `requirements.txt` — Python dependencies
- `n8n-workflows/` — stored n8n workflow definitions for automation and chat integration

## n8n Workflows

The `n8n-workflows` folder contains ready-to-import JSON workflows for n8n:

- `Chat.json` — personalized chat workflow
- `Market Intelligence Agent.json` — market intelligence automation
- `Personal Finance Advisor.json` — personal finance advisor workflow
- `Portfolio Aggregator.json` — portfolio aggregation automation

These workflows can be imported into n8n and connected to your stock analysis and news sources.

## n8n Installation & Setup

This project supports running n8n via Docker for an isolated, reproducible workflow environment.

### Option 1: Run n8n with Docker

1. Install Docker Desktop for Windows.
2. Start Docker Desktop.
3. Run n8n in a container:
   ```bash
   docker run -it --rm \
     --name n8n \
     -p 5678:5678 \
     -v ~/.n8n:/home/node/.n8n \
     n8nio/n8n
   ```
4. Open the n8n editor in your browser:
   `http://localhost:5678`
5. Import the workflows:
   - Click `Import` in the n8n UI
   - Choose the JSON files from `n8n-workflows/`

### Option 2: Run n8n with Docker Compose

Create a `docker-compose.yml` file with this content:

```yaml
version: '3.8'
services:
  n8n:
    image: n8nio/n8n
    ports:
      - "5678:5678"
    volumes:
      - ~/.n8n:/home/node/.n8n
    environment:
      - N8N_BASIC_AUTH_ACTIVE=true
      - N8N_BASIC_AUTH_USER=admin
      - N8N_BASIC_AUTH_PASSWORD=securepassword
```

Start the service:

```bash
docker compose up -d
```

Then open `http://localhost:5678` in your browser.

### Import workflows

- Click `Import` in the n8n UI
- Select workflow files from `n8n-workflows/`

### n8n configuration notes

- Use environment variables for credentials, API keys, and secure services.
- Persist workflow data by mounting a host volume such as `~/.n8n`.
- If you want to connect n8n to this FastAPI project, configure HTTP request nodes to call `http://host.docker.internal:8000` from inside the container when running on Windows.

## Notes

- The app pulls live stock data from Yahoo Finance, so an internet connection is required.
- Google News RSS is used for news aggregation, and availability depends on the RSS source.


