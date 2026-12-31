
# using Flask
from flask import Flask, request
from database import execute_query, execute_select_query

# create a Flask server
svr = Flask(__name__)

@svr.get('/')
def homepage():
    return "IoT Sensor Readings Application"

# add sensor reading
@svr.post('/add')
def add_reading():
    temp = request.form.get('temperature')
    hum = request.form.get('humidity')

    query = """INSERT INTO sensor_readings
    (temperature, humidity) VALUES (%s, %s);"""

    execute_query(query, (temp, hum))
    return "Sensor reading added successfully !!!"

# display all readings
@svr.get('/read')
def get_readings():
    query = "SELECT * FROM sensor_readings;"
    data = execute_select_query(query)
    return f"Sensor readings : {data}"

# update reading
@svr.put('/update')
def update_reading():
    rid = request.form.get('id')
    temp = request.form.get('temperature')
    hum = request.form.get('humidity')

    query = """UPDATE sensor_readings
    SET temperature=%s, humidity=%s WHERE id=%s;"""

    execute_query(query, (temp, hum, rid))
    return "Sensor reading updated successfully !!!"

# delete reading
@svr.delete('/delete')
def delete_reading():
    rid = request.form.get('id')

    query = "DELETE FROM sensor_readings WHERE id=%s;"
    execute_query(query, (rid,))
    return "Sensor reading deleted successfully !!!"

# threshold service
@svr.get('/threshold')
def get_threshold():
    value = request.args.get('value')

    query = """SELECT * FROM sensor_readings
    WHERE temperature < %s;"""

    data = execute_select_query(query, (value,))
    return f"Records below threshold : {data}"

# run server continuously
if __name__ == '__main__':
    svr.run(debug=True)
