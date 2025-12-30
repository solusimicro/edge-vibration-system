import json
import paho.mqtt.publish as publish
from config.assets import MQTT_BROKER, MQTT_PORT

def send(topic, payload):
    publish.single(topic, json.dumps(payload),
                   hostname=MQTT_BROKER,
                   port=MQTT_PORT,
                   qos=1)
