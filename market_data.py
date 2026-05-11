import yfinance as yf
from datetime import datetime


MARKETS = [
    {
        "rank": 1,
        "market": "United States",
        "region": "North America",
        "index_name": "S&P 500",
        "ticker": "^GSPC",
    },
    {
        "rank": 2,
        "market": "United States",
        "region": "North America",
        "index_name": "Nasdaq Composite",
        "ticker": "^IXIC",
    },
    {
        "rank": 3,
        "market": "Japan",
        "region": "Asia",
        "index_name": "Nikkei 225",
        "ticker": "^N225",
    },
    {
        "rank": 4,
        "market": "United Kingdom",
        "region": "Europe",
        "index_name": "FTSE 100",
        "ticker": "^FTSE",
    },
    {
        "rank": 5,
        "market": "Germany",
        "region": "Europe",
        "index_name": "DAX",
        "ticker": "^GDAXI",
    },
    {
        "rank": 6,
        "market": "France",
        "region": "Europe",
        "index_name": "CAC 40",
        "ticker": "^FCHI",
    },
    {
        "rank": 7,
        "market": "Hong Kong",
        "region": "Asia",
        "index_name": "Hang Seng Index",
        "ticker": "^HSI",
    },
    {
        "rank": 8,
        "market": "China",
        "region": "Asia",
        "index_name": "SSE Composite",
        "ticker": "000001.SS",
    },
    {
        "rank": 9,
        "market": "India",
        "region": "Asia",
        "index_name": "NIFTY 50",
        "ticker": "^NSEI",
    },
    {
        "rank": 10,
        "market": "Canada",
        "region": "North America",
        "index_name": "S&P/TSX Composite",
        "ticker": "^GSPTSE",
    },
]


MOCK_LEVELS = {
    "^GSPC": (6320.50, "+0.42%"),
    "^IXIC": (22510.80, "+0.31%"),
    "^N225": (50120.40, "-0.18%"),
    "^FTSE": (9210.30, "+0.12%"),
    "^GDAXI": (23850.60, "-0.22%"),
    "^FCHI": (8140.20, "+0.08%"),
    "^HSI": (25890.70, "-0.35%"),
    "000001.SS": (3890.10, "+0.16%"),
    "^NSEI": (26040.50, "+0.27%"),
    "^GSPTSE": (29250.90, "-0.11%"),
}


def get_market_snapshot():
    results = []

    for item in MARKETS:
        latest_level = "N/A"
        daily_change = "N/A"
        daily_change_pct = "N/A"
        data_status = "Live data"

        try:
            ticker = yf.Ticker(item["ticker"])
            history = ticker.history(period="5d", timeout=20)

            if history.empty or len(history) < 2:
                raise ValueError("No sufficient price history returned")

            latest_close = history["Close"].iloc[-1]
            previous_close = history["Close"].iloc[-2]

            daily_change_value = latest_close - previous_close
            daily_change_percent = (daily_change_value / previous_close) * 100

            latest_level = round(latest_close, 2)
            daily_change = round(daily_change_value, 2)
            daily_change_pct = f"{daily_change_percent:.2f}%"

        except Exception as error:
            print(f"Warning: Could not fetch live data for {item['ticker']}. Using mock data. Reason: {error}")

            mock_level, mock_change_pct = MOCK_LEVELS[item["ticker"]]
            latest_level = mock_level
            daily_change = "N/A"
            daily_change_pct = mock_change_pct
            data_status = "Mock fallback"

        results.append({
            "rank": item["rank"],
            "market": item["market"],
            "region": item["region"],
            "index_name": item["index_name"],
            "ticker": item["ticker"],
            "latest_level": latest_level,
            "daily_change": daily_change,
            "daily_change_pct": daily_change_pct,
            "data_status": data_status,
        })

    return results


def get_generation_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")