import streamlit as st
import pandas as pd
import sqlite3
from config.settings import DB_PATH
from utils.export_utils import convert_df_to_csv

def render_attack_logs():
    st.subheader("🗂️ Historical Attack Logs")

    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM alerts ORDER BY id DESC", conn)
    conn.close()

    if not df.empty:
        severity_filter = st.selectbox("Filter by Severity", ["All", "CRITICAL", "HIGH", "MEDIUM", "LOW"])
        if severity_filter != "All":
            df = df[df['severity'] == severity_filter]

        st.dataframe(df, use_container_width=True)

        csv_data = convert_df_to_csv(df)
        st.download_button(
            label="Download Logs as CSV",
            data=csv_data,
            file_name="ids_attack_logs.csv",
            mime="text/csv",
        )
    else:
        st.info("No logs found in database.")
