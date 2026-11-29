# stores details e.g. device names, broker addresses, topics,username and pw

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# MQTT configuration
MQTT_BROKER = os.getenv("MQTT_BROKER")
MQTT_PORT = int(os.getenv("MQTT_PORT", 1883))
MQTT_USERNAME = os.getenv("MQTT_USERNAME")
MQTT_PASSWORD = os.getenv("MQTT_PASSWORD")
MQTT_CLIENT_ID = os.getenv("MQTT_CLIENT_ID")

MQTT_TOPIC = os.getenv(
    "MQTT_TOPIC",
    "bioreactor/sensors/#"
)
# Validate configuration
if not MQTT_BROKER:
    raise ValueError("MQTT_BROKER address is not configured")
