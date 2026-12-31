import paho.mqtt.client as mqtt
import random
import time

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.connect('localhost', 1883)
client.loop_start()
try:
    while True:
        intensity = random.randint(0, 1023)
        temperature = round(random.uniform(20, 40), 2)
        client.publish('sensor/ldr', str(intensity), qos=1)
        client.publish('sensor/lm35', str(temperature), qos=1)
        print(intensity, temperature)
        time.sleep(5)
finally:
    client.loop_stop()
    client.disconnect()
