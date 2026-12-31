def celsius_to_fahrenheit(celsius):
    return (celsius * 1.8) + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) / 1.8


print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")
choice = int(input("Enter your choice (1/2) : "))

if choice == 1:
    c = float(input("Enter temperature in Celsius : "))
    print(f"{c} C = {celsius_to_fahrenheit(c):.2f} F")
elif choice == 2:
    f = float(input("Enter temperature in Fahrenheit : "))
    print(f"{f} F = {fahrenheit_to_celsius(f):.2f} C")
else:
    print("Invalid choice")
