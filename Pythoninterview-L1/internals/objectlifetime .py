
def data():
    lists=[1,2,3]
    print("inside function:",lists)

    #Function running lists reference count = 1
    #Function ends reference count → 0

data()


# gc collect 
import gc 
collected=gc.collect() # Manually trigger garbage collection
print("Garbage collector: collected %d objects." % (collected))
    