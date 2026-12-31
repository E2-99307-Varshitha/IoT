nums = [int(x) for x in input("Enter numbers separated by space: ").split()]
largest = nums[0]
for n in nums:
    if n > largest:
        largest = n
print(f"Largest number = {largest}")
