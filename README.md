# 🛰️ Network Layer: Data Plane Simulation

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![Status](https://img.shields.io/badge/Status-Completed-success)
![License](https://img.shields.io/badge/License-MIT-lightgrey)
![Category](https://img.shields.io/badge/Topic-Computer_Networks-green)

---

## 📘 Overview

This project simulates the **data plane** operations of a network router using Python.  
It demonstrates how routers process packets — from **interpreting IP addresses**, to **selecting output links via Longest Prefix Match (LPM)**, and **scheduling packets** using different queueing algorithms.

---

## 🎯 Objective

To implement and understand the fundamental mechanisms behind router operations:
1. **IP Address Manipulation** — Converting dotted-decimal IPs into binary and extracting subnet prefixes.
2. **Routing with Longest Prefix Match (LPM)** — Determining the correct output interface for each destination IP.
3. **Packet Scheduling** — Managing outgoing packets using FIFO and Priority scheduling policies.

---

## 🧩 Project Structure

netlab/
├── ip_utils.py # IP to binary conversion and CIDR prefix extraction
├── router.py # Router class implementing Longest Prefix Match (LPM)
├── scheduler.py # FIFO and Priority-based packet scheduling
└── test_run.py # Test script to validate all modules

markdown
Copy code

---

## ⚙️ Implementation Details

### 🧠 Part 1: IP Utilities (`ip_utils.py`)
- **Functions:**
  - `ip_to_binary(ip_address)` → Converts IPv4 addresses into 32-bit binary.
  - `get_network_prefix(ip_cidr)` → Extracts the prefix bits from a CIDR (e.g., `/24` or `/23`).
- **Concept Used:** CIDR (Classless Inter-Domain Routing)

### 🌐 Part 2: Router (`router.py`)
- Implements **Longest Prefix Match (LPM)** algorithm.
- Routes packets based on the **most specific matching prefix**.
- Routing table entries are sorted **descending by prefix length**, ensuring that the first match is the best match.

### 🚦 Part 3: Scheduler (`scheduler.py`)
- **FIFO (First-In-First-Out):** Sends packets in order of arrival.
- **Priority Scheduling:** Sends high-priority packets first (0 = High, 1 = Medium, 2 = Low).
- Demonstrates how routers manage congestion and ensure QoS (Quality of Service).

---

## 🧪 Sample Test Run

python test_run.py

shell
Copy code

### ✅ Output:
[Part 1] OK
[Part 2] OK
[Part 3] OK
All tests passed

yaml
Copy code

---

## 📄 Report Summary

The project report includes:
- Theoretical background of CIDR, LPM, and scheduling algorithms  
- Code explanation and logic flow  
- Experimental outputs and analysis  
- Conclusions on how data plane mechanisms work  

📘 Report file: **Network_Layer_Data_Plane_Report.pdf**

---

## 🧠 Learning Outcomes

By completing this project, you’ll understand:
- How routers perform **Longest Prefix Matching** for forwarding decisions.  
- The working of **CIDR notation** and IP subnetting.  
- How **scheduling algorithms** affect packet transmission order.  
- The connection between theoretical networking concepts and real code implementations.

---

## 🧑‍💻 Author

**Sparsh Ranjan**  
📚 Computer Networks — Data Plane Simulation Project  
🕓 October 2025

---

## 🪪 License

This project is licensed under the [MIT License](LICENSE).

---

⭐ If you found this project helpful, consider giving it a **star** on GitHub!
