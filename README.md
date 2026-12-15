# 🛰️ Spacecraft Telemetry Workstation
### A learning project: spacecraft telemetry anomaly detection with AI-generated explanations
A spacecraft telemetry monitoring and anomaly detection workstation built with Python, Streamlit, Matplotlib, and Google's Gemini API.

Spacecraft Telemetry Workstation processes telemetry readings, identifies potentially abnormal operating conditions, visualizes sensor behaviour, and uses an AI "Flight Director" (a Gemini-based assistant) to generate explanations of detected anomalies, using a reference manual as context.
The project brings together data processing, rule-based anomaly detection, telemetry visualization, and generative AI in an interactive mission-control-style interface.

---

## 🚀 Project Overview

Spacecraft continuously transmit telemetry data containing information about their operating conditions. Monitoring this information is essential for identifying unusual behaviour and understanding potential system faults.

This project simulates part of that monitoring workflow through an interactive workstation.

Users can load spacecraft telemetry datasets, configure operating thresholds, inspect telemetry graphs, identify anomalies, and request AI-assisted diagnostics.

The system also uses a fictional spacecraft reference manual, written for this demo, to give the AI context.

## ✨ Key Features

### 1. Telemetry Data Processing
- Loads spacecraft telemetry from CSV files.
- Supports built-in telemetry datasets.
- Allows users to upload custom CSV telemetry files.
- Loads temperature, voltage, current, and timestamp columns. (Current is loaded but not currently used in anomaly detection.)
- Flags invalid temperature readings as sensor failures. Other columns are not yet validated.

### 2. Rule-Based Anomaly Detection

The anomaly detection engine evaluates telemetry readings against configurable operating thresholds.

Currently supported anomaly categories:

| Anomaly | Detection condition | Severity |
|---|---|---|
| Sensor Failure | Invalid temperature reading | Warning |
| Thermal Spike | Temperature exceeds maximum threshold | Critical |
| Low Voltage | Voltage falls below minimum threshold | Warning |
| Combined Thermal-Voltage Anomaly | High temperature and low voltage occur together | Critical |

Users can adjust the temperature and voltage thresholds through the Streamlit sidebar.

### 3. Telemetry Visualization

Built using Matplotlib, the visualization module provides:
- Temperature telemetry plots.
- Voltage telemetry plots.
- Visual identification of abnormal readings.
- Highlighted temperature and voltage anomalies.
- A dark-background monitoring interface.

### 4. AI-Powered Flight Director

The workstation integrates Google's Gemini API to provide AI-assisted anomaly diagnosis.

When anomalies are detected, the AI Flight Director:
- Analyses the identified telemetry anomalies.
- Considers the spacecraft reference manual.
- Attempts to identify relevant manual rules.
- Generates explanations of likely causes (hypotheses, not verified diagnoses).
- Suggests possible recovery actions. These are model-generated and have not been validated.

The AI diagnostic module is designed to make telemetry analysis more interpretable by translating detected anomalies into understandable technical reports.

### 5. Interactive Dashboard Interface

The Streamlit interface allows users to:
- Select between available telemetry datasets.
- Upload custom CSV files.
- Configure temperature and voltage thresholds.
- View telemetry visualizations.
- Inspect detected anomalies.
- Trigger AI-assisted diagnostics.

---

## 🧠 System Architecture

The project follows a modular architecture, separating telemetry processing, anomaly detection, visualization, and AI diagnostics.

```text
              SPACECRAFT TELEMETRY
                       |
                       v
              TELEMETRY LOADER
              telemetry_loader.py
                       |
                       v
               ANOMALY ENGINE
               anomaly_engine.py
                       |
                +------+------+
                |             |
                v             v
          VISUALIZATION   ANOMALY REPORT
          visualizer.py        |
                |              |
                v              v
           STREAMLIT     AI FLIGHT DIRECTOR
           DASHBOARD      ai_director.py
                               |
                               v
                         GEMINI API
                               |
                               v
                       AI DIAGNOSTIC
                           REPORT
```

