import mysql.connector
import paho.mqtt.client as mqtt

def on_connect(client, userdata, flags, reason_code, properties):
    if reason_code == 0:
        client.subscribe([('sensor/ldr', 1), ('sensor/lm35', 1)])

def on_message(client, userdata, msg):
    try:
        value = float(msg.payload.decode())
        sensor = msg.topic.split('/')[-1]
        connection = mysql.connector.connect(host='127.0.0.1', user='root', password='root', database='smart_home')
        try:
            cursor = connection.cursor()
            cursor.execute('insert into sensor_data(sensor, value) values (%s, %s)', (sensor, value))
            connection.commit()
            cursor.close()
            print(sensor, value, 'saved')
        finally:
            connection.close()
    except (ValueError, mysql.connector.Error) as error:
        print(error)

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_connect = on_connect
client.on_message = on_message
client.connect('localhost', 1883)
client.loop_forever()
