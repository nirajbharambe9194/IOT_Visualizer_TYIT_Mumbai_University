# Raspberry Pi IoT Practicals — Real Code

Working scripts for the software/integration practicals from your list —
these are meant to run on an actual Raspberry Pi, not the browser simulator.

## Files

| File | Practical | What it does |
|---|---|---|
| `02_telegram_gpio_control.py` | 2 | Telegram bot with `/led_on`, `/led_off`, `/status` commands to control a GPIO pin |
| `13a_mqtt_publisher.py` | 13 | Publishes ON/OFF commands to an MQTT topic |
| `13b_mqtt_subscriber.py` | 13 | Subscribes to that topic and drives an LED accordingly |
| `14_flask_relay_dashboard.py` | 14 | Web dashboard (Flask) with ON/OFF buttons for a relay |
| `17_node_red_flow.json` | 17 | Node-RED flow: physical button + LED + dashboard switch, with the 5-second force-on behavior |
| `18_system_stats.py` | 18 | Prints CPU%, memory%, and CPU temperature every second |

## Quick setup on the Pi

```bash
sudo apt update
sudo apt install -y python3-pip mosquitto mosquitto-clients   # mosquitto only needed for practical 13
pip install RPi.GPIO Flask paho-mqtt psutil python-telegram-bot --break-system-packages
```

Each script's docstring at the top has its specific setup notes (bot tokens,
broker address, etc.) — open the file and read the first comment block
before running it.

### Practical 17 (Node-RED)

1. Install Node-RED on the Pi if you haven't: `sudo apt install -y nodered`
2. Install the dashboard palette: in `~/.node-red`, run `npm install node-red-dashboard`
3. Start Node-RED, open the editor (usually `http://<pi-ip>:1880`)
4. Menu → Import → paste the contents of `17_node_red_flow.json` → Deploy
5. Adjust the GPIO pin numbers in the `rpi-gpio in`/`rpi-gpio out` nodes to match your wiring, then open the dashboard at `http://<pi-ip>:1880/ui`

## Wiring reference (BCM numbering)

- LED: GPIO17 → resistor → LED anode → LED cathode → GND
- Push button: GPIO27 → button → GND (button practical uses internal pull-up, so pin reads LOW when pressed)
- Relay module: GPIO22 → relay IN, plus VCC/GND

## A note on Practical 20 (Windows IoT Core)

Worth knowing before you spend time on this one: **Windows 10 IoT Core is
discontinued**. Microsoft ended mainstream support back in November 2020,
and active development for the Raspberry Pi actually stopped even earlier
(around 2018) — Microsoft only ever officially supported the Pi 2 (rev 1)
and the non-Plus Pi 3B, and there's no Windows 11 IoT Core successor for
Raspberry Pi. It won't boot on a Pi 4, 400, or 5.

If this is a fixed part of your syllabus, you can still find the old
Microsoft image and BSP archived on GitHub (`raspberrypi/windows-drivers`)
for a historical/legacy exercise — just budget time for a genuinely old,
unsupported toolchain, and don't build anything you plan to keep using






# IoT Practicals – Visualizer Mumbai University NEP 2020

This repository contains **IoT and Raspberry Pi practicals** based on the **Mumbai University NEP 2020 curriculum**. It includes hands-on experiments covering GPIO, sensors, communication protocols, IoT dashboards, automation, security, and system monitoring.

## Practicals Covered

1. LED blinking patterns using Raspberry Pi GPIO.
2. Control Raspberry Pi GPIO using Telegram.
3. Interface TM1637 and display the current time.
4. Interface a GPS module with Raspberry Pi.
5. Interface ADS1115 and implement a basic oscilloscope.
6. Interface a 16×2 LCD using an I2C module.
7. Read and write RFID tags/cards.
8. Interface a fingerprint sensor.
9. Capture images and videos using Pi Camera.
10. Design an IoT-based home automation system.
11. Interface RFID, fingerprint sensor, and 16×2 LCD to display UID matching status.
12. Simulate a door lock using a fingerprint sensor and relay module.
13. Implement MQTT Publisher–Subscriber using Paho MQTT and control an LED.
14. Create a Flask web dashboard to control a relay.
15. Implement two-factor authentication using RFID, fingerprint, and relay.
16. Create a camera-based motion detector with LCD status messages.
17. Create a Node-RED dashboard integrating a physical push-button and LED.
18. Monitor Raspberry Pi CPU usage, memory usage, and CPU temperature.
19. Implement RFID/fingerprint-based access control with LCD, LED, relay, and event logging.
20. Install and run a demo using Windows IoT Core on Raspberry Pi.
21. Additional Raspberry Pi, IoT, sensor, GPIO, networking, and automation programs.

## Technologies & Hardware

* Raspberry Pi
* Python
* GPIO
* MQTT / Paho MQTT
* Flask
* Node-RED
* Telegram Bot
* I2C
* TM1637
* GPS Module
* ADS1115
* 16×2 LCD
* RFID Module
* Fingerprint Sensor
* Pi Camera
* Relay Module
* LEDs and Push Buttons
* Windows IoT Core

## Purpose

These practicals are intended to provide hands-on experience in **IoT system design, Raspberry Pi programming, sensor interfacing, communication protocols, web-based control, automation, and embedded security**.

## Course

**Mumbai University – NEP 2020**
**Subject:** Internet of Things (IoT) / IoT Practicals
**Platform:** Raspberry Pi

## Repository Structure

Each practical can be organized in its own directory with source code, circuit diagrams, configuration files, and documentation.

```text
IoT-Practicals/
├── 01-LED-Blinking/
├── 02-Telegram-GPIO-Control/
├── 03-TM1637-Clock/
├── 04-GPS/
├── 05-ADS1115-Oscilloscope/
├── 06-I2C-LCD/
├── 07-RFID/
├── 08-Fingerprint/
├── 09-Pi-Camera/
├── 10-Home-Automation/
├── 11-RFID-LCD/
├── 12-Fingerprint-Door-Lock/
├── 13-MQTT/
├── 14-Flask-Dashboard/
├── 15-Two-Factor-Authentication/
├── 16-Motion-Detector/
├── 17-Node-RED/
├── 18-System-Monitoring/
├── 19-Access-Control/
├── 20-Windows-IoT-Core/
└── Other-Programs/
```

## Note

GPIO pin numbers, wiring, dependencies, and configuration may vary depending on the Raspberry Pi model and connected hardware. Always verify the circuit connections before powering the components.

---

**IoT Practicals | Raspberry Pi | Mumbai University NEP 2020**

long-term on it. If the goal is just "run a demo IoT program on Windows on
a Pi-like device," a more current alternative worth mentioning to your
instructor is Windows 11 IoT Enterprise on x86 hardware, or sticking with
Raspberry Pi OS for the rest of the course.
