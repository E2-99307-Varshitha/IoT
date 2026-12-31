# using mysql connector
import mysql.connector

def get_sensor():
    # create a connection with mysql server
    connection = mysql.connector.connect(
        host = '127.0.0.1',
        port = 3306,
        username = 'root',
        password = 'root',
        database = 'smartagro'
    )

    # create a query
    query = "select * from sensors;"

    # create a cursor to execute the query
    cursor = connection.cursor()

    # execute the query
    cursor.execute(query)

    # fetch all data from the cursor
    data = cursor.fetchall()        # list of tuples

    # close the cursor
    cursor.close()

    # close the connection
    connection.close()

    # return list of students
    return data



def get_sensort(thr):
    # create a connection with mysql server
    connection = mysql.connector.connect(
        host = '127.0.0.1',
        port = 3306,
        username = 'root',
        password = 'root',
        database = 'smartagro'
    )

    # create a query
    query = f"select * from sensors where moisturelevel<{thr};"

    # create a cursor to execute the query
    cursor = connection.cursor()

    # execute the query
    cursor.execute(query)

    # fetch all data from the cursor
    data = cursor.fetchall()        # list of tuples

    # close the cursor
    cursor.close()

    # close the connection
    connection.close()

    # return list of students
    return data


def get_sensorl(loc):
    # create a connection with mysql server
    connection = mysql.connector.connect(
        host = '127.0.0.1',
        port = 3306,
        username = 'root',
        password = 'root',
        database = 'smartagro'
    )

    # create a query
    query = f"select * from sensors where location = '{loc}';"

    # create a cursor to execute the query
    cursor = connection.cursor()

    # execute the query
    cursor.execute(query)

    # fetch all data from the cursor
    data = cursor.fetchall()        # list of tuples

    # close the cursor
    cursor.close()

    # close the connection
    connection.close()

    # return list of students
    return data