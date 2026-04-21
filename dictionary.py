a={"name":"najiya","age":24,"married":"true","place":"vadakara"}
# print(type(a))
# print(len(a))
# print(a[1])
# print(a["name"])
# a["name"]="afshan"
# print(a)
# a["phone"]=9087654321
# print(a)
# for i in a:
#     print(i)
#     print(a[i])
# a.clear()
# print(a)
# a.copy()
# print(a)
# res=dict.fromkeys(["naame","age","class"],"nill")
# print(res)
# res=a.get("married")
# res=a["married"]
# print(res)
# res=a.items()
# print(res)
# for i in res:
#     print(res)
# res=a.values()
# print(res)

# res=a.pop("age")
# print(res)
# print(a)

# res=a.popitem()
# print()
# print(a)

# res=a.setdefault("age",24)
# res=a.setdefault("state","kerala")
# print(res)
# print(a)

# res=a.update({"name":"najiya parveen"})
# res=a.update({"state":"kerala"})
# print(res)
# print(a)


# a={12}
# print(type(a))
# print(a)
# print(a[2])
# for i in a:
#     print(i)
# a.add("kiwi")
# print(a)
# a.remove(12)
# print(a)

#wap to create a ditionary based on user inputs
# a=int(input("enter the length of dictionary:" ))
# n={}
# for i in range(a):
#     key=input("enter the key:" )
#     val=input("enter the value:" )
#     n.update({key:val})
# print(n)

#wap to find the word count from a string amd display it as a dictionary
# st="apple","apple","orange","orange","kiwi","orange","strawberry"
a="apple orange apple orange orange  kiwi starberry"
words={}
word_list=a.split(" ")
print(word_list)
for i in word_list:
    if i in words:
        words[i]+=1
    else:
        words[i]=1
print(words)
