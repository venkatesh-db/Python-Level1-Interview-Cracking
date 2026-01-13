

nums = [1,2,3,4,5]

sqs = [ x*x for x in nums ]
# multiplication value is appended to new list - list compreshion 

print(sqs)  # Output: [1, 4, 9, 16, 25]


even = [x for x in nums if x%2==0]
print(even)

unique = [ x for i ,x in enumerate(nums) if x not in nums[:i] ]
print(unique)