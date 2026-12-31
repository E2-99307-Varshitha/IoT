m1 = float(input("Enter marks of subject 1 : "))
m2 = float(input("Enter marks of subject 2 : "))
m3 = float(input("Enter marks of subject 3 : "))

if not all(0 <= m <= 100 for m in (m1, m2, m3)):
    print("Marks must be between 0 and 100")
else:
    average = (m1 + m2 + m3) / 3

    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    elif average >= 60:
        grade = "D"
    else:
        grade = "F"

    print(f"Average = {average:.2f}")
    print(f"Grade = {grade}")
