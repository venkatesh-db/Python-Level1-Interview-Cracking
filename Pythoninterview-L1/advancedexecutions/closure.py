

def outer(msg):
    print("outer")
    def inner():
        print("inner",msg)
    return inner

inns=outer("smiles") # firt time function call 
inns() # second time function call 