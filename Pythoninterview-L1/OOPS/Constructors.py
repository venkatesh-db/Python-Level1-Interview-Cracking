
class Guidovanrassum:

   def __init__(self):

    # decalare variables 
    print("init method")
    self.happines = "smiling"
    self.joy      = "family"

   def __del__(self):
     
     # del variables
     print("del method")
     del self.happines
     del self.joy

    
declare=Guidovanrassum() # declare object invokes init
del declare              # del invokes del method