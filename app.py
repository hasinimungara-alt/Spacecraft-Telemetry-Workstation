import streamlit as st
from pathlib import Path
from matplotlib import pyplot as plt
from telemetry_loader import load_telemetry
from telemetry_loader import load_manual
from anomaly_engine import detect_anomalies
from ai_director import diagnose_anomalies
from visualizer import plot_telemetry
st.title("Spacecraft Telemetry Anomaly Detection and Diagnosis")
api_key = st.sidebar.text_input("Gemini API Key", type="password")
dataset_choice = st.sidebar.selectbox("Pick a dataset",["NASA SMAP Channel P-1 (120 Readings)","Fault Stress-Test Demo(10 Rows)"])
uploaded_file = st.file_uploader("Upload Telemetry CSV", type=["csv"])
max_temp = st.sidebar.slider("Max Temp (C)", 30.0, 90.0, 60.0)
min_volts = st.sidebar.slider("Min Volts (V)", 15.0, 28.0, 24.0)
if uploaded_file is not None:
  Path("temp_upload.csv").write_bytes(uploaded_file.getvalue())
  packets = load_telemetry("temp_upload.csv")
elif  dataset_choice == "NASA SMAP Channel P-1 (120 Readings)":
  packets = load_telemetry(Path(__file__).parent / "data" / "nasa_smap_telemetry.csv")
else:
  packets = load_telemetry(Path(__file__).parent / "data" / "sample_telemetry.csv")
manual_file = Path(__file__).parent / "data" / "spacecraft_manual.txt"
manual_text= load_manual(manual_file)
anomalies = detect_anomalies(packets, max_temp, min_volts)
fig = plot_telemetry(packets, anomalies, max_temp, min_volts) 
st.pyplot(fig)
if len(anomalies)>0:
  st.table(anomalies)
if st.button("Run AI Diagnosis"):
  if not api_key:
    st.warning("Please enter your Gemini API key in the sidebar.")
  else:
    st.info(diagnose_anomalies(anomalies, manual_text, api_key))  
