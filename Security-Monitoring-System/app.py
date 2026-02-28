from flask import Flask, render_template, request, redirect
import datetime
import json
import os
from detection_engine import analyze_logs, generate_fake_attack

app = Flask(__name__)
alert_status_store = {}

LOG_FILE = "logs/activity.log"

# Ensure log folder exists
os.makedirs("logs", exist_ok=True)

def write_log(user, action, ip):
    log_entry = {
        "timestamp": str(datetime.datetime.now()),
        "user": user,
        "ip": ip,
        "action": action
    }

    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(log_entry) + "\n")

@app.route("/")
def home():
    return render_template("login.html")

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "admin123":
            return redirect("/dashboard")

    return render_template("login.html")

@app.route("/dashboard")
def dashboard():

    alerts = analyze_logs()

    for alert in alerts:
        alert_id = alert["id"]
        if alert_id in alert_status_store:
            alert["status"] = alert_status_store[alert_id]

    high_alerts = sum(1 for a in alerts if a["severity"] == "High")
    medium_alerts = sum(1 for a in alerts if a["severity"] == "Medium")
    low_alerts = sum(1 for a in alerts if a["severity"] == "Low")

    total_logs = len(alerts)
    print(alerts)

    return render_template(
        "dashboard.html",
        total_logs=total_logs,
        high_alerts=high_alerts,
        medium_alerts=medium_alerts,
        low_alerts=low_alerts,
        recent_alerts=alerts
    )


@app.route("/update_status/<alert_id>/<new_status>")
def update_status(alert_id, new_status):
    alert_status_store[alert_id] = new_status
    return redirect("/dashboard")

@app.route("/alert/<alert_id>")
def alert_detail(alert_id):
    alerts = analyze_logs()

    for alert in alerts:
        if alert["id"] == alert_id:
            return render_template("alert_detail.html", alert=alert)

    return "Alert Not Found"

@app.route("/simulate")
def simulate_attack():
    generate_fake_attack()
    return render_template("simulate.html")

if __name__ == "__main__":
    app.run(debug=True)