

#                          Network Intrusion Detection System (NIDS)

## Overview

This project is a Network Intrusion Detection System (NIDS) developed in Python as part of the CodeAlpha Cyber Security Internship.

The system monitors network traffic in real time, analyzes packets using predefined security rules, detects suspicious activities, generates alerts, and logs incidents for further investigation. A Streamlit dashboard is included to visualize alerts and monitoring data.

---

## Features

- Real-time packet capture using Scapy  
- Detection of suspicious network activities  
- Blocked IP address monitoring  
- Suspicious port detection  
- Large packet detection  
- ICMP traffic monitoring  
- Alert generation and incident logging  
- Streamlit dashboard for visualization  
- Continuous network monitoring  
- Log file cleaner utility  

---

## Technologies Used

- Python 3  
- Scapy  
- Streamlit  
- Pandas  
- JSON  
- Logging Module  

---

## Project Structure

```text
CodeAlpha_NetworkIDS/
│
├── config/
│   └── rules.json
├── dashboard/
│   └── dashboard.py
├── logs/
│   ├── alerts.log
│   └── incidents.txt
├── modules/
│   ├── __init__.py
│   ├── alert_system.py
│   ├── intrusion_rules.py
│   ├── logger.py
│   ├── packet_analyzer.py
│   └── packet_capture.py
├── Screenshots/
│   ├── terminal.png
│   └── dashboard.png
├── main.py
├── requirements.txt
└── README.md
````

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/elijahalex1225/CodeAlpha_NetworkIDS.git
cd CodeAlpha_NetworkIDS
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

## ⚠️ Important: Run with Administrator Privileges

This project requires elevated permissions to capture live network traffic.

### Windows

Run Command Prompt or PowerShell as **Administrator** before executing the program.

###  Linux / macOS

Use sudo:

```bash
sudo python3 main.py
```

---

### Run the IDS

```bash
python main.py
```

---

### Launch Dashboard

Open a new terminal and run:

```bash
streamlit run dashboard/dashboard.py
```

Dashboard will be available at:

```text
http://localhost:8501
```

---

### Clean Log Files (Optional)

```bash
python clean_logs.py
```

---

## Detection Rules

The IDS can detect:

* Blocked IP addresses
* Suspicious ports
* Large packets
* ICMP traffic
* Potential network scanning behavior

Rules can be modified in:

```text
config/rules.json
```
---
## Logging

### Alerts Log

```
logs/alerts.log
```

Stores generated security alerts with timestamps.

### Incidents Log

```
logs/incidents.txt
```

Stores detected intrusion incidents for tracking and analysis.

---

## Screenshots

### IDS Running Terminal

![IDS Terminal](Screenshots/terminal.png)

### Streamlit Dashboard

![Dashboard](Screenshots/dashboard.png)

---

## Quick Commands

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run IDS

```bash
python main.py
```

### Launch Dashboard

```bash
streamlit run dashboard/dashboard.py
```

### View Logs (Windows)

```bash
type logs\alerts.log
type logs\incidents.txt
```

---

## Author

**Alex Elijah**

* Computer Network Engineering Student
* University of Malawi
* CodeAlpha Cyber Security Internship

GitHub: [https://github.com/elijahalex1225](https://github.com/elijahalex1225)

---

## License

This project was developed for educational and internship purposes.
