

names = ["Alice", "Bob", "Charlie"]
scores = [85, 90, 95]
result = [(name, score) for name, score in zip(names, scores)]
# list is appended with tuple data 
print(result)
# [('Alice', 85), ('Bob', 90), ('Charlie', 95)]


keys = ["a", "b", "c"]
values = [1, 2, 3]
d = {k: v for k, v in zip(keys, values)}
print(d)



nums = [10, 15, 20, 25, 30]
result = list(filter(lambda x: x % 10 == 0, nums))
# Filter numbers divisible by 10  value appending to list 
print(result)



nums = [1, 2, 3, 4]
result = list(map(lambda x: x * 2, nums))
# [2, 4, 6, 8]
print(result)



from functools import reduce
nums = [1, 2, 3, 4]
product = reduce(lambda a, b: a * b, nums)
print(product)



logs = ["OK", "FAIL", "OK"]
errors = [i for i, log in enumerate(logs) if log != "OK"]
# [1]
print(errors)


users = [
    {"name": "A", "age": 30},
    {"name": "B", "age": 22},
]


sorted_users = sorted(users, key=lambda u: u["age"])
print(sorted_users)
# [{'name': 'B', 'age': 22}, {'name': 'A',

from itertools import chain

a = [1, 2]
b = [3, 4]

print(list(chain(a, b)))
# [1, 2, 3, 4]

flags = [True, True, False]

print(any(flags))   # True
print(all(flags))   # False