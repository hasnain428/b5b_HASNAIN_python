from functools import reduce

numbers = [3, 7, 2, 9, 4]
largest = reduce(lambda a, b: a if a > b else b, numbers)
print(largest)