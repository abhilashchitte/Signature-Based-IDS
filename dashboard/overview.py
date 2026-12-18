import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3
from config.settings import DB_PATH

def render_overview():
    st.subheader("📊 System Overview & Threat Intelligence")
    
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM alerts", conn)
    conn.close()

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Alerts Logged", len(df))
    col2.metric("Critical Threats", len(df[df['severity'] == 'CRITICAL']) if not df.empty else 0)
    col3.metric("System Status", "Active", "🟢")

    st.divider()

    if not df.empty:
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("### Alerts by Severity")
            severity_counts = df['severity'].value_counts().reset_index()
            severity_counts.columns = ['Severity', 'Count']
            fig = px.pie(severity_counts, names='Severity', values='Count', hole=0.4)
            st.plotly_chart(fig, use_container_width=True)
        with col_b:
            st.markdown("### Top Triggered Rules")
            rule_counts = df['threat_name'].value_counts().reset_index()
            rule_counts.columns = ['Threat Name', 'Count']
            fig2 = px.bar(rule_counts, x='Threat Name', y='Count', color='Threat Name')
            st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("No alerts recorded yet. Trigger simulation packets or run live capture to populate metrics.")
