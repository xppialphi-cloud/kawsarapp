import streamlit as st

st.title("My IoT Dashboard")

temperature = 25
voltage = 220
current = 5

st.metric("Temperature", f"{temperature} °C")
st.metric("Voltage", f"{voltage} V")
st.metric("Current", f"{current} A")
