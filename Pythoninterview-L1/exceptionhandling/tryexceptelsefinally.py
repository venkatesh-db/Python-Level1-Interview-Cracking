
try:
    x = int("10")
except ValueError:
    print("error")
else:
    print("success")
finally:
    print("done")


for i in range(3):
    try:
        if i == 1:
            raise ValueError
        print(i)
    except ValueError:
        print("E")
        continue
    finally:
        print("F")


print("after finally")
    