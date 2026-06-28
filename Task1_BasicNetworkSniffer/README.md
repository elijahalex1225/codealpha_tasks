
---
#  CodeAlpha Basic Network Sniffer

A Python-based network packet sniffer and visualization tool built using **Scapy**, designed to capture, analyze, and visualize live network traffic in real time.

This project was developed as part of the **CodeAlpha Cyber Security Internship**.

---

##  Project Structure

```
CodeAlpha_BasicNetworkSniffer/
│
├── sniffer.py              # Python packet sniffer (Scapy)
├── dashboard.html          # Web-based traffic dashboard
├── packets.json            # Captured packet data (JSON format)
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
│
├── screenshots/
│   ├── dashboard.png
│   └── terminal.png
│
└── LICENSE  (MIT License)
```

---

##  Requirements

* Python 3.x
* Scapy library

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/elijahalex1225/CodeAlpha_BasicNetworkSniffer.git
cd CodeAlpha_BasicNetworkSniffer
```

---

### 2. Install Dependencies

```bash
pip install scapy
```

---

##  Features

###  Live Network Capture

* Captures real-time network packets using Scapy

### Protocol Detection

Supports multiple network protocols:

* TCP
* UDP
* ICMP
* ARP

###  Packet Analysis

Extracts key network information:

* Source & Destination IP / MAC addresses
* Source & Destination ports
* Packet size
* Protocol type
* Timestamp

### Traffic Visualization Dashboard

* Interactive HTML dashboard
* Live packet table view
* Protocol-based traffic statistics
* Easy-to-read network insights

###  Data Logging

* Stores captured packets in structured JSON format
* Enables offline analysis and reporting

---

##  Technologies Used

* Python 3
* Scapy
* HTML, CSS, JavaScript

---

## How to Run

### 1. Start Packet Sniffer

```bash
python sniffer.py
```

>  Run as Administrator (Windows) or use `sudo` (Linux/macOS) for proper packet capture permissions.

---

### 2. Open Dashboard

Open the file:

```
dashboard.html
```

 Recommended: Use **VS Code Live Server extension** for real-time updates.

---
## Screenshots

### IDS Running Terminal

![ Terminal](Screenshots/terminal.png)

### Streamlit Dashboard

![Dashboard](Screenshots/dashboard.png)

---

## Author

**Alex Elijah**

* Computer Network Engineering Student
* University of Malawi
* CodeAlpha Cyber Security Internship

GitHub: [https://github.com/elijahalex1225](https://github.com/elijahalex1225)

---

##  License

This project is for **educational purposes only**.

---

