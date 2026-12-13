from google import genai
def diagnose_anomalies(anomalies,manual_text,api_key):
  """Diagnose anomalies using Google GenAI API."""
  if len(anomalies) == 0:
    return "No anomalies detected."
  else:
    prompt = f"Act as a Spacecraft Flight Director and analyze the following anomalies in the telemetry data: {anomalies} and provide a detailed diagnosis. Additionally, consider the following input: {manual_text}. Also cite the exact rule number from the manual for every anamoly timestamp and list immediate recovery actions"
  try:
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(model="gemini-3.5-flash-lite",contents = prompt)
    return response.text
  except Exception as e:
   return f"AI Director offline : {e}"

if __name__ == "__main__":
  from telemetry_loader import load_telemetry
  from anomaly_engine import detect_anomalies
  from pathlib import Path
  manual_file = Path(__file__).parent / "data" / "spacecraft_manual.txt"
  with open(manual_file, "r") as f:
   spacecraft_manual = f.read()
  telemetry_file = Path(__file__).parent / "data" / "sample_telemetry.csv"
  telemetry_data = load_telemetry(telemetry_file)
  anomalies = detect_anomalies(telemetry_data)  
  my_key = ""
  print(diagnose_anomalies(anomalies,spacecraft_manual,my_key))