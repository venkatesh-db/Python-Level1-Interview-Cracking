

from collections import defaultdict

d= defaultdict(int)
d['a'] += 1
d['b'] += 2

print(d)  # Output: defaultdict(<class 'int'>, {'a': 1, 'b': 2})


d1=defaultdict(list)
d1['fruits'].append('apple')
d1['fruits'].append('banana')

print(d1)  # Output: defaultdict(<class 'list'>, {'fruits': ['apple', 'banana']})