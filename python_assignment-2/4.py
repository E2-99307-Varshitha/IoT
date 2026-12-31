def calculate_salary():
    basic = 40000
    hra = 0.20 * basic
    da = 0.10 * basic

    gross = basic + hra + da

    if gross > 50000:
        bonus = 0.05 * gross
    else:
        bonus = 0.02 * gross

    final_salary = gross + bonus

    print("Basic Salary: ₹", basic)
    print("Gross Salary: ₹", gross)
    print("Bonus: ₹", bonus)
    print("Final Salary: ₹", final_salary)


calculate_salary()
