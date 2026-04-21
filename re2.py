# import re
# st="the rain in spain 12 atttt stain"
# pattern="[aeiou]"
# pattern="[rain]"
# # pattern="[a-z]"
# pattern="[a-zA-Z 0-9]"
# pattern="[a-zA-Z0-9]"

# pattern=r"\s"           #space
# pattern=r"\S"           #nonspace

# pattern=r"\d"           #digit only
# pattern=r"\D"           #without digit

# pattern="."

# pattern="^the"          #sentence first nokke

# pattern="12$"           #last sentencee nokke
# pattern="11$"

# pattern="t*"             #ille t mathram kanikke
# pattern="at*"

# pattern="t+"
# pattern="at+"

# pattern="at?"
# pattern="t?"             #sepparote t kanikke

# pattern="t{3}"           #vende no anusarrich kanikke
# pattern="t{2}"
# pattern="at{2}"
# pattern="at{0,3}"

# pattern="rain"
# pattern="rain|spain"
# pattern="r\S*n"
# pattern="(r\S*n)|(s\S*n)"
# pattern="s\S*n"


# res=re.findall(pattern,st)
# print(res)



#wap to check if given username is valid or not
#username should be entirely letters
#following characters must be inn uppercase
#no other characters must be in lowercase
#no other characteers allowed 
#minnimum  4 characteers
# import re
# username=input("entter the name: ")
# pattern="^[A-Z][a-z]{3,}$"
# res=re.match(pattern,username)
# if res:
#     print("given username is valid")
# else:
#     print("given username is invalid")


# import re
# stexample="apple is red at and round attt atatat" 
# pattern="at*"
# res=re.findall(pattern,stexample)
# print(res)
   
# import re
# txt="2026.o2.26"
# n=re.search(r"(\d(4)).(\d(2)).(\d(2))",txt)
# print(n)
# print(n.group(1))
# # print(n.group(2))
# # print(n.group(3))

# import re
# stexample="rain in spian z_maintanance 131"
# # res=re.findall(r"\Arain",stexample)
# # res=re.findall(r"rain\Z",stexample)
# # res=re.findall(r"\bi",stexample)
# # res=re.findall(r"in\b",stexample)
# # # res=re.findall(r"\Bin",stexample)
# # res=re.findall(r"in\B",stexample)
# # res=re.findall(r"\d",stexample)
# # res=re.findall(r"\D",stexample)
# # res=re.findall(r"\w",stexample)
# # res=re.findall(r"\W",stexample)
# # res=re.findall(r"\s",stexample)
# res=re.findall(r"\S",stexample)
# print(res)



#wap to validate a given number using regrex
# import re
# number = input("Enter the number: ")
# pattern = "^[6-9][0-9]{9,}$"
# res = re.match(pattern, number)
# if res:
#     print("Given number is valid")
# else:
#     print("Given number is invalid")

#wap to check if a given email id is valid or not

import re
email = input("Enter the email: ")
# pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
pattern="^[a-z0-9]+[@][a-z]{3,}[.[a-z]{2,}$"
if re.fullmatch(pattern, email):
    print("Given email is valid")
else:
    print("Given email is invalid")