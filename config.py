import os
from dotenv import load_dotenv

load_dotenv()

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "mock-api-key-for-testing")
MODEL = "gpt-4"

# Mock data for portfolio assets
MOCK_HOLDINGS = {
    "AAPL": {"qty": 50, "price": 189.95, "sector": "Technology"},
    "MSFT": {"qty": 30, "price": 370.48, "sector": "Technology"},
    "JPM": {"qty": 25, "price": 171.05, "sector": "Finance"},
    "JNJ": {"qty": 40, "price": 155.92, "sector": "Healthcare"},
    "PG": {"qty": 35, "price": 161.50, "sector": "Consumer Staples"},
    "XOM": {"qty": 20, "price": 113.26, "sector": "Energy"},
    "AMZN": {"qty": 15, "price": 174.12, "sector": "Technology"},
    "GLD": {"qty": 100, "price": 192.34, "sector": "Commodities"},
}

# Mock market conditions
MOCK_MARKET_CONDITIONS = {
    "interest_rate": 5.25,
    "inflation_rate": 3.2,
    "unemployment_rate": 3.8,
    "vix_index": 18.5,
    "market_trend": "Bullish with consolidation",
    "fed_sentiment": "Hawkish - continued rate vigilance",
}

# Mock rating changes
MOCK_RATING_CHANGES = {
    "AAPL": {"old_rating": "Buy", "new_rating": "Hold", "reason": "Valuation concerns"},
    "MSFT": {"old_rating": "Hold", "new_rating": "Buy", "reason": "AI growth potential"},
    "JPM": {"old_rating": "Hold", "new_rating": "Buy", "reason": "Strong earnings"},
    "JNJ": {"old_rating": "Buy", "new_rating": "Buy", "reason": "Stable dividend growth"},
}

# Risk profiles
RISK_PROFILES = {
    "Conservative": {"stocks": 40, "bonds": 40, "cash": 20},
    "Moderate": {"stocks": 60, "bonds": 30, "cash": 10},
    "Aggressive": {"stocks": 80, "bonds": 15, "cash": 5},
}
