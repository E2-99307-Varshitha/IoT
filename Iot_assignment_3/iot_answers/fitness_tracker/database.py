import mysql.connector

def execute(query, values=(), read=False):
    connection = mysql.connector.connect(host='127.0.0.1', user='root', password='root', database='fitness_tracker')
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(query, values)
        if read:
            result = cursor.fetchall()
        else:
            connection.commit()
            result = cursor.rowcount
        cursor.close()
        return result
    finally:
        connection.close()
