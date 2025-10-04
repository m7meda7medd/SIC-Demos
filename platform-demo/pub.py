import time, json, random
import paho.mqtt.client as paho
from paho import mqtt

TOKEN  = "9OpwWpMaaHODSxwByUot"

BROKER = "mqtt.eu.thingsboard.cloud"
PORT   = 1883
QOS    = 2
TELEM = "esp/telemetry"


client = paho.Client(client_id="id", userdata=None, protocol=paho.MQTTv5)

# set user credentials
client.username_pw_set(TOKEN)

# connect to HiveMQ Cloud 
client.connect(BROKER, 1883, keepalive=60)

client.loop_start()

try:
    while True:
        
        temp_payload = {"temp": round(random.uniform(21.0,27.0), 2)}
        humedity = {"humid": round(random.uniform(21.0,27.0), 2)}
        
        client.publish(TELEM, json.dumps(temp_payload), qos=1)
        client.publish(TELEM, json.dumps(humedity), qos=1)
        print("sent:", temp_payload)
        time.sleep(1)
except KeyboardInterrupt:
    pass
finally:
    client.loop_stop(); client.disconnect()