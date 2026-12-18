
import streamlit as st
import threading

from engine.packet_capture import start_sniffer
from engine.alert_manager import AlertManager


st.set_page_config(
    page_title="Signature Based IDS",
    layout="wide",
    page_icon="🛡️"
)


@st.cache_resource
def start_suricata_reader():
    """
    Start one background Suricata EVE reader
    for the Streamlit server process.
    """

    alert_manager = AlertManager()

    reader_thread = threading.Thread(
        target=start_sniffer,
        args=(alert_manager.process_event,),
        daemon=True
    )

    reader_thread.start()

    return reader_thread


# Start Suricata event monitoring.
start_suricata_reader()


# Existing dashboard navigation.
st.sidebar.title("🛡️ Signature IDS")

page = st.sidebar.selectbox(
    "Navigation",
    ["Overview", "Live Monitor", "Attack Logs", "Settings"]
)

if page == "Overview":
    from dashboard.overview import render_overview
    render_overview()

elif page == "Live Monitor":
    from dashboard.live_monitor import render_live_monitor
    render_live_monitor()

elif page == "Attack Logs":
    from dashboard.attack_logs import render_attack_logs
    render_attack_logs()

elif page == "Settings":
    from dashboard.settings import render_settings
    render_settings()
