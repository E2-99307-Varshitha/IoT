age = int(input("Enter your age : "))

if age < 0:
    print("Invalid age")
elif age >= 18:
    print("You are eligible for voting")
else:
    print(f"You are not eligible for voting. Wait for {18 - age} more year(s)")
