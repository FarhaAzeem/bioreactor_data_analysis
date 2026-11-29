# calculating indiv. stat value and also calling function that return stats as results e.g. anomal detection
import mqtt_client


# getting the values from mqtt_client

def get_values(sensor_type):
    # returns the most recent readings for the respective sensor type

    readings = mqtt_client.get_readings(sensor_type)

    values = []
    for reading in readings:
        values.append(reading["value"])

    return values
