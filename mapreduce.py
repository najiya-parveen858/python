# a=(1,2,3,17,82,109,56,67,89)
# #wap to get square values of giventuple values
# print("square values")
# res=tuple(map(lambda n:n**2,a))
# print(res)

# #wap to get even values from giventupke as a tuple
# print("Even values")
# res2=tuple(filter(lambda n:n%2==0 , a))
# print(res2)


# from functools import reduce
# a=[1,56,71,24,39,103,245]
# #wap to find the sum  of given list elements
# sum=0
# for i in a:
#     sum=+i
#     print(sum)

# s=lambda sum ,i:sum+i
# res=reduce(lambda sum,i:sum+i,a)
# res=reduce(lambda sum,i:sum+i,a)
# print(res)
# #wap to find product of list elements
# # res=reduce(lambda sum,i:sum+i,a)
# # print(res)
# res=reduce(lambda prev,item:prev*item,a)
# print(res)

#wap to find largest  value in list
from functools import reduce
a=[1,56,71,24,39,103,245]
#res=reduce(lambda prev,item:prev if prev>item else item,a)
res=reduce(lambda prev,item:prev if prev<item else item,a)
print(res)