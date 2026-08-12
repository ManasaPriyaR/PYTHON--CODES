name = input("enter your name:")
print("enter marks of 5 subjects:")
maths =float(input("enter maths marks:"))
if not (0 <= maths <= 100):
    print("Invalid marks entered")
    exit() 
english=float(input("enter english marks:"))
if not (0 <= english <= 100):
    print("Invalid marks entered")
    exit()
science=float(input("enter science marks:"))    
if not (0 <= science <= 100):
    print("Invalid marks entered")
    exit()
social=float(input("enter social marks:"))
if not (0 <= social <= 100):
    print("Invalid marks entered")
    exit()
spiritual=float(input("enter spiritual marks:"))
if not (0 <= spiritual <= 100):
    print("Invalid marks entered")
    exit()

total = maths+english+science+social+spiritual
average = total /5
print("total marks :", total)
print("average marks :", average)   

if 0<=average<45:
     print("fail")
elif average>=45 and average <60:
        print("pass")
elif 60<=average<75:
    print("good")
elif 75<=average<85:
    print("very good") 
elif 85<=average<=100:
    print("excellent")
else:
    print("invalid marks")
    
'''try:
    maths = float(input("enter maths marks:"))
except ValueError:
    print("Invalid input, please enter a number.")
    exit()'''
     