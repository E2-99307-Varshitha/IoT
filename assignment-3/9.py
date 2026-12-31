qty = int(input("Enter quantity: "))
total = qty * 5
if qty > 50:
    total -= total * 0.15
elif qty > 30:
    total -= total * 0.10
print(f"Total price = Rs {total}")
