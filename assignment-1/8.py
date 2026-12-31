calls = int(input("Enter number of calls : "))

if calls < 0:
    print("Invalid number of calls")
else:
    bill = 200

    if calls > 100:
        bill += min(calls - 100, 50) * 0.60

    if calls > 150:
        bill += min(calls - 150, 50) * 0.50

    if calls > 200:
        bill += (calls - 200) * 0.40

    print(f"Number of calls = {calls}")
    print(f"Monthly telephone bill = Rs. {bill:.2f}")
