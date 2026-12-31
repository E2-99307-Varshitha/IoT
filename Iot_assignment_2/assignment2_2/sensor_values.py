
# using Flask
from flask import Flask, request
from database import execute_query, execute_select_query

# create a Flask server
svr = Flask(__name__)

@svr.get('/')
def homepage():
    return "IoT Moisture Sensor Application"

# add moisture reading
@svr.post('/addsensor')
def add_sensor():
    sid = request.form.get('sensor_id')
    moisture = request.form.get('moisture_level')

    query = """INSERT INTO moisture_readings
    (sensor_id, moisture_level)
    VALUES (%s, %s);"""

    execute_query(query, (sid, moisture))
    return "Sensor data added successfully !!!"

# display all sensors
@svr.get('/sensors')
def get_sensors():
    query = "SELECT * FROM moisture_readings;"
    sensors = execute_select_query(query)
    return f"List of sensors : {sensors}"

# update moisture
@svr.put('/updatesensor')
def update_sensor():
    sid = request.form.get('sensor_id')
    moisture = request.form.get('moisture_level')

    query = """UPDATE moisture_readings
    SET moisture_level=%s WHERE sensor_id=%s;"""

    execute_query(query, (moisture, sid))
    return "Sensor data updated successfully !!!"

# delete sensor
@svr.delete('/deletesensor')
def delete_sensor():
    sid = request.form.get('sensor_id')

    query = """DELETE FROM moisture_readings
    WHERE sensor_id=%s;"""

    execute_query(query, (sid,))
    return "Sensor deleted successfully !!!"

# run server continuously
if __name__ == '__main__':
    svr.run(debug=True)
