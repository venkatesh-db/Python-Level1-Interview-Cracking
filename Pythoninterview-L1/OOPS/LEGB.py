

x = 10

def f():
    global x
    print(x)
    x = 20

f()
print(x)


def outer():
    x = 10
    def inner():
        nonlocal x
        x = 20
    inner()
    print(x)

outer()

funcs = []

for i in range(3):
    funcs.append(lambda i=i: i)

print([f() for f in funcs])



x = 5

def f():
    def g():
        print(x)
    x = 10
    g()

f()
