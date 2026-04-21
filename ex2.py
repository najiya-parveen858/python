import re
a=input("enter your name:  ")
pattern="^[a-zA-z]+$"
m=re.match(pattern,a)

if m:
    print(a)
else:
    print("invalid name")