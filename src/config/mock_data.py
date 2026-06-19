"""Mock data for portfolio and market conditions."""

from typing import Dict, Any

# Mock Portfolio Holdings
MOCK_HOLDINGS: Dict[str, Dict[str, Any]] = {
    "AAPL": {"qty": 50, "price": 189.95, "sector": "Technology"},
    "MSFT": {"qty": 30, "price": 370.48, "sector": "Technology"},
    "JPM": {"qty": 25, "price": 171.05, "sector": "Finance"},
    "JNJ": {"qty": 40, "price": 155.92, "sector": "Healthcare"},
    "PG": {"qty": 35, "price": 161.50, "sector": "Consumer Staples"},
    "XOM": {"qty": 20, "price": 113.26, "sector": "Energy"},
    "AMZN": {"qty": 15, "price": 174.12, "sector": "Technology"},
    "GLD": {"qty": 100, "price": 192.34, "sector": "Commodities"},
}

# Mock Market Conditions
MOCK_MARKET_CONDITIONS: Dict[str, Any] = {
    "interest_rate": 5.25,
    "inflation_rate": 3.2,
    "unemployment_rate": 3.8,
    "vix_index": 18.5,
    "market_trend": "Bullish with consolidation",
    "fed_sentiment": "Hawkish - continued rate vigilance",
}

# Mock Economic Indicators
MOCK_ECONOMIC_INDICATORS: Dict[str, Any] = {
    "gdp_growth": "2.8%",
    "employment": "Strengthening",
    "inflation_trend": "Moderating",
}

# Mock Sector Performance
MOCK_SECTOR_PERFORMANCE: Dict[str, float] = {
    "Technology": 12.5,
    "Finance": 8.3,
    "Healthcare": 5.2,
    "Consumer Staples": 3.1,
    "Energy": 2.8,
    "Commodities": 1.5,
}

# Mock Rating Changes
MOCK_RATING_CHANGES: Dict[str, Dict[str, str]] = {
    "AAPL": {
        "old_rating": "Buy",
        "new_rating": "Hold",
        "reason": "Valuation concerns",
    },
    "MSFT": {
        "old_rating": "Hold",
        "new_rating": "Buy",
        "reason": "AI growth potential",
    },
    "JPM": {
        "old_rating": "Hold",
        "new_rating": "Buy",
        "reason": "Strong earnings",
    },
    "JNJ": {
        "old_rating": "Buy",
        "new_rating": "Buy",
        "reason": "Stable dividend growth",
    },
}

# Analyst Reports
MOCK_ANALYST_REPORTS: Dict[str, str] = {
    "AAPL": "iPhone sales showing resilience despite market concerns. Valuation elevated.",
    "MSFT": "AI integration driving strong growth. Cloud business accelerating.",
    "JPM": "Net interest margin benefits from rate environment. Strong capital position.",
    "JNJ": "Pharma pipeline strong. Dividend growth trajectory intact.",
}
