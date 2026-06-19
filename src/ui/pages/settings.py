"""Settings page."""

import streamlit as st


def render():
    """Render settings page."""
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
