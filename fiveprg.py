def recursivefunction():
    print("Recursion")
    recursivefunction()
recursivefunction()

def recursivefunction(count):
   if count!=0:
      print("Recursion")
      count-=1
      recursivefunction(count)
recursivefunction(10)


# def factorial(n):
#     if n==1:
#         return 1
#     else:
#         return n*factorial(n-1)  
# print(factorial(5))

# lamda function
def add(a,b):
    return a+b
res=add(10,20)
print(res)

a=lambda a,b:a+b
print(a(10,20))

f=lambda n:1 if n==1 else n*f(n-1)
print(f(5))