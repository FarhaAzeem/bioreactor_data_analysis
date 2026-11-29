import paho.mqtt.client as mqtt
import json

import config


# Store received measurements
temperature_data = []
ph_data = []
rpm_data = []
elapsed_time_data = []


# Map MQTT topics to data collections
SENSOR_TOPICS = {
    "bioreactor/sensors/temp": temperature_data,
    "bioreactor/sensors/ph": ph_data,
    "bioreactor/sensors/rpm": rpm_data,
    "bioreactor/sensors/elapsed_time": elapsed_time_data
}



def on_connect(client, userdata, flags, reason_code, properties):

    if reason_code == 0:
        print("Connected to Mosquitto broker")

        # Subscribe to all sensor topics with QoS 1
        client.subscribe(config.MQTT_TOPIC, qos=1)

        print(f"Subscribed to: {config.MQTT_TOPIC}")

    else:
        print(f"Connection failed: {reason_code}")



def on_message(client, userdata, msg):

    try:
        # Decode incoming JSON packet
        data = json.loads(msg.payload.decode("utf-8"))

        sensor_type = data["type"].lower()
        value = float(data["value"])
        timestamp = data["timestamp"]

        record = {
            "timestamp": timestamp,
            "value": value
        }

        # Categorise incoming data
        if sensor_type == "temperature":
            temperature_data.append(record)

        elif sensor_type == "ph":
            ph_data.append(record)

        elif sensor_type == "rpm":
            rpm_data.append(record)

        else:
            print(f"Unknown data type: {sensor_type}")
            return

        print(f"[{timestamp}] {sensor_type.upper()}: {value}")

    except (json.JSONDecodeError, KeyError, ValueError, TypeError) as error:
        print(f"Message processing error: {error}")


# Initialise MQTT client
client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2,
    client_id=config.MQTT_CLIENT_ID
)

# Configure authentication
if config.MQTT_USERNAME:
    client.username_pw_set(
        config.MQTT_USERNAME,
        config.MQTT_PASSWORD
    )

# Register callbacks
client.on_connect = on_connect
client.on_message = on_message

# Connect to broker
client.connect(
    config.MQTT_BROKER,
    config.MQTT_PORT,
    keepalive=60
)

print("Listening for MQTT messages...")

try:
    client.loop_forever()

except KeyboardInterrupt:
    print("\nStopping MQTT receiver...")
    client.disconnect()

    print("Temperature records:", len(temperature_data))
    print("pH records:", len(ph_data))
    print("RPM records:", len(rpm_data))
