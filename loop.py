#sum of all the no.s less than entered no by user
num = int(input("enter a number:"))
sum=0
for i in range (0,num):
    sum=sum+i
print("sum:", sum)

a="hiiii"

print(a.upper())

#tables

for i in range(11):
    print('5 x',i,"=",5*i)
    
#break statement
for i in range(1,10):
    if i==7:
        break
    print(i*i)
    
#continue statement 
for i in range(1,16):
    if i == 12:
        print("division for 12 is skipped")
        continue
    print(i/2)
#pass
for i in range(1,16):
    pass

#while loop

x=0
while x<16:
    print(x)
    x=x+1