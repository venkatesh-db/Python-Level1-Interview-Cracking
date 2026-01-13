
'''
f = open("data.txt", "w+")
f.write("HELLO")
f.seek(0)
print(f.read())
f.close()


f = open("data.txt")
for line in f:
    break

print(f.read())
f.close()

'''

f = open("data.txt")
print("data",f.readline())
print("empty",f.read())
f.close()


f = open("data.txt")
for _ in f:
    pass

print(f.tell())
f.close()

