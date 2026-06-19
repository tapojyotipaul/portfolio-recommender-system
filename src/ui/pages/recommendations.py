"""Recommendations page."""

import streamlit as st
import pandas as pd

from src.orchestrator import orchestrator
from src.services import PortfolioService


def render():
    """Render recommendations page."""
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
        if st.button("🛡️ Conservative", use_container_width=True, key="conservative"):
            st.session_state.selected_profile = "Conservative"

    with col2:
        if st.button("⚖️ Moderate", use_container_width=True, key="moderate"):
            st.session_state.selected_profile = "Moderate"

    with col3:
        if st.button("🚀 Aggressive", use_container_width=True, key="aggressive"):
            st.session_state.selected_profile = "Aggressive"

    if "selected_profile" in st.session_state:
        selected_profile = st.session_state.selected_profile
        st.success(f"✅ Selected Profile: **{selected_profile}**")

        # Show allocation breakdown
        allocations = {
            "Conservative": {"Stocks": 40, "Bonds": 40, "Cash": 20},
            "Moderate": {"Stocks": 60, "Bonds": 30, "Cash": 10},
            "Aggressive": {"Stocks": 80, "Bonds": 15, "Cash": 5},
        }

        alloc = allocations[selected_profile]
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Stocks", f"{alloc['Stocks']}%")
        with col2:
            st.metric("Bonds", f"{alloc['Bonds']}%")
        with col3:
            st.metric("Cash", f"{alloc['Cash']}%")

        st.divider()

        # Generate recommendations
        st.subheader("2. AI-Generated Recommendations")

        if st.button("🤖 Generate AI Recommendations", use_container_width=True):
            with st.spinner("Analyzing portfolio and market data..."):
                try:
                    results = orchestrator.execute_specific_agents(
                        ["recommendation"], risk_profile=selected_profile
                    )
                    st.markdown(results["recommendation"])
                    st.success("✅ Recommendations generated!")

                except Exception as e:
                    st.error(f"Error generating recommendations: {str(e)}")

        # Action items summary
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
                """
            **After Recommendations:**
            - Beta: 0.88
            - Expected Volatility: 11.2%
            - Sharpe Ratio: 1.65
            - Max Drawdown: -16.2%
            """
            )

        st.info("✅ Recommendations reduce portfolio volatility while maintaining expected returns")
