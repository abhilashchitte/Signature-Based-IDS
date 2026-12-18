import streamlit as st
import pandas as pd
import sqlite3
import time

from config.settings import DB_PATH


def render_live_monitor():
    st.subheader("🔴 Live Packet & Alert Monitor")
    st.write("Real-time telemetry and incoming Suricata alerts.")

    # Refresh interval
    refresh_interval = st.selectbox(
        "Refresh interval",
        [2, 5, 10, 15],
        index=1
    )

    conn = sqlite3.connect(DB_PATH)
    try:
        df = pd.read_sql_query(
            "SELECT * FROM alerts ORDER BY id DESC LIMIT 20",
            conn
        )
    finally:
        conn.close()

    # Keep IDs dismissed from the display in this Streamlit session.
    if "hidden_alert_ids" not in st.session_state:
        st.session_state.hidden_alert_ids = set()

    # Clear Display hides the currently loaded alerts only.
    if st.button("Clear Display", type="secondary"):
        if not df.empty and "id" in df.columns:
            st.session_state.hidden_alert_ids.update(df["id"].tolist())
        st.rerun()

    if not df.empty:
        if "id" in df.columns:
            df = df[~df["id"].isin(st.session_state.hidden_alert_ids)]

        if not df.empty:
            if "timestamp" not in df.columns:
                st.error("The alerts table does not contain a 'timestamp' column.")
            else:
                # Group alerts by calendar date.
                df["alert_date"] = pd.to_datetime(
                    df["timestamp"],
                    errors="coerce"
                ).dt.strftime("%Y-%m-%d")

                valid_dates = sorted(
                    df["alert_date"].dropna().unique(),
                    reverse=True
                )

                # Display each date in its own expandable section.
                for index, alert_date in enumerate(valid_dates):
                    day_df = df[df["alert_date"] == alert_date].drop(
                        columns=["alert_date"]
                    )

                    with st.expander(
                        f"{alert_date} — {len(day_df)} alerts",
                        expanded=(index == 0)
                    ):
                        st.dataframe(
                            day_df,
                            use_container_width=True,
                            hide_index=True
                        )

                # Display rows whose timestamp could not be parsed.
                unknown_df = df[df["alert_date"].isna()].drop(
                    columns=["alert_date"]
                )
                if not unknown_df.empty:
                    with st.expander(
                        f"Date unavailable — {len(unknown_df)} alerts",
                        expanded=False
                    ):
                        st.dataframe(
                            unknown_df,
                            use_container_width=True,
                            hide_index=True
                        )
        else:
            st.info("Display cleared. New alerts will appear here as they arrive.")
    else:
        st.info("Listening for traffic... No alerts captured yet.")

    st.caption(f"Last updated: {time.strftime('%H:%M:%S')}")

    time.sleep(refresh_interval)
    st.rerun()
