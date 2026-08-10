a=input("enter your name:")
print(a)
print(type(a))

#as default every input in python is taken as string 
a=input("enter a number:")
print(a)
print(type(a))

a=int(input("enter:"))
print(a)
print(type(a))

b=list()

for i in range(5):
    a=input("enter list element:")
    b.append(a)
print(b)
print(type(b))

d=float(input("enter real part number:"))
e=float(input("enter imaginary part number:"))
f=complex(d,e)



print(f)

r=complex(2,3)  # complex(real,img)
print(r)