
def my_decorator(func):

    def wrapper():
        print("before")
        func() # saysmile
        print("after")
    
    return wrapper

# what is decorator - two times function call
@my_decorator # function call1- my_decorator(saysmile)
#               function call2-  @wrapper() 
def saysmile():
    print("my smiles")


saysmile() # function call 