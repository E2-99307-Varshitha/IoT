from flask import Flask, request, jsonify
from database import execute
from paho.mqtt import publish
import mysql.connector

app = Flask(__name__)

def respond(method, success, data, code=200):
    status = 'success' if success else 'failure'
    try:
        publish.single('health/status', f'{method}: {status}', hostname='localhost', qos=1)
    except Exception as error:
        print('MQTT publish failed:', error)
    return jsonify({'status': status, 'data': data}), code

def handle(method, action):
    try:
        data = action()
        if data is None:
            return respond(method, False, 'User not found', 404)
        return respond(method, True, data)
    except (ValueError, TypeError, KeyError) as error:
        return respond(method, False, str(error), 400)
    except mysql.connector.Error as error:
        print(error)
        return respond(method, False, 'Database error', 500)

def add_user():
    d = request.get_json(silent=True) or request.values
    values = (d['name'], int(d['age']), d['city'], int(d['steps']), int(d['pulse']), float(d['spo2']), float(d['temperature']))
    if values[1] < 0 or values[3] < 0 or values[4] < 0 or not 0 <= values[5] <= 100:
        raise ValueError('Invalid health or age value')
    execute('insert into users(name, age, city, steps, pulse, spo2, temperature) values (%s,%s,%s,%s,%s,%s,%s)', values)
    return 'User added'

@app.route('/add', methods=['GET', 'POST'])
def add():
    return handle('add', add_user)

@app.route('/all')
def all_users():
    return handle('all', lambda: execute('select * from users', read=True))

@app.route('/info')
def info():
    return handle('info', lambda: execute('select * from users where id=%s', (int(request.args.get('id', '')),), read=True) or None)

def update_city():
    d = request.get_json(silent=True) or request.values
    uid = int(d['id'])
    if not execute('select id from users where id=%s', (uid,), read=True):
        return None
    execute('update users set city=%s where id=%s', (d['city'], uid))
    return 'City updated'

@app.route('/update', methods=['GET', 'POST', 'PUT'])
def update():
    return handle('update', update_city)

@app.route('/steps')
def steps():
    return handle('steps', lambda: execute('select * from users where steps=(select max(steps) from users)', read=True) or None)

if __name__ == '__main__':
    app.run(port=5000)
