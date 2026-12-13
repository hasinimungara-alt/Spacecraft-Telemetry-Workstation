from pathlib import Path
import csv
def load_telemetry(file_path):
  """load telemetry data from a CSV file and return it as a list of dictionaries."""
  try:
    with open(file_path, mode='r') as csvfile:
      reader = csv.DictReader(csvfile)
      telemetry_data = []
      for i, row in enumerate(reader):
       clean_row = {k.strip().lower(): v.strip() for k, v in row.items() if k}
       time_val = clean_row.get("time") or clean_row.get("timestamp") or f"T+{i}"
       temp_raw = clean_row.get("temp") or clean_row.get("temperature") or clean_row.get("value")
       volts_raw = clean_row.get("volts") or clean_row.get("voltage") or "28.0"
       current_raw = clean_row.get("current") or clean_row.get("amperage") or "4.2"
       if temp_raw is None or temp_raw == "":
             vals = list(clean_row.values())
             temp_raw = vals[0] if vals else "-999.0"
         try:
           telemetry_data.append({"time": time_val, "temp": float(temp_raw), "volts": float(volts_raw), "current": float(current_raw)})
         except (ValueError, TypeError):
           continue       
   return telemetry_data
  except FileNotFoundError:
    print(f"Error: The file {file_path} was not found.")
    return []    
  
def load_manual(file_path):
    try:
        reader = Path(file_path).read_text()
        return reader
    except FileNotFoundError:
        print(f"Error:Manual not found")
        return "Manual not found"
if __name__ == "__main__":
    telemetry_file = Path(__file__).parent / "data" / "sample_telemetry.csv"
    manual_file = Path(__file__).parent / "data" / "spacecraft_manual.txt"
    
    telemetry_data = load_telemetry(telemetry_file)
    manual_data = load_manual(manual_file)
    
    print("Telemetry Data:")
    for row in telemetry_data:
        print(row)
    
    print("\nManual Data:")
    print(manual_data)
