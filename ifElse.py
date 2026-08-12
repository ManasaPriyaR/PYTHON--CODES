#type one 
if (x:=10) >18:
    print("x is greater than 18")
else:
    print("x is not greater than 18")
  
#type two
print("greater than 18" if x>=18 else "less than 18")

#type 3 if alone can  we used 
#if --------> required
#elif ------> optional
#else ------> optional

if x>18:
    print("eligible")


if x<18:
    print("not eligible")
elif x==18:
    print("eligible")
    
#pass (it is just a place holder, it does nothing)

if x<18:
    pass