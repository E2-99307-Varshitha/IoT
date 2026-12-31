
# using Flask
from flask import Flask, request
from database import execute_query, execute_select_query

# create a Flask server
svr = Flask(__name__)

@svr.get('/')
def homepage():
    return "Smart Home Monitoring System"

# update sensor data
@svr.post('/update')
def update_data():
    light = request.form.get('light_status')
    fan = request.form.get('fan_status')
    temp = request.form.get('temperature')

    query = """INSERT INTO smart_home
    (light_status, fan_status, temperature)
    VALUES (%s, %s, %s);"""

    execute_query(query, (light, fan, temp))
    return "Smart home data updated successfully !!!"

# display current status
@svr.get('/status')
def get_status():
    query = """SELECT * FROM smart_home
    ORDER BY id DESC LIMIT 1;"""

    data = execute_select_query(query)

    if len(data) == 0:
        return "No sensor data available"

    light = "ON" if data[0][1] == 1 else "OFF"
    fan = "ON" if data[0][2] == 1 else "OFF"
    temp = data[0][3]

    return f"""
    Light Status : {light}
    Fan Status : {fan}
    Current Temperature : {temp}
    """

# display moisture below threshold
@svr.get('/moisture')
def get_moisture():
    value = request.args.get('value')

    query = """SELECT * FROM moisture_readings
    WHERE moisture_level < %s;"""

    data = execute_select_query(query, (value,))
    return f"Moisture readings below threshold : {data}"

# run server continuously
if __name__ == '__main__':
    svr.run(debug=True)
