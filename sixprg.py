# a=(1,2,3)
# print(type(a))
# a=(1,)
# print(type(a))
# tup=(1,2,3,"apple","kiwi")
# print(tup[3])
# tup=(1,2,3)
# tup[2]="apple"
# print(tup)
# a=(1,2,3)
# b=("apple","kiwi")
# c=a+b
# print(c)
# a=(1,2,3,"apple")#packing
# (p,q,r,w)=a #unpacking
# print(p)
# print(q)
# print(r)
# print(w)
# a=(1,2,3,"apple")
# for i in range(len(a)):
#     # print(a[i])
#     print(i)
# for i in a:
#     print(i)
# a=(1,2,1,1,2,"apple",3,2,"apple")
# res=a.count(1)
# print(res)
# res=a.index("apple")
# res=a.index("apple",6)# ivde index value 6 sheshm ille check cheyyum
# print(res)


#list
# a=[1,2,3,"apple","kiwi"]
# print(a[3])
# a[2]="banana"
# print(a)

# a=[1,2,3]
# b=["apple","kiwi"]
# c=a+b #list concatination
# print(c)

# a=[1,2,3,"apple",True]
# a=[]
# a=[1]
# print(type(a))

# a=()
# print(type(a))

# a=[1,2,3,"apple"] #packing
# [p,q,r,t]=a #unpacking
# print(p)
# print(q)
# print(r)
# print(t)

# a=[1,2,3,"apple"]
# for i in a:
#     print(i)

# a=[1,2,3,"apple"]
# a.append("kiwi")
# a.clear()
# res=a.copy()
# print(res)
# res=a.count("apple")
# print(res)
# b=[123,456]
# a.extend(b)
# print(a)
# res=a.index("apple")
# print(res)
# a.insert(2,"kiwi")
# print(a)
# a=[1,2,3,"apple"]
# res=a.pop()
# res=a.pop(2)
# print(res)
# a.remove(3)
# a.reverse()
# print(a)
# a={1,2,3,"apple"}
# a.add("kiwi")
# print(a)
# a=[12,3,103,8,1,-19]
# a=["kiwi","apple","strawberry","cherry","banana"]
# a.sort()
# print(a)
a=[1,2,3]
b=a
# b=a.copy()
# print(id(a))
# b.append(12)
# print(id(b))
# print(a)
# print(b)

#wap to create a list based on length and values
# a=(1,2,3,"apple")
# b=list(a)
# b[3]="kiwi"
# a=tuple(b)
# print(a)

# a=int(input("enter length of list:"))
# lst=[]
# for i in range(a):
#     val=input("enter the value: ")
#     print(val)
#     lst.append(val)
# print(lst)#wap to filter odd and even number as separate lists from given list
# main=[12,31,4,16,109,82,77,133,241,1092]
# odd=[]
# even=[]
# for i in main:
#     if i%2==0:
#         even.append(i)
#     else:
#         odd.append(i)
# print("even",even)
# print("odd",odd)

#wap to find sum of every elements in the given list main=[12,31,4,16,109,82,77,133,241,1092]
# sum=0
# for i in main:
#     sum+=i
# print(sum)
#wap too find largest number in the given list, without using built in methods
# main=[12,31,4,16,109,82,77,133,241,1092]
# main=[-12,-1,-198,-4.-0.5]
# largest=main[0]
# for i in main:
#     if largest<i:
#         largest=i
# print("largestnumber is:" ,largest)
#wap too find smallest number in the given list, without using built in methods
# main=[12,31,4,16,109,82,77,133,241,1092]
# smallest=main[0]
# for  i  in main:
#     if smallest>i:
#         smallest=i
# print("smallest number is:" ,smallest)
#wap to filter out and print a list without duplicates from given list
# a=[1,2,1,1,2,1,4,5,6,1,3,4,5,6]
# b=[]
# for i  in a:
#     if i in b:
#         continue
#     else:
#         b.append(i)
# print(b)
# b=set(a)
# b=list(b)
# print(b)        

   
