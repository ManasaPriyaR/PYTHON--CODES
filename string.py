str = "Hello, こんにちは, привет"
print(str)
intro = "hello "
to = "world "
introTo = intro+to
print(introTo)
by = "by manasa"
print(introTo + by)
print(id(intro))
print(id(to))
print(id(introTo))
print(id(by))
print("hello\nworld")
print(r"hello\nworld")  # 'r' represents raw string it prints evrything inside ""nas it is to[]
print(to[2])
to = 'i'
print(to)
print(id(to[0]))
print(id(to))

string = "Mathematics"
for i in string:
    print(i)
    
string = "Mathematics"
for i in string:
    print(i,end="|")
print()
string = "Mathematics"
j=0
while j<len(string):
    word=string[j]
    print(word,end="")
    j+=1
    
#string slicing 
                                  #data science
string= "data science"            #01234567891011
print(string[2])
print(string[-4])
print(string[2:5])
print(string[2:29])
print(string[:8])
print(string[-5:-3])
print(string[-3:-8])  #<-------- going forward will return empty string 
print(string[-3:-8:-1])
print(string[1:7:3])
print(string[-3:-8:-2])
print(string[::-2])
print(string[::-1])
print(string[3:5:2])