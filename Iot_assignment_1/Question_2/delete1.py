# using mysql connector
import mysql.connector

def delete_sensor(sensorID):
    # get connection with mysql server
    connection = mysql.connector.connect(
        host = '127.0.0.1',
        port = 3306,
        username = 'root',
        password = 'root',
        database = 'smartagro'
    )

    # create or form a query
    query = f"delete from sensors  \
            where sensorID = {sensorID} \
        ;"

    # create a cursor to execute the query
    cursor = connection.cursor()

    # execute query using above cursor
    cursor.execute(query)

    # commit your changes to database server
    connection.commit()

    # close the cursor
    cursor.close()

    # close the connection
    connection.close()

    print("sensor is deleted successfully !!!")