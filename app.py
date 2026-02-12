import streamlit as st
import random
import pandas as pd
import time

st.set_page_config(page_title="ESP32 Dashboard", layout="wide")

st.title("🚀 ESP32 Sensor Dashboard")

# Auto refresh every 1 second
st_autorefresh = st.empty()
time.sleep(1)

# --- Generate Sensor Values ---
temperature = random.randint(20, 40)
humidity = random.randint(40, 90)
infrared = random.choice(["Object Detected", "No Object"])

gyro_values = {
    "X": random.randint(-250, 250),
    "Y": random.randint(-250, 250),
    "Z": random.randint(-250, 250)
}

acc_values = {
    "X": random.uniform(-2, 2),
    "Y": random.uniform(-2, 2),
    "Z": random.uniform(-2, 2)
}

# --- Display Top Metrics ---
col1, col2, col3 = st.columns(3)

col1.metric("🌡 Temperature (°C)", temperature)
col2.metric("💧 Humidity (%)", humidity)
col3.metric("📡 Infrared Sensor", infrared)

# --- Charts Section ---
st.subheader("🌀 Gyroscope Data")
st.line_chart(pd.DataFrame([gyro_values]))

st.subheader("📍 Accelerometer Data")
st.line_chart(pd.DataFrame([acc_values]))

# Refresh Button
if st.button("🔄 Refresh"):
    st.rerun()

