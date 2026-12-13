from pathlib import Path
def detect_anomalies(packets,max_temp=60.0,min_volts=24.0):
  """Detect anomalies in telemetry packets """
  flag = False
  anomalies = []
  for packet in packets:
    if packet["temp"] == -999.0:
            (anomalies.append({"time": packet["time"], "temp": packet["temp"], "volts": packet["volts"],"fault_type": "SENSOR_FAILURE","severity": "WARNING"}))
    elif packet["temp"] > max_temp and packet["volts"] < min_volts:
       (anomalies.append({"time": packet["time"], "temp": packet["temp"], "volts": packet["volts"],"fault_type": "COMBINED_THERMAL_VOLTAGE","severity": "CRITICAL"}))
    elif packet["temp"] > max_temp:
      (anomalies.append({"time": packet["time"], "temp": packet["temp"], "volts": packet["volts"],"fault_type": "THERMAL_SPIKE","severity": "CRITICAL"}))
    elif packet["volts"] < min_volts:
      (anomalies.append({"time": packet["time"], "temp": packet["temp"], "volts": packet["volts"],"fault_type": "LOW_VOLTAGE","severity": "WARNING"}))
  return anomalies    
if __name__ == "__main__":
  from telemetry_loader import load_telemetry
  telemetry_file = telemetry_file = Path(__file__).parent / "data" / "sample_telemetry.csv"
  telemetry_data = load_telemetry(telemetry_file)
  anomalies = detect_anomalies(telemetry_data)
  print("\nAnomalies Detected:")
  for anomaly in anomalies:
    print(anomaly)