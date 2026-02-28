# Security Monitoring & Incident Response System  
### Cryptonic Area Virtual Internship – Cybersecurity Domain  

---

## 📌 Project Overview

This project is developed as part of the **Cryptonic Area Virtual Internship** under the **Cybersecurity – Security Monitoring & Incident Response** domain.

The system simulates a real-world Security Operations Center (SOC) monitoring dashboard.

### Key Functionalities:

- Log Monitoring  
- Suspicious Activity Detection  
- Alert Classification  
- Incident Response Workflow  
- Real-time Alert Updates  

### Tech Stack:

- Python  
- Flask  
- HTML  
- CSS  
- JSON Log Parsing  

---

# 🧠 1. Detection Logic & Explanation

## 🔍 Log Source

The system reads log data from:

```
logs/activity.log
```

Each log entry contains:

- timestamp  
- ip  
- action  
- user  

---

## ⚙ Detection Workflow

1. Reads the log file line by line.  
2. Parses each JSON entry.  
3. Identifies suspicious actions such as:
   - `login_failed`  
4. Tracks failed login attempts per IP.  
5. If failed attempts ≥ 5:
   - Generates a **High Severity Alert**.  
6. Creates an alert object containing:
   - Timestamp  
   - Source IP  
   - Event  
   - Severity  
   - Status (Open)  

---

## 🚨 Severity Classification

| Condition | Severity |
|-----------|----------|
| ≥ 5 failed logins | High |
| Repeated suspicious activity | Medium |
| Minor irregular activity | Low |

This simulates brute-force detection used in SOC environments.

---

# 🔁 2. Incident Scenarios & Response Steps

## 🟥 Scenario 1: Brute Force Attack

**Condition:**  
Multiple failed login attempts from the same IP.

**Detection:**  
Failed attempts ≥ 5.

**Severity:**  
High

### Response Steps:

1. Alert generated on Dashboard.  
2. Analyst clicks **Investigate**.  
3. Status changes to "Investigating".  
4. IP behavior reviewed.  
5. If confirmed malicious → Click **Resolve**.  
6. Status changes to "Resolved".  

---

## 🟧 Scenario 2: Suspicious Login Pattern

**Condition:**  
Repeated unusual login behavior.

**Severity:**  
Medium

**Response:**

- Monitor activity  
- Validate login behavior  
- Escalate if required  

---

# 🔮 3. Future Improvement Scope

- Database integration (MySQL / PostgreSQL)  
- Role-Based Access (Admin / Analyst)  
- Email Notifications  
- Real-time WebSocket Alerts  
- SIEM Integration  
- Automated IP Blocking  
- Graphical Analytics Dashboard  
- Machine Learning-based anomaly detection  
- Log Export & Reporting Module  

---

# 🏗 System Architecture

```
User
  ↓
Login Page
  ↓
Dashboard
  ↓
Log Analyzer (detection_engine.py)
  ↓
Alert Generation
  ↓
Investigation / Resolution Workflow
```

---

# 📂 Project Structure

```
Security-Monitoring-System/
│
├── app.py
├── detection_engine.py
├── requirements.txt
├── README.md
│
├── logs/
│   └── activity.log
│
├── screenshots/
│   ├── login_page.png
│   ├── dashboard_overview.png
│   ├── alerts_generated.png
│   ├── alert_details.png
│   ├── alert_workflow_investigating.png
│   ├── alert_workflow_resolve.png
│   └── simulate_button.png
│
├── static/
│   └── css/
│
└── templates/
    ├── login.html
    ├── dashboard.html
    └── alert_detail.html
```

---

# 📸 Screenshots

## 🔐 Login Page

![Login Page](screenshots/login_page.png)

---

## 📊 Dashboard Overview

![Dashboard Overview](screenshots/dashboard_overview.png)

---

## 🚨 Alerts Generated

![Alerts Generated](screenshots/alerts_generated.png)

---

## 📄 Alert Details View

![Alert Details](screenshots/alert_details.png)

---

## 🔎 Alert Workflow – Investigating

![Investigating](screenshots/alert_workflow_investigating.png)

---

## ✅ Alert Workflow – Resolved

![Resolved](screenshots/alert_workflow_resolve.png)

---

## 🎯 Simulate Attack Button

![Simulate Button](screenshots/simulate_button.png)

---

# 🚀 How to Run the Project

## Install Dependencies

```
pip install -r requirements.txt
```

## Run Application

```
python app.py
```

## Open in Browser

```
http://127.0.0.1:5000
```

---

# 🏁 Conclusion

This project demonstrates:

- Security Log Monitoring  
- Threat Detection  
- Alert Classification  
- Incident Response Workflow  
- SOC-style Dashboard Monitoring  

It provides practical exposure to real-world Security Monitoring & Incident Response operations in a simulated environment.