"""Portfolio Intelligence System - Main Streamlit Application

Production-grade portfolio recommendation system with multi-agent AI orchestration.
"""

import streamlit as st

from src.ui.pages import home, analysis, recommendations, settings
from src.utils import logger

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
    body {
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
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


def render_sidebar():
    """Render application sidebar."""
    with st.sidebar:
        st.title("📊 Portfolio Intelligence")
        st.markdown("---")

        # Navigation buttons
        pages = {
            "home": "🏠 Home",
            "analysis": "🔍 Analysis",
            "recommendations": "💡 Recommendations",
            "settings": "⚙️ Settings",
        }

        for page_id, label in pages.items():
            if st.button(label, use_container_width=True, key=f"nav_{page_id}"):
                st.session_state.page = page_id
                st.rerun()

        st.markdown("---")
        st.markdown(
            """
        ### About This System
        Multi-agent AI platform for portfolio analysis and recommendations

        **Version:** 1.0.0
        **Environment:** Production-Grade

        **Agents Included:**
        - 📈 Portfolio Analysis Agent
        - 🌍 Market Analysis Agent
        - 📥 Data Ingestion Agent
        - 💡 Recommendation Agent

        **Tech Stack:**
        - Streamlit (UI)
        - OpenAI SDK (AI)
        - Python (Backend)
        """
        )


def main():
    """Main application entry point."""
    try:
        # Render sidebar
        render_sidebar()

        # Route to appropriate page
        if st.session_state.page == "home":
            home.render()
        elif st.session_state.page == "analysis":
            analysis.render()
        elif st.session_state.page == "recommendations":
            recommendations.render()
        elif st.session_state.page == "settings":
            settings.render()
        else:
            home.render()

    except Exception as e:
        st.error(f"Application error: {str(e)}")
        logger.error(f"Application error: {str(e)}", exc_info=True)


if __name__ == "__main__":
    main()
