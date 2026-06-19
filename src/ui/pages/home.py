"""Home page for portfolio dashboard."""

import streamlit as st
import pandas as pd

from src.services import PortfolioService, MarketService
from src.utils import format_currency, format_percentage


def render():
    """Render home page."""
    st.title("📊 Portfolio Intelligence System")
    st.markdown(
        "**AI-Powered Portfolio Analysis & Recommendation Engine**\n\n"
        "Leveraging multi-agent AI to analyze your portfolio, market conditions, and generate actionable recommendations."
    )

    # Load data
    portfolio = PortfolioService.load_portfolio()
    portfolio_summary = PortfolioService.get_portfolio_summary(portfolio)
    market_analysis = MarketService.get_market_analysis()

    # Portfolio metrics
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Portfolio Value",
            format_currency(portfolio_summary["total_value"]),
            "+2.4%",
        )

    with col2:
        st.metric("Holdings", portfolio_summary["holdings_count"], "+1")

    with col3:
        sector_alloc = portfolio_summary["sector_allocation"]
        tech_pct = sector_alloc.get("Technology", 0)
        st.metric("Tech Allocation", f"{tech_pct:.1f}%", "-2.5%")

    with col4:
        vix = market_analysis["conditions"]["vix_index"]
        st.metric("VIX Index", f"{vix:.1f}", "+1.2")

    st.markdown("---")

    # Portfolio composition
    st.subheader("Portfolio Composition")

    # Holdings table
    holdings_data = []
    for symbol, holding in portfolio.holdings.items():
        value = holding.value
        pct = (value / portfolio_summary["total_value"]) * 100
        holdings_data.append(
            {
                "Symbol": symbol,
                "Quantity": holding.quantity,
                "Price": format_currency(holding.price),
                "Value": format_currency(value),
                "% of Portfolio": f"{pct:.1f}%",
                "Sector": holding.sector,
            }
        )

    df_holdings = pd.DataFrame(holdings_data)
    st.dataframe(df_holdings, use_container_width=True, hide_index=True)

    # Sector allocation and market conditions
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Sector Allocation")
        sector_alloc = portfolio_summary["sector_allocation"]
        st.bar_chart(sector_alloc)

    with col2:
        st.subheader("Market Conditions")
        conditions = market_analysis["conditions"]
        conditions_text = f"""
        **Interest Rate:** {conditions['interest_rate']}%

        **Inflation Rate:** {conditions['inflation_rate']}%

        **Unemployment:** {conditions['unemployment_rate']}%

        **Market Trend:** {conditions['market_trend']}

        **Fed Sentiment:** {conditions['fed_sentiment']}
        """
        st.markdown(conditions_text)

    # Action buttons
    st.markdown("---")
    st.subheader("Quick Actions")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("🔍 Run Full Analysis", use_container_width=True, key="analyze_btn"):
            st.session_state.page = "analysis"
            st.rerun()

    with col2:
        if st.button("💡 Get Recommendations", use_container_width=True, key="recommend_btn"):
            st.session_state.page = "recommendations"
            st.rerun()

    with col3:
        if st.button("⚙️ Portfolio Settings", use_container_width=True, key="settings_btn"):
            st.session_state.page = "settings"
            st.rerun()
