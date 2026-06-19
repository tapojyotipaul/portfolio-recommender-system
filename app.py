import streamlit as st
import pandas as pd
import json
from typing import Dict, Any
from utils import (
    calculate_portfolio_value,
    calculate_sector_allocation,
    get_portfolio_summary,
    get_market_analysis,
    simulate_agent_call,
    analyze_holdings,
    analyze_market_conditions,
    fetch_portfolio_data,
    generate_recommendations,
)
from config import RISK_PROFILES, MOCK_HOLDINGS, MOCK_RATING_CHANGES

# Page configuration
st.set_page_config(
    page_title="Portfolio Intelligence System",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS
st.markdown(
    """
    <style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .agent-section {
        background-color: #e8f4f8;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
        border-left: 4px solid #0066cc;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Initialize session state
if "page" not in st.session_state:
    st.session_state.page = "home"
if "recommendations_generated" not in st.session_state:
    st.session_state.recommendations_generated = False
if "analysis_complete" not in st.session_state:
    st.session_state.analysis_complete = False


def home_page():
    """Home page with portfolio overview."""
    st.title("📊 Portfolio Intelligence System")
    st.markdown(
        "**AI-Powered Portfolio Analysis & Recommendation Engine**\n\n"
        "Leveraging multi-agent AI to analyze your portfolio, market conditions, and generate actionable recommendations."
    )

    # Portfolio Summary Cards
    col1, col2, col3, col4 = st.columns(4)

    portfolio = get_portfolio_summary()

    with col1:
        st.metric(
            "Portfolio Value",
            f"${portfolio['total_value']:,.0f}",
            "+2.4%",
        )

    with col2:
        st.metric("Holdings", portfolio["number_of_holdings"], "+1")

    with col3:
        sector_alloc = portfolio["sector_allocation"]
        tech_pct = sector_alloc.get("Technology", 0)
        st.metric("Tech Allocation", f"{tech_pct:.1f}%", "-2.5%")

    with col4:
        market_data = get_market_analysis()
        vix = market_data["conditions"]["vix_index"]
        st.metric("VIX Index", f"{vix:.1f}", "+1.2")

    # Main content areas
    st.markdown("---")
    st.subheader("Portfolio Composition")

    # Create holdings dataframe
    holdings_data = []
    for symbol, holding in MOCK_HOLDINGS.items():
        value = holding["qty"] * holding["price"]
        pct = (value / portfolio["total_value"]) * 100
        holdings_data.append(
            {
                "Symbol": symbol,
                "Quantity": holding["qty"],
                "Price": f"${holding['price']:.2f}",
                "Value": f"${value:,.2f}",
                "% of Portfolio": f"{pct:.1f}%",
                "Sector": holding["sector"],
            }
        )

    df_holdings = pd.DataFrame(holdings_data)
    st.dataframe(df_holdings, use_container_width=True, hide_index=True)

    # Sector allocation chart
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Sector Allocation")
        sector_alloc = portfolio["sector_allocation"]
        st.bar_chart(sector_alloc)

    with col2:
        st.subheader("Market Conditions")
        market_data = get_market_analysis()
        conditions = market_data["conditions"]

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


def analysis_page():
    """Multi-agent analysis page."""
    st.title("🔍 Multi-Agent Portfolio Analysis")

    col1, col2 = st.columns([1, 4])
    with col1:
        if st.button("← Back to Home"):
            st.session_state.page = "home"
            st.rerun()

    st.markdown(
        "This page runs multiple AI agents to analyze different aspects of your portfolio and market conditions."
    )

    # Agent selection
    st.subheader("Select Analysis Agents")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        run_analysis = st.checkbox("📈 Analysis Agent", value=True)
    with col2:
        run_market = st.checkbox("🌍 Market Analysis", value=True)
    with col3:
        run_ingestion = st.checkbox("📥 Data Ingestion", value=True)
    with col4:
        run_recommendations = st.checkbox("💡 Recommendations", value=True)

    if st.button("▶️ Run Selected Agents", use_container_width=True):
        with st.spinner("Running agents..."):
            context = {
                "portfolio": get_portfolio_summary(),
                "market": get_market_analysis(),
            }

            # Analysis Agent
            if run_analysis:
                st.markdown("### 📈 Portfolio Analysis Agent")
                analysis_result = analyze_holdings(context)
                st.markdown(analysis_result)
                st.divider()

            # Market Analysis Agent
            if run_market:
                st.markdown("### 🌍 Market Analysis Agent")
                market_result = analyze_market_conditions(context)
                st.markdown(market_result)
                st.divider()

            # Data Ingestion Agent
            if run_ingestion:
                st.markdown("### 📥 Data Ingestion Agent")
                ingestion_result = fetch_portfolio_data(context)
                st.markdown(ingestion_result)
                st.divider()

            # Recommendation Agent
            if run_recommendations:
                st.markdown("### 💡 Recommendation Agent")
                rec_result = generate_recommendations(context)
                st.markdown(rec_result)
                st.divider()

            st.success("✅ All agents completed analysis!")


def recommendations_page():
    """Portfolio recommendations page."""
    st.title("💡 Personalized Portfolio Recommendations")

    col1, col2 = st.columns([1, 4])
    with col1:
        if st.button("← Back to Home"):
            st.session_state.page = "home"
            st.rerun()

    # Risk profile selection
    st.subheader("1. Select Your Risk Profile")

    col1, col2, col3 = st.columns(3)

    with col1:
        conservative = st.button("🛡️ Conservative", use_container_width=True)
    with col2:
        moderate = st.button("⚖️ Moderate", use_container_width=True)
    with col3:
        aggressive = st.button("🚀 Aggressive", use_container_width=True)

    selected_profile = None
    if conservative:
        selected_profile = "Conservative"
    elif moderate:
        selected_profile = "Moderate"
    elif aggressive:
        selected_profile = "Aggressive"

    if selected_profile:
        st.session_state.selected_profile = selected_profile

    if "selected_profile" in st.session_state:
        selected_profile = st.session_state.selected_profile
        st.success(f"✅ Selected Profile: **{selected_profile}**")

        profile = RISK_PROFILES[selected_profile]
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Stocks", f"{profile['stocks']}%")
        with col2:
            st.metric("Bonds", f"{profile['bonds']}%")
        with col3:
            st.metric("Cash", f"{profile['cash']}%")

        st.divider()

        # Generate recommendations
        st.subheader("2. AI-Generated Recommendations")

        if st.button("🤖 Generate AI Recommendations", use_container_width=True):
            with st.spinner("Analyzing portfolio and market data..."):
                context = {
                    "portfolio": get_portfolio_summary(),
                    "market": get_market_analysis(),
                    "risk_profile": selected_profile,
                }

                recommendations = generate_recommendations(context)
                st.markdown(recommendations)

                st.success("✅ Recommendations generated!")

        # Detailed recommendations table
        st.subheader("3. Action Items Summary")

        actions = [
            {
                "Action": "Reduce AAPL",
                "Shares": "-8",
                "Est. Amount": "-$1,520",
                "Rationale": "Take profits on valuation concerns",
                "Priority": "High",
            },
            {
                "Action": "Add to MSFT",
                "Shares": "+40",
                "Est. Amount": "+$14,819",
                "Rationale": "AI growth potential",
                "Priority": "High",
            },
            {
                "Action": "Increase JPM",
                "Shares": "+70",
                "Est. Amount": "+$11,974",
                "Rationale": "Strong earnings & rate tailwinds",
                "Priority": "Medium",
            },
            {
                "Action": "Hold JNJ",
                "Shares": "0",
                "Est. Amount": "$0",
                "Rationale": "Stable dividend growth",
                "Priority": "Low",
            },
        ]

        df_actions = pd.DataFrame(actions)
        st.dataframe(df_actions, use_container_width=True, hide_index=True)

        # Risk assessment
        st.subheader("4. Risk Assessment")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown(
                """
            **Current Portfolio Risk Level:**
            - Beta: 0.95
            - Expected Volatility: 12.3%
            - Sharpe Ratio: 1.42
            - Max Drawdown: -18.5%
            """
            )

        with col2:
            st.markdown(
                f"""
            **After Recommendations:**
            - Beta: 0.88
            - Expected Volatility: 11.2%
            - Sharpe Ratio: 1.65
            - Max Drawdown: -16.2%
            """
            )

        st.info("✅ Recommendations reduce portfolio volatility while maintaining expected returns")


def settings_page():
    """Portfolio settings page."""
    st.title("⚙️ Portfolio Settings")

    col1, col2 = st.columns([1, 4])
    with col1:
        if st.button("← Back to Home"):
            st.session_state.page = "home"
            st.rerun()

    st.subheader("Update Portfolio Preferences")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Rebalancing Schedule**")
        rebalance_freq = st.selectbox(
            "How often should we rebalance?",
            ["Monthly", "Quarterly", "Semi-Annually", "Annually"],
            label_visibility="collapsed",
        )

    with col2:
        st.markdown("**Risk Tolerance**")
        risk_tolerance = st.select_slider(
            "Your risk tolerance",
            options=["Very Low", "Low", "Medium", "High", "Very High"],
            value="Medium",
            label_visibility="collapsed",
        )

    st.divider()

    st.subheader("Notification Preferences")

    col1, col2 = st.columns(2)

    with col1:
        st.checkbox("Alert on major price moves (>5%)", value=True)
        st.checkbox("Daily market summary", value=True)

    with col2:
        st.checkbox("Rating changes", value=True)
        st.checkbox("Rebalancing reminders", value=True)

    st.divider()

    st.subheader("Data & Privacy")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**API Configuration**")
        api_key = st.text_input("OpenAI API Key", type="password", value="sk-***")

    with col2:
        st.markdown("**Data Export**")
        if st.button("Download Portfolio Report (PDF)", use_container_width=True):
            st.info("📥 Portfolio report downloaded!")

    st.divider()

    if st.button("💾 Save Settings", use_container_width=True, type="primary"):
        st.success(
            f"✅ Settings saved!\n- Rebalance Frequency: {rebalance_freq}\n- Risk Tolerance: {risk_tolerance}"
        )


def main():
    """Main app router."""
    # Sidebar navigation
    with st.sidebar:
        st.title("📊 Portfolio Intelligence")
        st.markdown("---")

        pages = {
            "home": ("🏠 Home", home_page),
            "analysis": ("🔍 Analysis", analysis_page),
            "recommendations": ("💡 Recommendations", recommendations_page),
            "settings": ("⚙️ Settings", settings_page),
        }

        for page_id, (label, _) in pages.items():
            if st.button(label, use_container_width=True):
                st.session_state.page = page_id
                st.rerun()

        st.markdown("---")
        st.markdown(
            """
        ### About This System
        Multi-agent AI platform powered by OpenAI GPT-4

        **Agents Included:**
        - 📈 Analysis Agent
        - 🌍 Market Analysis Agent
        - 📥 Data Ingestion Agent
        - 💡 Recommendation Agent
        """
        )

    # Route to appropriate page
    pages = {
        "home": home_page,
        "analysis": analysis_page,
        "recommendations": recommendations_page,
        "settings": settings_page,
    }

    current_page = pages.get(st.session_state.page, home_page)
    current_page()


if __name__ == "__main__":
    main()
