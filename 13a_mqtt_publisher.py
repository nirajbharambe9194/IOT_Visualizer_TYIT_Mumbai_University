"""
Practical 13: MQTT publisher - part 1 of the pub/sub pair.

This script publishes ON/OFF commands to an MQTT broker. Run it on the
same Pi as the subscriber (for testing) or on a different machine, as
long as both point at the same broker.

Setup:
    pip install paho-mqtt --break-system-packages

You need an MQTT broker reachable from the Pi. Options:
    - Install Mosquitto locally: sudo apt install mosquitto mosquitto-clients
    - Use a public test broker for learning only: broker.hivemq.com (port 1883)

Run:
    python3 13a_mqtt_publisher.py
Then type "on" or "off" and press Enter to publish a command.
"""

import time
import paho.mqtt.client as mqtt

BROKER_HOST = "localhost"      # change to your broker's address/IP
BROKER_PORT = 1883
TOPIC = "home/led1/set"

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="pi-publisher")


def on_connect(client, userdata, flags, reason_code, properties):
    print(f"Connected to broker (reason code: {reason_code})")


client.on_connect = on_connect
client.connect(BROKER_HOST, BROKER_PORT, keepalive=60)
client.loop_start()

print(f"Publishing to topic '{TOPIC}'. Type 'on' or 'off' then Enter ('q' to quit).")
try:
    while True:
        cmd = input("> ").strip().lower()
        if cmd == "q":
            break
        if cmd in ("on", "off"):
            client.publish(TOPIC, cmd.upper(), qos=1)
            print(f"Published: {cmd.upper()}")
        else:
            print("Type 'on', 'off', or 'q'")
finally:
    client.loop_stop()
    client.disconnect()