### Project Modules

| File | Responsibility |
|---|---|
| `app.py` | Main Streamlit application and interface |
| `telemetry_loader.py` | Loads and preprocesses telemetry and manual data |
| `anomaly_engine.py` | Detects anomalies using configurable rules |
| `visualizer.py` | Generates telemetry plots and highlights anomalies |
| `ai_director.py` | Integrates Gemini for AI-assisted diagnosis |
| `requirements.txt` | Project dependencies |
| `data/` | Telemetry datasets and spacecraft reference manual |

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive workstation interface |
| Matplotlib | Telemetry visualization |
| Google Gemini API | AI-assisted anomaly diagnosis |
| CSV | Telemetry data storage and input |
| Git & GitHub | Version control and project management |

---

## 📂 Repository Structure

```text
Spacecraft-Telemetry-Workstation/
│
├── data/
│   ├── nasa_smap_telemetry.csv
│   ├── sample_telemetry.csv
│   └── spacecraft_manual.txt
│
├── app.py
├── telemetry_loader.py
├── anomaly_engine.py
├── visualizer.py
├── ai_director.py
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### Prerequisites

- Python installed on your system.
- Git installed on your system.
- A Google Gemini API key for AI diagnostic functionality.

### 1. Clone the Repository

```bash
git clone https://github.com/hasinimungara-alt/Spacecraft-Telemetry-Workstation.git
```

### 2. Navigate to the Project Directory

```bash
cd Spacecraft-Telemetry-Workstation
```

### 3. Create a Virtual Environment

```bash
python3 -m venv venv
```

Activate it:

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Launch the Workstation

```bash
streamlit run app.py
```

The Streamlit application will open in your browser.

---

## 🔑 Gemini API Configuration

The application provides a password-protected API key input in the Streamlit sidebar.

1. Obtain a Gemini API key through Google's developer platform.
2. Launch the application.
3. Enter your API key in the Gemini API Key field.
4. Select a telemetry dataset or upload your own.
5. Click **Run AI Diagnosis** after anomalies have been detected.

The anomaly detection and visualization functionality can operate independently of the AI diagnostic integration.

**Security note:** Never commit API keys, credentials, or other sensitive information to the GitHub repository.

---
## 📊 Available Datasets

**1. SMAP Channel P-1 (built-in)**

[Pick ONE:]
[A] 120 readings from channel P-1 of the public NASA SMAP anomaly dataset. The original values are anonymised and normalised, so the temperature/voltage columns here are a demonstration mapping and do not represent real sensor units.
[B] A synthetic dataset of 120 readings, inspired by the structure of SMAP channel P-1. It is not real spacecraft data.

**2. Fault Stress-Test Demo**

A synthetic 10-row dataset I wrote to demonstrate each anomaly rule. It is not real spacecraft data.

Users can also upload their own CSV files (expected columns: [timestamp, temperature, voltage, current]).

---

## 🎯 Project Objectives

This project explores the intersection of:

- Spacecraft telemetry monitoring.
- Data processing and analysis.
- Rule-based anomaly detection.
- Scientific data visualization.
- Generative AI and contextual diagnostics.
- Interactive engineering applications.

The broader objective is to explore how conventional telemetry monitoring systems can be complemented by AI-assisted diagnostic capabilities.

---
## 🔍 Limitations

- Anomaly detection uses simple threshold rules and has not been evaluated against labelled anomalies.
- The AI explanations have not been checked for accuracy and can be wrong.
- Built-in datasets are small, and one is synthetic.
- Current readings are loaded but not used for detection.
- The app is not connected to any live telemetry source.

## 👩‍💻 Author

**Hasini Mungara**

GitHub: [@hasinimungara-alt](https://github.com/hasinimungara-alt)

---

*Exploring the intersection of aerospace systems, Python engineering, telemetry analytics, and artificial intelligence.*
