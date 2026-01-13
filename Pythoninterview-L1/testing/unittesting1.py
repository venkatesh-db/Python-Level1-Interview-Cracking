
def add(a,b):
    return a+b 

print( add(2,3))
print(add(-1,1))

# unit testing adding assert to code executions 
#assert add(2,3) == 6 

import unittest

class testcalculator(unittest.TestCase):

    def test_add(self):
        # this is adding asset for execution add function 
        self.assertEqual(add(2,3),6)


if __name__ == "__main__":
    unittest.main() #code execute methods with name test_add