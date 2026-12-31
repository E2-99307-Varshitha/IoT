def filter_long_words(words, length):
    return [w for w in words if len(w) > length]


words = ["apple", "fig", "banana", "kiwi", "cherry"]
print(filter_long_words(words, 4))
