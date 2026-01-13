

def count(n):
    
     if n ==1 :
            return 1
        
     print("Start counting up to", n)
    
     yield 1  # stop here for first function 
     
     print("Before yield1 call with n =", n)
    
     yield 2 # stop here for second function
     
     print("after yield2")  # steop here for third function throw error
     

obj=count(3)
next(obj)  # first call
next(obj)  # second call
next(obj)  # third call
