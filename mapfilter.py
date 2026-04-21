# for i in a:
#     lst.append(i**3)
# print(lst)

# lst=[]
# def cube(n):
#     return n**3

# for i in a:
#     lst.append(cube(i))
# print(lst)

# lst=map(cube,a)
# print(list(lst))


# c=lambda n:n**3
# cube()
# for i in a:
#     lst.append(cube(i))
# print(lst)

# lst=map(cube,a)
# lst=map(c,a)
# lst=map(lambda n:n**3,a)
# print(list(lst))

# # a=[12,123,14,56,8,191]
# lst=list(map(lambda n:n**2,a))
# print(lst)


# a=[12,123,14,56,8,191]
# # wap to filter out every even values from given list and show as list 
# lst=[]
# for i in a:
#     if i%2==0:
#         lst.append(i)
# print(lst)
# def even(n):
#     return n%2==0
# e=lambda n:n%2==0

# lst=filter(even,a)
# lst=filter(e,a)
# lst=filter(lambda n:n%2==0 ,a)
# print(list(lst))

# e=lambda n:n%2==0
# lst=filter(even,a)
# lst=filter(e,a)
# lst=filter(lambda n:nn%2==0 , a)
# print(list(lst))

# a=["apple","banana","stawberry","kiwi","orange"]
# # wapb to list out string from given list which have length greater than or equal to 5
# lst=list(filter(lambda s:len(s)>=5,a))
# print(lst)