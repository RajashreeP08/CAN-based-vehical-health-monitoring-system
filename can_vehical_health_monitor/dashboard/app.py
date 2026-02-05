import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from analytics.fault_analysis import detect_fault, calculate_health_score
st.set_page_config(
    page_title="Vehicle Health Monitor",
    page_icon="🚜",
    layout="wide"
)


st.set_page_config(page_title="Vehicle Health Monitor", layout="wide")

st.markdown(
    """
    <h1 style='text-align: center;'>
        🚜 Agricultural Vehicle Health Monitoring System
    </h1>
    <p style='text-align: center; color: gray;'>
        CAN-based ECU Analytics & Condition Monitoring
    </p>
    <hr>
    """,
    unsafe_allow_html=True
)


df = pd.read_csv("data/can_log.csv")

df["Fault Status"] = df.apply(detect_fault, axis=1)
df["Health Score"] = df.apply(calculate_health_score, axis=1)

st.subheader("📊 Key Operating Metrics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Average RPM", int(df["rpm"].mean()))

with col2:
    st.metric("Average Current (A)", round(df["current"].mean(), 2))

with col3:
    st.metric("Average Temperature (°C)", round(df["temperature"].mean(), 2))


latest_health = df["Health Score"].iloc[-1]

if latest_health >= 80:
    st.success(f"System Health: {latest_health}% (Good)")
elif latest_health >= 50:
    st.warning(f"System Health: {latest_health}% (Moderate)")
else:
    st.error(f"System Health: {latest_health}% (Critical)")


st.subheader("📈 Sensor Trends Over Time")

col_left, col_right = st.columns([2, 1])

with col_left:
    fig, ax = plt.subplots()
    ax.plot(df["timestamp"], df["rpm"], label="RPM")
    ax.plot(df["timestamp"], df["current"], label="Current (A)")
    ax.plot(df["timestamp"], df["temperature"], label="Temperature (°C)")
    ax.set_xlabel("Time")
    ax.set_ylabel("Value")
    ax.legend()
    st.pyplot(fig)

with col_right:
    st.subheader("🩺 Health Score")
    st.line_chart(df["Health Score"])


st.subheader("⚠️ Detected Fault Events")

faults = df[df["Fault Status"] != "NORMAL"]

if faults.empty:
    st.success("No faults detected during operation.")
else:
    st.dataframe(
        faults[["timestamp", "Fault Status"]],
        use_container_width=True
    )
