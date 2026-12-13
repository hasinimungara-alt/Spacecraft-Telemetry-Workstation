from pathlib import Path
def plot_telemetry(packets, anomalies, max_temp=60.0, min_volts=24.0): 
  import matplotlib.pyplot as plt 
  times = [packet["time"] for packet in packets]
  temps = [None if packet["temp"] == -999.0 else packet["temp"] for packet in packets]
  volts = [packet["volts"] for packet in packets]
  temp_anom_vals =[]
  temp_anom_times = []
  volts_anom_vals = []
  volts_anom_times = []
  for packet in packets:
    if (packet["temp"]!= -999.0 and packet["temp"] > max_temp):
            temp_anom_vals.append(packet["temp"]) 
            temp_anom_times.append(packet["time"])  
    if (packet["volts"] < min_volts):
            volts_anom_vals.append(packet["volts"])
            volts_anom_times.append(packet["time"])
  plt.style.use("dark_background")
  fig,ax= plt.subplots()
  ax.plot(times, temps, linewidth=2, label="Temp") 
  ax.plot(times, volts, linewidth=2, label="Volts")
  ax.scatter(temp_anom_times,temp_anom_vals,color = "red",label = "Temperature Anomalies",s=100)
  ax.scatter(volts_anom_times,volts_anom_vals,color = "orange",label = "Voltage Anomalies",s=100)
  ax.set_xlabel("Time")
  ax.set_ylabel("Values")
  ax.set_title("Telemetry Data with Anomalies")
  ax.legend()
  return fig

if __name__ == "__main__":
  from telemetry_loader import load_telemetry
  from anomaly_engine import detect_anomalies
  from matplotlib import pyplot as plt
  telemetry_file = Path(__file__).parent / "data" / "sample_telemetry.csv"
  telemetry_data = load_telemetry(telemetry_file)
  anomalies = detect_anomalies(telemetry_data)
  fig = plot_telemetry(telemetry_data, anomalies)
  plt.show()