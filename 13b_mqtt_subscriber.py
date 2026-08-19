"""
Practical 13: MQTT subscriber - part 2 of the pub/sub pair.

Subscribes to a topic and toggles an LED on GPIO17 whenever an ON/OFF
message arrives. Run this on the Raspberry Pi with the LED wired up.

Setup:
    pip install paho-mqtt RPi.GPIO --break-system-packages

Run:
    python3 13b_mqtt_subscriber.py
Then run 13a_mqtt_publisher.py (on this Pi or another machine pointed
at the same broker) and publish "on" / "off".
"""

import RPi.GPIO as GPIO
import paho.mqtt.client as mqtt

BROKER_HOST = "localhost"      # change to your broker's address/IP
BROKER_PORT = 1883
TOPIC = "home/led1/set"
LED_PIN = 17

GPIO.setmode(GPIO.BCM)
GPIO.setup(LED_PIN, GPIO.OUT)
GPIO.output(LED_PIN, GPIO.LOW)


def on_connect(client, userdata, flags, reason_code, properties):
    print(f"Connected to broker (reason code: {reason_code})")
    client.subscribe(TOPIC, qos=1)
    print(f"Subscribed to '{TOPIC}'")


def on_message(client, userdata, msg):
    payload = msg.payload.decode().strip().upper()
    print(f"Received: {payload}")
    if payload == "ON":
        GPIO.output(LED_PIN, GPIO.HIGH)
    elif payload == "OFF":
        GPIO.output(LED_PIN, GPIO.LOW)


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="pi-subscriber")
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER_HOST, BROKER_PORT, keepalive=60)

try:
    print("Listening for MQTT messages - press Ctrl+C to stop")
    client.loop_forever()
except KeyboardInterrupt:
    pass
finally:
    GPIO.cleanup()
