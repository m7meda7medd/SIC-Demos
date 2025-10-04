# hvac_device.py
import json, time, threading
import paho.mqtt.client as mqtt

TOKEN  = "42iw805e80nwzka5wscd"

BROKER = "127.0.0.1"
USER = "user"
PASS = "12345"
PORT   = 1883
QOS    = 2
PERIOD = 1  # seconds

temperature = {
    "temperature": 22.0
}

TOP_TEL     = "v1/devices/me/telemetry"

cli = mqtt.Client(client_id="id", userdata=None, protocol=mqtt.MQTTv311)
cli.username_pw_set(USER, PASS)


def on_connect(c, u, f, rc, p=None):
    print("connected rc=", rc)

def telem_loop():
    while True:
        # you can read real sensors here; we just send current state
        cli.publish(TOP_TEL, json.dumps(temperature), qos=QOS)
        print("sent", temperature)
        time.sleep(PERIOD)

cli.on_connect = on_connect

cli.connect(BROKER, PORT, keepalive=60)
cli.loop_start()
try:
    telem_loop()
except KeyboardInterrupt:
    pass
finally:
    cli.loop_stop(); cli.disconnect()
