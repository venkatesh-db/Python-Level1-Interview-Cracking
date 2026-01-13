

def f(x):
    x.append(100)

lst = [1, 2]
f(lst)
print(lst)

def f(x):
    x = x + [100]
    print("f",x)

lst = [1, 2]
f(lst)
print(lst)


t = ([1, 2], 3)
t[0].append(4)
print(t)


s = "hello"
#s[0] = "H"


def f(x=[]):
    x.append(1)
    return x

print(f())
print(f())
print(f())
