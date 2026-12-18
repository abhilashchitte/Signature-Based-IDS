
import streamlit as st
import os
from config.settings import EVE_LOG_PATH


def render_settings():
    st.subheader("⚙️ System Configuration")

    st.markdown("### Suricata IDS Configuration")

    st.write("**Detection Engine:** Suricata")
    st.write("**EVE Log Path:**", EVE_LOG_PATH)

    if os.path.exists(EVE_LOG_PATH):
        st.success("Suricata EVE log file found.")

        file_size = os.path.getsize(EVE_LOG_PATH)
        st.metric("EVE Log Size", f"{file_size / 1024:.2f} KB")

    else:
        st.error("Suricata EVE log file not found.")

    st.markdown("### Rule Management")
    st.info(
        "Signature rules are managed by Suricata. "
        "The custom JSON rules editor has been retired."
    )
