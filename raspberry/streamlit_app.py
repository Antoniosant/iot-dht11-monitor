# streamlit_app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

DATA_FILE = "data.csv"

st.set_page_config(page_title="DHT11 Monitor", layout="wide")
st.title("🌡️ IoT DHT11 Temperature & Humidity Monitor")

def load_data():
    if not os.path.exists(DATA_FILE):
        return pd.DataFrame(columns=["timestamp", "temperature", "humidity"])
    return pd.read_csv(DATA_FILE, parse_dates=["timestamp"])

df = load_data()

if df.empty:
    st.info("Waiting for data... run reader.py on your Raspberry Pi.")
else:
    latest = df.iloc[-1]
    col1, col2 = st.columns(2)
    col1.metric("Temperature (°C)", f"{latest['temperature']:.1f}")
    col2.metric("Humidity (%)", f"{latest['humidity']:.1f}")

    st.divider()
    st.subheader("Historical Data")

    fig, ax = plt.subplots()
    ax.plot(df["timestamp"], df["temperature"], label="Temperature (°C)")
    ax.plot(df["timestamp"], df["humidity"], label="Humidity (%)")
    ax.set_xlabel("Time")
    ax.legend()
    st.pyplot(fig)

st.sidebar.write("Last update:", pd.Timestamp.now().strftime("%H:%M:%S"))
if st.sidebar.button("Refresh"):
    st.experimental_rerun()
