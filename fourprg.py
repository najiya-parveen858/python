# def factorial(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     return fact
# result=factorial(5)
# print(result)
# print("----------------------")
# print(factorial(7))

# def sample(a,b,c):
#     print("a=",a)
#     print("b=",b)
#     print("c=",c)
# sample(c=10,a=20,b=30)

# arbitary argument
# def sample(a,*b):
#     print("a=",a)
#     print("b=",b)
# sample(10,20,30)   

# def sample(*b):
#     # print("a=",a)
#     print("b=",b)
# sample(10,20,30)  

# def sample(*a,b):
#     print("a=",a)
#     print("b=",b)
# sample(10,20,30,b=17)  

# def sample(a,*b, c):
#     print("a=",a)
#     print("b=",b)
#     print("c=",c)
# sample(10,20,17,30)  

# def sample(a,b,*c):
#     print("a=",a)
#     print("b=",b)
#     print("c=",c)
# sample(10,20,30,17) 

# def sample(a,**b):
#     print("a=",a)
#     print("b=",b)
# sample(a=10,b=1,c=20)

# def sample(*args,**kwargs):
#     print("args=",args)
#     print("kwargs=",kwargs)
#     (sample(10,20,30,a=18,b=21,c=24))

# def sample(a,b=0):
#     print("a=",a)
#     print("b=",b)
# sample(10)

# wap to swap two variable  temp
# a=int(input("enter number to a: "))
# b=int(input("enter the number to b: "))
# print("a=",a)
# print("b=",b)
# temp=a
# a,b
# temp=b
# print("a=",a)
# print("b=",b)


# wap to swap two variable without temp
# a=int(input("enter number to a: "))
# b=int(input("enter the number to b: "))
# print("a=",a)
# print("b=",b)
# a,b=b,a
# print("after swap")
# print("a=",a)
# print("b=",b)
 
# print given star pattern limit=4
# *
# * *
# * * *
# * * * *
# for i in range(1,5):
#     print("*",i)

# n=4
# for i in range(1,n + 1):
#     print(" * " *i)

# print("hello  "  *5)


# limit=int(input("enter limit"))
# for i in range(1,limit+1):
#     star=""
#     for j in range(i):
#         star+="* "
#     print(star)

    
# limit=int(input("enter limit"))
# for i in range(1,limit+1):
#     for j in range(i):
#         print("*", end=" ")
#     print()

# wap to print star program
# n=int(input("enter the limit"))
# for i in range(n,-1,-1):
#     print("* " *i)

# limit=int(input("enter limit"))
# for i in range(1,limit+1):
#     star=""
#     for j in range(limit,i,-1):
#         star+="* "
#     print(star) 


# limit = int(input("Enter limit: "))

# for i in range(limit, 0, -1):
#     for j in range(i):
#         print("*", end="  ")
#     print()

# pyramid type starrrrrrrrrr
# limit=int(input("enter the limit"))
# for i in range(1,limit+1):
#     for s in range(limit-i):
#         print(" ", end=" ")   
#     # print stars
#     for j in range(i):
#         print("*", end="   ")
        
# print()

# invertion of this pattern
# limit = int(input("enter the limit: "))

# for i in range(limit, 0, -1):
#     for k in range(limit - i):
#         print(" ", end="")
#     for j in range(i):
#         print("*", end=" ")
#     print()
# correct pyramid
limit = int(input("enter the limit:"))
for i in range(1,limit+1):
    for k in range(limit-i):
        print(" ",end="")
    for j in range(i):
        print("*",end=" ")
    print()


# number pyramid
limit = int(input("enter the limit:"))
for i in range(1,limit+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

limit = int(input("enter the limit:"))
for i in range(1,limit+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

    num=1
    for i in range(limit):
        for j in range(1,i+1):
            print(num,end=" ") 
            num+=1
        print()


