# 🛡️ Signature-Based Intrusion Detection System (IDS)

---
## 🌐 Project Report 
[View Project Report](https://abhilashchitte.github.io/Signature-Based-IDS/)

## 📌 Project Overview

This project implements a signature-based Network Intrusion Detection System (NIDS) using Suricata as its primary detection engine.

The system monitors network traffic, analyses packets against predefined detection rules and generates security events. These events are processed through a Python-based alert management pipeline, stored in an SQLite database and presented through an interactive Streamlit dashboard.

The primary objective is to provide network visibility, identify potentially malicious activities and simplify security event monitoring through a centralised interface.

## ⚙️ Key Features

- **Suricata Integration:** Utilises the Suricata IDS engine for network traffic inspection and signature-based threat detection.
- **Real-Time Alert Monitoring:** Continuously processes Suricata EVE JSON logs to retrieve security events.
- **Signature-Based Detection:** Identifies suspicious network activities using Suricata detection rules.
- **Interactive Dashboard:** Provides a Streamlit-based interface for monitoring network security events.
- **Traffic Monitoring:** Displays network activity and relevant traffic statistics.
- **Alert Management:** Processes and categorises security alerts based on severity.
- **Database Integration:** Uses SQLite for persistent storage of detected security events.
- **Historical Attack Logs:** Allows users to review previously detected security events.
- **Log Export:** Supports exporting alert records for further examination.

## 🏗️ System Architecture

The application follows a modular architecture consisting of four primary stages:

1. **Network Traffic Capture:** Suricata monitors network traffic through the configured network interface.
2. **Threat Detection:** The Suricata detection engine evaluates traffic against configured signature rules.
3. **Event Processing and Storage:** Generated events are read from the EVE JSON log, processed by Python components and stored in SQLite.
4. **Visualisation and Monitoring:** Streamlit presents processed security events, traffic statistics and historical alerts.

### Detection Pipeline

```text
       Network Traffic
              |
              v
      Suricata IDS Engine
              |
              v
      Signature-Based Rules
              |
              v
         EVE JSON Logs
              |
              v
       Python Processing
              |
              v
        Alert Management
              |
              v
        SQLite Database
              |
              v
      Streamlit Dashboard
              |
       +------+------+
       |      |      |
    Overview Live  Attack
             Monitor Logs
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development and event processing |
| Suricata | Network intrusion detection engine |
| Streamlit | Interactive security dashboard |
| SQLite | Alert storage and database management |
| Pandas | Data processing and manipulation |
| Plotly | Data visualisation |
| Linux / Kali Linux | Development and testing environment |

## 📂 Project Structure

```text
Main/
│
├── app.py
│
├── config/
│   └── settings.py
│
├── engine/
|   ├── traffic_analyzer.py  
│   ├── packet_capture.py
│   └── alert_manager.py
│
├── dashboard/
│   ├── overview.py
|   ├── settings.py
│   ├── live_monitor.py
│   └── attack_logs.py
│
├── database/
│   └── schema.sql
│
├── utils/
|   ├── network_utils.py
│   └── export_utils.py
├── requirements.txt
└── README.md
```
## 🚀 Installation and Setup

### Prerequisites

- Python 3.13.11
- Suricata IDS
- Linux-based operating system
- pip package manager
- Git

### 1. Clone the Repository

```bash
mkdir SBD
cd SBD
git clone https://github.com/abhilashchitte/Signature-Based-IDS.git
```

### 2. Create a Virtual Environment( To isolate the project python requirements)

```bash
python3 -m venv IDS
source IDS/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download/Configure Suricata

```bash
sudo apt install suricata -y
```

Ensure Suricata is installed and configured to monitor the appropriate network interface.

```bash
sudo nano /etc/suricata/suricata.yaml
```
search for interface after command( Generally doesn't require any configurations)

Verify the installation:

```bash
suricata --build-info
```

Ensure the EVE JSON logging output is enabled and that the application is configured to read the correct EVE log path.

### 5. Launch the Application

```bash
sudo systemctl start suricata
```

Ensure Suricata is running and generating EVE JSON events.

```bash
sudo tail -f /var/log/suricata/eve.json
```

Open another terminal and run

```bash
nslookup google.com
```

Now you can check the tail of eve.json file generating events

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local dashboard using the URL displayed in the terminal.

## 🧪 Testing and Validation

The system can be evaluated in an isolated test environment by generating controlled network traffic and monitoring the resulting Suricata events.

***You can test your IDS setup by running test python file from test folder ( Run test files in the same venv as the project)***

Suggested validation activities:

- Nmap-based network scanning tests.
- TCP and UDP traffic monitoring.
- Testing configured Suricata detection signatures.
- Verification of EVE JSON event generation.
- Validation of alert processing and database storage.
- Verification of dashboard alert updates.

**Note:** Perform security testing only against systems and networks for which you have explicit authorisation.

## 📊 Dashboard Modules

The application provides three primary monitoring views:

**1. Overview Dashboard**
- Network traffic statistics.
- Security alert summaries.
- Visual representation of detected events.

**2. Live Monitor**
- Recent security alerts.
- Threat severity information.
- Continuously refreshed monitoring view.

**3. Attack Logs**
- Historical security events.
- Severity-based filtering.
- Exportable alert records.

## 🔮 Future Enhancements

- Integration of additional custom Suricata detection rules.
- Advanced alert correlation and analysis.
- Enhanced network traffic visualisation.
- Automated incident reporting.
- Threat intelligence integration.
- Improved alert prioritisation and investigation workflows.

## 🎯 Project Objective

This project demonstrates practical implementation of network intrusion detection concepts, Suricata rule-based monitoring, security event processing, database integration and dashboard development.

It also provides hands-on exposure to network security monitoring and the fundamentals of Security Operations Centre (SOC) workflows.

## 👨‍💻 Author

**Abhilash CH**

Cybersecurity | Network Security | Python | Blue Team Operations

---
