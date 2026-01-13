

smile = lambda a,b : a+b 
# lambda function contains logic addition sub mul

print(smile(5,6) )



nums=[1,2,3,4]
even=list(filter(lambda x: x%2==0, nums))
print(even)


data=[ (5,3),(4,1),(2,3)]
sorteddata=sorted(data,key=lambda x:x[0])
print("sorted",sorteddata)

