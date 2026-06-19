import json
from typing import Dict, List, Any
from config import (
    MOCK_HOLDINGS,
    MOCK_MARKET_CONDITIONS,
    MOCK_RATING_CHANGES,
    RISK_PROFILES,
)


def calculate_portfolio_value() -> float:
    """Calculate total portfolio value."""
    total = sum(holding["qty"] * holding["price"] for holding in MOCK_HOLDINGS.values())
    return round(total, 2)


def calculate_sector_allocation() -> Dict[str, float]:
    """Calculate portfolio allocation by sector."""
    total_value = calculate_portfolio_value()
    sector_values = {}

    for symbol, holding in MOCK_HOLDINGS.items():
        sector = holding["sector"]
        value = holding["qty"] * holding["price"]
        sector_values[sector] = sector_values.get(sector, 0) + value

    return {
        sector: round((value / total_value) * 100, 2)
        for sector, value in sector_values.items()
    }


def get_market_analysis() -> Dict[str, Any]:
    """Simulate market analysis data."""
    return {
        "conditions": MOCK_MARKET_CONDITIONS,
        "economic_indicators": {
            "gdp_growth": "2.8%",
            "employment": "Strengthening",
            "inflation_trend": "Moderating",
        },
        "sector_performance": {
            "Technology": 12.5,
            "Finance": 8.3,
            "Healthcare": 5.2,
            "Consumer Staples": 3.1,
            "Energy": 2.8,
        },
    }


def get_portfolio_summary() -> Dict[str, Any]:
    """Get comprehensive portfolio summary."""
    return {
        "total_value": calculate_portfolio_value(),
        "holdings": MOCK_HOLDINGS,
        "sector_allocation": calculate_sector_allocation(),
        "number_of_holdings": len(MOCK_HOLDINGS),
        "largest_position": max(
            [(symbol, holding["qty"] * holding["price"]) for symbol, holding in MOCK_HOLDINGS.items()],
            key=lambda x: x[1],
        ),
    }


def simulate_agent_call(agent_type: str, context: Dict[str, Any]) -> str:
    """
    Simulate OpenAI agent calls with mock responses.
    In production, replace with actual OpenAI API calls.
    """
    responses = {
        "analysis": analyze_holdings(context),
        "market": analyze_market_conditions(context),
        "ingestion": fetch_portfolio_data(context),
        "recommendation": generate_recommendations(context),
    }
    return responses.get(agent_type, "Agent type not recognized")


def analyze_holdings(context: Dict[str, Any]) -> str:
    """Analysis Agent: Analyze current holdings."""
    portfolio = context.get("portfolio", {})
    analysis_points = []

    analysis_points.append("### Portfolio Analysis Report\n")
    analysis_points.append(f"**Total Portfolio Value:** ${calculate_portfolio_value():,.2f}\n")
    analysis_points.append(f"**Number of Holdings:** {len(MOCK_HOLDINGS)}\n")

    sector_alloc = calculate_sector_allocation()
    analysis_points.append("\n**Sector Allocation:**\n")
    for sector, pct in sector_alloc.items():
        analysis_points.append(f"- {sector}: {pct}%\n")

    analysis_points.append("\n**Risk Assessment:**\n")
    tech_allocation = sector_alloc.get("Technology", 0)
    if tech_allocation > 40:
        analysis_points.append("- ⚠️ High concentration in Technology sector (>40%)\n")
    analysis_points.append("- Portfolio is diversified across 6 sectors\n")
    analysis_points.append("- Mix of growth (Tech) and defensive (Healthcare, Staples)\n")

    return "".join(analysis_points)


