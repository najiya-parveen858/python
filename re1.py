# import re

# stexample="apple is round"
# # stexample="apple is red"
# # pattern=r"\br.*d\b"
# pattern=r"\br\s*d\b"


# res=re.search(pattern,stexample)
# print(res)
# print(res.span())
# print(res.group())
 
# import re 
# stexample=" red apple is round"
# pattern=r"\br\s*d\b"

# res=re.search(pattern,stexample)
# # res=re.findall(pattern,stexample)
# # res=re.split("r\s",stexample)
# res=re.split(" ",stexample)
# # res=re.sub(pattern,"orange",stexample)
# # res=re.sub("red","orange",stexample)
# print(res)