string = "maximize ratE"
print(string.capitalize()) #capitalises the first letter of first word
print(string.upper())
print(string.lower())
print(string.title())
print(string.swapcase())
text = "Straße"

print(text.lower())
print(text.casefold())  #works like .lowwer() useful when non english characters exists
print(string.center(20,"$"))
print(string.ljust(20,"$"))
print(string.rjust(20,"$"))

print(string.startswith("max",0))

print(string.startswith("max",0,100))          #(string,start,end)
print(string.startswith("rat",10,100))

print(string.endswith("ate",0))
print(string.endswith("ate",0,14))

print(string.find("rate"))
print(string.find("max"))
print(string.find("i"))

print(string.find("rat",7,15))
print(string.find("ant",7,15))  # if not found returns -1
print(string.index("rat",7,15))  # same as find but if not found raises an exception 
#print(string.index("ant",7,15))
print(string.rfind("rat",7,15))  #same as find but it will search from last 
print(string.rindex("rat",7,15))  ##same as index but it will search from last 

print(string.isalnum()) #false # because it has space
#returns true if string has atleast one character and every char is alphabet or number and false otherwise
a= "9$"                #false
print(a.isalnum())
b="ggfegf7648732"
print(b.isalnum())

print(string.isalpha()) # returns true is string has atleast one char and every char is alphabet and false otherwise
c="ygyfgefbewhjf"
print(c.isalpha())
print(string.isdigit()) # returns true is string has atleast one digit and every char is a digit and false otherwise
d="5864775646586746"
print(d.isdigit())

e="HJBDKVG @ ^$*%*^*^GFHKJBV B"
print(e.isupper()) # returns true is string has atleast one char and every char is a upper case and false otherwise

print(string.islower()) # returns true is string has atleast one char and every char is lower case and false otherwise

f="hfyuewyf  %#%$^&%*&"

print(f.islower())


print(string.isspace()) #returns true is string has only spaces 
h="    "
print(h.isspace())

i="767463"
print(i.zfill(10)) #returns string with left padded 0 to the total width specified 
j="-767463"
print(i.zfill(10)) 

k="   hdguegu"
print(k.lstrip())  #removes all leading white spaces in string 
o="yudvfeyef    "
print(o.rstrip())  #removes all trailing white spaces in string 
print(k.rstrip())
print(o.lstrip())

u="   bfubifbrf   "
print(u.strip()) #removes all leading and trailing white spaces in a string

print(len(string))
print(max(string))
print(min(string))

String="#hfgd#dkuferiu#gviuf#hgfu#ufurh#"
print(String.split("#"))

List=['', 'hfgd', 'dkuferiu', 'gviuf', 'hgfu', 'ufurh', '']
print("--".join(List))

print(list(enumerate(String)))
print(list(enumerate(List)))

print(string.replace("max","min"))
Text="cat,cat,cat,cat,cat"
print(Text.replace("c","r"))
print(Text.replace("c","r",3))
print(Text.replace("c","r",4))

print(Text.isidentifier()) #checks if the string in vaild variable formate 
print(string.isidentifier())
print(String.isidentifier())

text="letter"
print(text.isidentifier())
tExt="letter_form"
print(tExt.isidentifier())

text="letter"
result=reversed(text)
print(list(result))
print(result)

text="letter"
print("".join(result))

print(sorted(text))

list2=[2,5,2,1,4,8,5]
print(sorted(list2))

print(id(text))    #returns identity of the object
print(ascii(text))
print(ascii(string))

text = "café"
print(ascii(text))

text = "hello 😊" # for normal english charaters 
print(ascii(text))


print(format(23,"08"))
print(format(87,"06"))
print(format(3.145678,".2f"))
print(format("gady","07"))

w="god"
y="sake"

print(list(zip(w,y)))

text2="hello"
print(iter(text2)) #represents as iteration

res=iter(text2)
print(next(res))
print(next(res))
print(next(res))
print(next(res))
print(next(res))

sentence ="hiii broo \n my name is manasa\n\ni study btech"
print(sentence.splitlines())
print(sentence.splitlines(True))