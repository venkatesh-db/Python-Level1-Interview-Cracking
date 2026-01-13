
import sys 

empty=[]
print(sys.getrefcount(empty))  # Output: 2

empty1 = empty
print(sys.getrefcount(empty))  # Output: 3

del empty1
print(sys.getrefcount(empty))  # Output: 2

import gc 
gc.disable()  # Disable automatic garbage collection
gc.enable()  # Re-enable automatic garbage collection
collected=gc.collect()  # Manually trigger garbage collection
print("Garbage collector: collected %d objects." % (collected))

import gc 
print( gc.get_stats() )  # Get garbage collector statistics
