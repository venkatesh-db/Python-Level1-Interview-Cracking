

from collections import deque

d=deque()
d.append(1)
d.append(2)
d.appendleft(0)
d.appendleft(5)

print(d)  # Output: deque([5, 0, 1, 2])
