magic_number = 24

while True:
      num =int(input("enter a number between 1 and 100:"))
      if num<0 or num>100:
          print("invalid number")
          
      elif 0<=num and num<24:
          print("num is too low")
          
      elif num>24 and num<=100:
          print("num is too high")
          
      elif num==24:
          print("required num is found")
          break