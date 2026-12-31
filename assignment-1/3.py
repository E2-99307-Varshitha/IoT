number = int(input("Enter a 4 digit number : "))

if number < 1000 or number > 9999:
    print("Please enter a valid 4 digit number")
else:
    d1 = number // 1000
    d2 = (number // 100) % 10
    d3 = (number // 10) % 10
    d4 = number % 10

    print(f"a. Face values : {d1} {d2} {d3} {d4}")

    print(f"b. Place values : {number} = {d1 * 1000} + {d2 * 100} + {d3 * 10} + {d4}")

    reverse = d4 * 1000 + d3 * 100 + d2 * 10 + d1
    print(f"c. Reverse number : {reverse}")
