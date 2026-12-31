def check_voter(name, age):
    is_eligible = lambda a: a >= 18
    result = is_eligible(age)
    if result:
        print(f"{name} (age {age}) is eligible to vote.")
    else:
        print(f"{name} (age {age}) is not eligible to vote.")
    return result


check_voter("Ram", 30)
check_voter("Sita", 17)
check_voter("Amit", 18)
