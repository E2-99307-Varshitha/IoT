
# using mysql connector
import mysql.connector

def get_connection():
    connection = mysql.connector.connect(
        host='127.0.0.1',
        port=3306,
        user='root',
        password='root',
        database="iotaug26"
    )
    return connection

def execute_query(query, values=None):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(query, values or ())
    conn.commit()
    cur.close()
    conn.close()

def execute_select_query(query, values=None):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(query, values or ())
    data = cur.fetchall()
    cur.close()
    conn.close()
    return data
