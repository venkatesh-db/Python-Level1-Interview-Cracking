'''
import gc

class A:
    def __init__(self):
        self.b = self

def leak():
    a = A()

leak()

print(gc.collect())
print("Unreachable objects:", gc.garbage)

'''

import gc

gc.set_debug(gc.DEBUG_SAVEALL)

class A:
    def __init__(self):
        self.b = self # variables in object point to same class 
    def __del__(self):
        print("finalizer")

def leak():
    a = A() # object with cyclic reference

leak()
gc.collect()

print(gc.garbage)
