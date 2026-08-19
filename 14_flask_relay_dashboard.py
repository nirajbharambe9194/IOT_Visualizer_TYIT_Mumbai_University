"""
Practical 14: Flask web dashboard to control a relay module over GPIO.

Setup:
    pip install Flask RPi.GPIO --break-system-packages

Run:
    python3 14_flask_relay_dashboard.py

Then open, from any device on the same network:
    http://<raspberry-pi-ip>:5000
"""

import RPi.GPIO as GPIO
from flask import Flask, render_template_string, redirect, url_for

RELAY_PIN = 22

GPIO.setmode(GPIO.BCM)
GPIO.setup(RELAY_PIN, GPIO.OUT)
GPIO.output(RELAY_PIN, GPIO.LOW)

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html>
<head>
  <title>Relay Dashboard</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>
    body { font-family: sans-serif; background:#111; color:#eee; text-align:center; padding-top:60px; }
    h1 { margin-bottom: 30px; }
    .state { font-size: 22px; margin-bottom: 30px; }
    .on { color: #4caf50; } .off { color: #e57373; }
    a.btn {
      display:inline-block; padding:16px 32px; margin:8px; border-radius:8px;
      text-decoration:none; font-size:18px; font-weight:bold; color:#fff;
    }
    .btn-on { background:#2e7d32; }
    .btn-off { background:#c62828; }
  </style>
</head>
<body>
  <h1>Relay Control</h1>
  <p class="state">Current state:
    <span class="{{ 'on' if state else 'off' }}">{{ 'ON' if state else 'OFF' }}</span>
  </p>
  <a class="btn btn-on" href="{{ url_for('turn_on') }}">Turn ON</a>
  <a class="btn btn-off" href="{{ url_for('turn_off') }}">Turn OFF</a>
</body>
</html>
"""


@app.route("/")
def index():
    state = GPIO.input(RELAY_PIN)
    return render_template_string(PAGE, state=state)


@app.route("/relay/on")
def turn_on():
    GPIO.output(RELAY_PIN, GPIO.HIGH)
    return redirect(url_for("index"))


@app.route("/relay/off")
def turn_off():
    GPIO.output(RELAY_PIN, GPIO.LOW)
    return redirect(url_for("index"))


if __name__ == "__main__":
    try:
        app.run(host="0.0.0.0", port=5000, debug=False)
    finally:
        GPIO.cleanup()
