SUNBEAM IoT Assignment Solutions

Setup (Ubuntu):
  sudo systemctl start mysql mosquitto
  pip3 install -r requirements.txt
Both projects assume MySQL root password is root. Edit Python files if different.

1. Smart Home Monitoring
  cd smart_home
  mysql -u root -p < database.sql
  Terminal 1: python3 subscriber.py
  Terminal 2: python3 publisher.py
  Terminal 3: mysql -u root -p
    use smart_home;
    select * from sensor_data;
Publisher simulates LDR raw intensity and LM35 temperature in Celsius.

2. Fitness Tracker
  cd fitness_tracker
  mysql -u root -p < database.sql
  Terminal 1: mosquitto_sub -h localhost -t health/status -v
  Terminal 2: python3 server.py
  Open these URLs in browser (use the actual user id if not 1):
  http://localhost:5000/add?name=Anu&age=22&city=Pune&steps=10000&pulse=75&spo2=98&temperature=98.6
  http://localhost:5000/all
  http://localhost:5000/info?id=1
  http://localhost:5000/update?id=1&city=Mumbai
  http://localhost:5000/steps
  Test failure: http://localhost:5000/info?id=99999
Health reference values from assignment: steps about 10000/day, pulse 60-100 bpm, SpO2 95-99%, temperature 97.6-99.6 F. Abnormal readings are stored too.
GET for add/update is provided for classroom browser testing; POST is preferred for real applications. /steps returns all users tied for maximum steps.
