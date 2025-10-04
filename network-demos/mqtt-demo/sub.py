import time
import paho.mqtt.client as paho
from paho import mqtt

TOPIC = "#"
BROKER = "4adb478340794ea38776012ba44e2298.s1.eu.hivemq.cloud"
PORT = 8883
USERNAME = "Server123"
PASSWORD = "Server123"

# setting callbacks for different events 
def on_connect(client, userdata, flags, rc, properties=None):
    print("CONNACK received with code %s." % rc)

# with this callback you can see if your publish was successful
def on_publish(client, userdata, mid, properties=None):
    print("mid: " + str(mid))

# print which topic was subscribed to
def on_subscribe(client, userdata, mid, granted_qos, properties=None):
    print("Subscribed: " + str(mid) + " " + str(granted_qos))

def on_message(client, userdata, msg):
    print(msg.topic + " " + str(msg.qos) + " " + str(msg.payload))


client = paho.Client(client_id="sub-1", userdata=None, protocol=paho.MQTTv5)
client.on_connect = on_connect

# enable TLS for secure connection
client.tls_set(tls_version=mqtt.client.ssl.PROTOCOL_TLS)
# set user credentials
client.username_pw_set(USERNAME, PASSWORD)
# connect to HiveMQ Cloud 
client.connect(BROKER, 8883)

client.on_subscribe = on_subscribe
client.on_message = on_message
client.on_publish = on_publish

client.subscribe(TOPIC, qos=1)


# you can also use loop_start and loop_stop
client.loop_forever()