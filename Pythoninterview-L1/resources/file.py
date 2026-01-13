
file =open("data.txt","w") # create file and write
file.write("hello smiles")
file.close()


file=open("data.txt","r") # r - create file to read it
content=file.read()
print(content)


import json 

with open("data.json","r") as file:
    data=json.load(file)
    
print(data)
print(data["name"])
print(data["skill"])