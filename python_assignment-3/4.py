lst = ['a', 'b', 'c', 'd', 'e']
i = lst.index('b')
lst[i:i + 1] = [1, 2, 3]
print(lst)
