
def add(*args):
    total=0
    for i in args:
        total+=i
    return total


print(add(2,4,5)) # function call with many values


def ak47(**kwargs):
    for key,value in kwargs.items():
        print("key",key,value)

ak47(name="venkat",smile=47)