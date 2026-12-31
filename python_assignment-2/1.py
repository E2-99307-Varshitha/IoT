def show_details(name, age, city):
    city = city.upper()
    print("Name:", name)
    print("Age:", age)
    print("City:", city)

    if age < 18:
        print("Minor")
    elif age <= 59:
        print("Adult")
    else:
        print("Senior Citizen")


show_details("Rahul", 25, "pune")
