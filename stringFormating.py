# format() , % formatting , f string 

# %formating 

print("hi , my name is %s" %("manasa"))
'''%s string 
  %d integer(decimal) 
  %i integer
  %f float
  %c character
  %o octal
  %x hexadecimal
  %e scientific notation eg: a=12345.678 print(%e,%a)----> 1.2345678e+04 ----> 1.2345678 x 10^4
  %% literal for "%"  symbol '''
  
print("my name is %s and my age is %d" %("maaan",21)) #(21,"maaan")X parameters should be in same order 
import math
print("the value of pi is %f" %math.pi)
print("the value of pi is %.2f" %math.pi)
print("the value of pi is %.3f" %math.pi)
print("the value of pi is %.5f" %math.pi)
print("the value of pi is %.7f" %math.pi)

print("number is :%e"%12345.6754)
print("number is:%e" %0.000003524)

print("the percentage is : %d%%" %85)


#f string 
name = "manasa"
age5yrsBack = 15
print(f"my name is {name}")
print(f"my name is {"priya"}")
print(F"my name is {name}")
print(f"my age is {21}")
print(f"my age is {age5yrsBack + 5}")

#format()
print("my name is {} and my age is {}".format("maaan",21))
print("my name is {} and my age is {}".format(21,"maaan"))
print("my name is {name} and my age is {age}".format(name="maaan",age=21))
print("my name is {n} and my age is {a}".format(a=21,n="maaan"))
print("my name is {1} and my age is {0}".format(21,"maaan"))
print("my name is {1} and my age is {0}".format(25,"priya")) # printing with the help of index Value
print("she is {name}, she is {age} years old .{name} works as data scientist.".format(name="maddy",age=22))
print("she is {0}, she is {1} years old .{0} works as data scientist.".format("preeti",23))


print( "Name: {0}, Age: {age}".format("alice", age=4) ) # index + keyword

print( "Name: {}, Age: {age}".format("alice", age=4) )  #auto + keyword

                                                        # auto + index XXXX doesnt work
                                                        