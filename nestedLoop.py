for i in range(2):
    for j in range(4):
        print("Hello")    # BY DEFAULT IT SAYS  \n 
    print()   
    
    
for i in range(2):          
    for j in range(4):     
        print("hello", end=" ")  #c  so we use 'end' to stay in the same line  
    print()                 
    
for i in range(6):
    for j in range(i):
        print("*",end=" ")
    print()
    

i=6
while i>=1:                          
    j=1
    while j<=i:
        print("*",end=" ")
        j+=1
    print()
    i-=1
    
n = 5  # number of rows

for i in range(1, n + 1):
    spaces = n - i
    stars = 2 * i - 1
    print(" " * spaces + "*" * stars)
    
for i in range(1,7):
    for j in range(1,7):
        print("(",i,",",j,") ",end="")

    print()        
    