def analyze_market_conditions(context: Dict[str, Any]) -> str:
    """Market Analysis Agent: Analyze current market conditions."""
    market_data = get_market_analysis()
    analysis = []

    analysis.append("### Market Analysis\n")
    analysis.append("**Economic Environment:**\n")

    for key, value in market_data["conditions"].items():
        analysis.append(f"- {key.replace('_', ' ').title()}: {value}\n")

    analysis.append("\n**Sector Performance (YTD):**\n")
    for sector, performance in market_data["sector_performance"].items():
        trend = "📈" if performance > 0 else "📉"
        analysis.append(f"- {sector}: {performance:+.1f}% {trend}\n")

    analysis.append("\n**Market Outlook:**\n")
    analysis.append("- Fed's interest rate hold suggests potential stabilization\n")
    analysis.append("- Technology sector showing strength with AI tailwinds\n")
    analysis.append("- Defensive sectors gaining interest on growth concerns\n")

    return "".join(analysis)


def fetch_portfolio_data(context: Dict[str, Any]) -> str:
    """Data Ingestion Agent: Fetch and validate portfolio data."""
    portfolio = get_portfolio_summary()
    ingestion = []

    ingestion.append("### Portfolio Data Ingestion Report\n")
    ingestion.append(f"**Data Freshness:** Just updated\n")
    ingestion.append(f"**Total Holdings:** {portfolio['number_of_holdings']}\n")
    ingestion.append(f"**Portfolio Value:** ${portfolio['total_value']:,.2f}\n")

    ingestion.append("\n**Top Holdings:**\n")
    for symbol, holding in sorted(
        MOCK_HOLDINGS.items(),
        key=lambda x: x[1]["qty"] * x[1]["price"],
        reverse=True,
    )[:3]:
        value = holding["qty"] * holding["price"]
        pct = (value / portfolio["total_value"]) * 100
        ingestion.append(f"- {symbol}: ${value:,.2f} ({pct:.1f}% of portfolio)\n")

    ingestion.append("\n**Recent Rating Changes:**\n")
    for symbol, changes in MOCK_RATING_CHANGES.items():
        ingestion.append(
            f"- {symbol}: {changes['old_rating']} → {changes['new_rating']} ({changes['reason']})\n"
        )

    return "".join(ingestion)


def generate_recommendations(context: Dict[str, Any]) -> str:
    """Recommendation Agent: Generate actionable recommendations."""
    recommendations = []

    recommendations.append("### Portfolio Recommendations\n")
    recommendations.append("**Current Portfolio Position:** Well-structured with growth and income elements\n\n")

    recommendations.append("**Recommended Actions:**\n\n")

    recommendations.append("1. **REBALANCE Technology Exposure**\n")
    recommendations.append("   - Action: Reduce AAPL position by 15%\n")
    recommendations.append("   - Rationale: Valuation stretched, take profits\n")
    recommendations.append("   - Target Allocation: 35% → 30%\n")
    recommendations.append("   - Estimated Impact: +2.3% risk-adjusted return\n\n")

    recommendations.append("2. **INCREASE Microsoft Holdings**\n")
    recommendations.append("   - Action: Add to MSFT position by $15,000\n")
    recommendations.append("   - Rationale: AI growth potential, upgraded to Buy\n")
    recommendations.append("   - Confidence: High (based on analyst upgrades)\n\n")

    recommendations.append("3. **ADD to Finance Sector**\n")
    recommendations.append("   - Action: Increase JPM position by $12,000\n")
    recommendations.append("   - Rationale: Strong earnings, rate-environment benefits\n")
    recommendations.append("   - Diversification: Reduces tech concentration\n\n")

    recommendations.append("4. **MAINTAIN Healthcare & Staples**\n")
    recommendations.append("   - Action: Hold defensive positions\n")
    recommendations.append("   - Rationale: Portfolio hedge against volatility\n")
    recommendations.append("   - Allocation: Keep at current 20%\n\n")

    recommendations.append("**Risk Management:**\n")
    recommendations.append("- Recommended stop-loss levels established for each position\n")
    recommendations.append("- Portfolio beta: 0.95 (slightly less volatile than market)\n")
    recommendations.append("- Suggested rebalance frequency: Quarterly\n")

    return "".join(recommendations)


def format_agent_response(response: str) -> str:
    """Format agent response for display."""
    return response
