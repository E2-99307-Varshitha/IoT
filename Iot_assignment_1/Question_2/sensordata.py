from create1 import create_sensor
from delete1 import delete_sensor
from retrieve1 import get_sensor
from retrieve1 import get_sensort
from retrieve1 import get_sensorl
from update1 import update_sensor



def insert():
    senid = int(input("Enter Sensor ID :"))
    moist = float(input("Enter Moisture Value :" ))
    room = input("Enter the Room Number :")
    create_sensor(senid,moist,room)

def delete():
    senid = int(input("Enter Sensor ID :"))
    delete_sensor(senid)

def update():
    senid = int(input("Enter Sensor ID :"))
    moist = float(input("Enter Moisture Value :"))
    update_sensor(senid,moist)


def retrieve():
    slist = get_sensor()

    if len(slist) == 0:
        print("Empty Data")

    else:
        for s in slist:
            print(f"| {s[0]} | {s[1]} | {s[2]} | {s[3]} |")

def retrievet():
    threshold = int(input("Enter the Threshold Value : "))
    slist = get_sensort(threshold)

    if len(slist) == 0:
        print("Empty Data")

    else:
        for s in slist:
            print(f"| {s[0]} | {s[1]} | {s[2]} | {s[3]} |")


def retrievel():
    location = input("Enter a Location : ")
    slist = get_sensorl(location)

    if len(slist) == 0:
        print("Empty Data")

    else:
        for s in slist:
            print(f"| {s[0]} | {s[1]} | {s[2]} | {s[3]} |")


m = 0 
while(m<7):
    print("")
    print("Moisture Sensor ---->>>>")
    print("1 . Insert sensor Data")
    print("2 . Delete sensor Data")
    print("3 . Update sensor Data")
    print("4 . Prints sensor Data")
    print("5 . Prints Data where moisture < Threshold")
    print("6 . Prints Data of certain location")
    print("7 . Exit")
    m = int(input("Enter a function : "))
    match m:
        case 1 : insert()
        case 2 : delete()
        case 3 : update()
        case 4 : retrieve()
        case 5 : retrievet()
        case 6 : retrievel()
        case 7 : print("Have a Nice Day . ")

        case _ : print("Some thing is WRONG , Check Your Input")