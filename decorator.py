# def decorator(fn):
#     def inner(x,y):
#         if x>y:
#             return fn(x,y)
#         else:
#             return fn(y,x)
#     return inner

# @decorator
# def substract(a,b):
#     print(a-b)

# @decorator
# def divide(a,b):
#     print(a/b)

# substract(10,5)
# divide(10,5)


# def validnum(fn):
#     def inner(n):
#         if n>0:
#             return fn(n)
#         else:
#             print("invalid number")
#     return inner

# @validnum
# def displaynum(n):
#     for i in range(n):
#         print(i)


# # displaynum(5)
# # displaynum(-1)
# displaynum(0)


# a=[10,20,30]
# # for i in a:
# #     print(i)

# it=iter(a)
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))


# def  fun(a,b):
#     c=a+b
#     print(c)
# fun(2,3)

# def sample():
#     print("sample function")
#     return 1 #end of a function
#     #print("function ends")
#     return 2
# res=sample()
# print(res)
# def sample():
#     print("sample generator")
#     yield 1
#     yield 2
#     yield 3

# res=sample()
# print(res)

# print(next(res))
# print(next(res))
# print(next(res))
# print(next(res))


def sample():
    print("sample generator")
    print("yield 1")
    yield 1
    print("yield 2")
    yield 2
    print("yield 3")
    yield 3
   
res=sample()
# print(res)

print(next(res))
print(next(res))
print(next(res))
# print(next(res))

