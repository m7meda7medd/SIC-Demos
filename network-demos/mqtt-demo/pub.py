import time, json, random
import paho.mqtt.client as paho
from paho import mqtt

BROKER = "4adb478340794ea38776012ba44e2298.s1.eu.hivemq.cloud"
PORT = 8883
USERNAME = "Server123"
PASSWORD = "Server123"

TEMP_TOPIC = "sensors/room1/temp"
HUMEDITY_TOPIC = "sensors/room1/humidity"

client = paho.Client(client_id="ayid", userdata=None, protocol=paho.MQTTv5)

# enable TLS for secure connection 
client.tls_set(tls_version=None)

# set user credentials
client.username_pw_set(USERNAME, PASSWORD)

# connect to HiveMQ Cloud 
client.connect(BROKER, 8883)

client.loop_start()

try:
    while True:
        
        temp_payload = {"temp": round(random.uniform(21.0,27.0), 2)}
        humedity_payload = {"humidity":round(random.uniform(30.0, 50.0), 2)}
        
        client.publish(TEMP_TOPIC, json.dumps(temp_payload), qos=1)
        client.publish(HUMEDITY_TOPIC, json.dumps(humedity_payload), qos=1)
        print("sent:", temp_payload, humedity_payload)
        time.sleep(2)
except KeyboardInterrupt:
    pass
finally:
    client.loop_stop(); client.disconnect()