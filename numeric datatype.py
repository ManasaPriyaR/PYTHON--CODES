print("Hello World!")

#data types
'''python numeric data types are 
int
float
complex'''
x=5
print(x)
print(type(x))
type(2)
x=1.2
x=2.4
print(x) #float
print(type(5.6)) 
x=-3.44444444444444444444444444444444444444
print(type(x))
x=3+5j
print(type(x))
x=3+2j
print(type(x))

#we can import modules such as double and fraction 

from decimal import Decimal
#why decimal?
#to be precise about decimals || decimal---------->1.2 float--------->1.20000000000000b uses binary floating point
x = Decimal('1.5')
print(x)
print(type(x))
y=float(x)
print(y)
print(type(y))

z=Decimal('3.1') + Decimal('4.2')
print(z)
print(type(z))

from fractions import Fraction
x=Fraction(1,3)
print(x)
print(type(x)) 
y=Fraction(2,3) + Fraction(1,4)
print(y)
print(type(y))
y=Fraction(2,3) + Fraction(4,3)
print(y)
print(type(y))

print(2324e5)   #means 2324 x 10^5

q=12e10
print(q)
print(type(q))

q=12e100
print(q)
print(type(q))

w=2.4e5
print(w)
print(type(w))

w=2.4e-5
print(w)
print(type(w))

w=2e-5
print(w)
print(type(w))
