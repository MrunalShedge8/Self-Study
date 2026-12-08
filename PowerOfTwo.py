def isPowerOfTwo(n):
    if n>0 and (n &(n-1)==0):
        return True
    else:
        return False   

print(isPowerOfTwo(2))    
print(isPowerOfTwo(0))        
         