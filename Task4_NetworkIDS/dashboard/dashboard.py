"""
Network Intrusion Detection System Dashboard
Student Name: [Your Name]
Student ID: [Your ID]
Course: [Course Name]
Project: CodeAlpha Internship - Network IDS
Date: [Current Date]
"""

import streamlit as st
from datetime import datetime
import pandas as pd
import re
from collections import Counter
import os
import time

# ============================================
# PAGE CONFIGURATION
# ============================================
st.set_page_config(
    page_title="Network IDS Dashboard",
    page_icon="🛡️",
    layout="wide"
)

# ============================================
# DASHBOARD HEADER
# ============================================
st.title("🛡️ Network Intrusion Detection System")
st.markdown("---")

# ============================================
# INITIALIZE SESSION STATE
# ============================================
if "last_refresh" not in st.session_state:
    st.session_state.last_refresh = datetime.now()

# ============================================
# CREATE LOGS DIRECTORY
# ============================================
os.makedirs("logs", exist_ok=True)

# ============================================
# FUNCTION: PARSE LOGS
# ============================================
def parse_logs():
    """
    Parse log file and return structured data
    
    Returns:
        tuple: (data list, alert_types dictionary)
    """
    try:
        with open("logs/alerts.log", "r") as f:
            logs = f.readlines()
    except FileNotFoundError:
        with open("logs/alerts.log", "w") as f:
            f.write("")
        return [], {}
    
    data = []
    alert_types = {
        "LARGE PACKET": 0, 
        "ICMP PACKET": 0, 
        "BLOCKED IP": 0, 
        "SUSPICIOUS PORT": 0, 
        "OTHER": 0
    }
    
    for log in logs:
        parts = log.strip().split(" - ", 2)
        if len(parts) >= 3:
            timestamp = parts[0]
            level = parts[1]
            message = parts[2]
            
            # Categorize alert types
            if "LARGE PACKET" in message:
                alert_types["LARGE PACKET"] += 1
            elif "ICMP PACKET" in message:
                alert_types["ICMP PACKET"] += 1
            elif "BLOCKED IP" in message:
                alert_types["BLOCKED IP"] += 1
            elif "SUSPICIOUS PORT" in message:
                alert_types["SUSPICIOUS PORT"] += 1
            else:
                alert_types["OTHER"] += 1
            
            data.append({
                "Timestamp": timestamp,
                "Level": level,
                "Message": message
            })
    
    return data, alert_types

# ============================================
# LOAD AND PROCESS DATA
# ============================================
data, alert_types = parse_logs()
total_alerts = len(data)

# ============================================
# METRICS ROW - KEY PERFORMANCE INDICATORS
# ============================================
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric("📊 Total Alerts", total_alerts)

with col2:
    st.metric("🚨 Large Packets", alert_types["LARGE PACKET"])

with col3:
    st.metric("📡 ICMP Packets", alert_types["ICMP PACKET"])

with col4:
    st.metric("⛔ Blocked IPs", alert_types["BLOCKED IP"])

with col5:
    current_time = datetime.now().strftime("%H:%M:%S")
    st.metric("🕐 Last Updated", current_time)

st.markdown("---")

# ============================================
# ALERT DISTRIBUTION TABLE
# ============================================
if total_alerts > 0:
    st.subheader("📊 Alert Distribution")
    
    # Prepare distribution data
    dist_data = []
    for alert_type, count in alert_types.items():
        if count > 0:
            percentage = (count / total_alerts) * 100
            dist_data.append({
                "Alert Type": alert_type,
                "Count": count,
                "Percentage": f"{percentage:.1f}%"
            })
    
    if dist_data:
        dist_df = pd.DataFrame(dist_data)
        st.dataframe(
            dist_df,
            use_container_width=True,
            hide_index=True
        )
else:
    st.info("ℹ️ No alerts detected yet. Monitoring network traffic...")

st.markdown("---")

# ============================================
# RECENT ALERTS TABLE
# ============================================
st.subheader("📋 Recent Alerts (Last 50)")

if data:
    # Get last 50 alerts and reverse for newest first
    df = pd.DataFrame(data[-50:])
    df = df.iloc[::-1]
    
    st.dataframe(
        df,
        use_container_width=True,
        height=300,
        hide_index=True
    )
else:
    st.info("ℹ️ No alerts to display")

st.markdown("---")


st.caption("🛡️ Network Intrusion Detection System - CodeAlpha Internship Project")


time.sleep(5)
st.rerun()