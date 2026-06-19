"""Analysis page for multi-agent analysis."""

import streamlit as st

from src.orchestrator import orchestrator
from src.utils import get_logger

logger = get_logger(__name__)


def render():
    """Render analysis page."""
    st.title("🔍 Multi-Agent Portfolio Analysis")

    # Back button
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
        selected_agents = []
        if run_analysis:
            selected_agents.append("analysis")
        if run_market:
            selected_agents.append("market")
        if run_ingestion:
            selected_agents.append("ingestion")
        if run_recommendations:
            selected_agents.append("recommendation")

        with st.spinner("Running agents..."):
            try:
                results = orchestrator.execute_specific_agents(selected_agents)

                # Display results
                if "analysis" in results:
                    st.markdown("### 📈 Portfolio Analysis Agent")
                    st.markdown(results["analysis"])
                    st.divider()

                if "market" in results:
                    st.markdown("### 🌍 Market Analysis Agent")
                    st.markdown(results["market"])
                    st.divider()

                if "ingestion" in results:
                    st.markdown("### 📥 Data Ingestion Agent")
                    st.markdown(results["ingestion"])
                    st.divider()

                if "recommendation" in results:
                    st.markdown("### 💡 Recommendation Agent")
                    st.markdown(results["recommendation"])
                    st.divider()

                st.success("✅ All agents completed analysis!")

            except Exception as e:
                st.error(f"Error running agents: {str(e)}")
                logger.error(f"Agent execution error: {str(e)}", exc_info=True)
