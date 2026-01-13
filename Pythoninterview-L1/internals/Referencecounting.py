

import sys 

empty=[]
print(sys.getrefcount(empty))  # Output: 2

empty1 = empty
print(sys.getrefcount(empty))  # Output: 3