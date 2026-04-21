# print(1)
# print(2)
# print(3)
# print(4)
# print(5)
# print(6)
# print(7)
# print(8)
# print(9)
# print(10)

#    #wap to print 1 to 10  
# a=1
# while a<=10:
#     print(a)
#     a+=1 #a=a+1
# print("end loops")


# wap to print hello use while
# a=1
# while a<=5:
#     print("hello")
#     a+=1

# wap to print even number
# a=2
# while a<=10:
#     print(a)
#     a+=2

# wap to print odd nummber
# a=1
# while a<=10:
#     print(a)
#     a+=2
# # wap  to  prinnt the  square of the number
# a=1
# while a<=3:
#     print(a**2)
#     a+=1

#wap to find sum of numbers from 1 to 100
# a=1
# while a<=100:
#     print(a)
#     a+=1

# wap sum the number
# a=1
# sum_result=0
# while a<=100:
#     sum_result+=a
#     print(a)
#     a+=1
# print(sum_result)

# wap to find factorial of a given number
# a=int(input("enter the number: "))
# Factorial=1
# while a>0:
#     Factorial*=a
#     a-=1
# print(Factorial)

# num=int(input("enter the number: "))
# a=1
# factorial=1
# while a<=num:
#     # print(a)
#     factorial*=a
#     a+=1
# print(factorial)

# wap to print 10 to 1
# a=10
# while a>0:
#     print(a)
#     a-=1

# wap use to for loop to print 1 to 10
# for i in range(1,11,1):
#     print(i)

# wap to print reverse order
# for i in range(10,0,-1):
#     print(i)

# wap to print hello
# for i in range(1,6):
#     print("hello")

# wap to print even number
# for i in range(2,11,2):
#     print(i)

# wap to print hello
# for i in range(5):
#     print(i)
#     print("hello")

# wap to odd number
# for i in range (1,11,2):
#     print(i) 

# wap to  print the square number
# for i in  range(1,6):
#         print(i*i)
 
# n=int(input("enter the  number: "))
# for i in range(1,n+1):
#     print(i*i)

#wap to find sum of numbers from 1 to 100 using for loop
# sum = 0
# for i in range(1, 101):
#     sum = sum + i
# print(sum)

# wap to find factorial of a given number using for loop
# num=int(input("enter the number: "))
# Factorial=1
# for i in range(1,num+1):
#     Factorial*=i
# print(Factorial)

# wap to print 10 to 1
# for i in range(10,0,-1):
#     print(i)

# wap to print multiplication table of even number
# num=int(input("enter the number: "))
# for i  in range(1,11):
#     print(i,"x",num,"=",i*num)

# wap to print  reverse of a given multi digit number
# num=int(input("enter the number:"    ))
# if num<10:
#     print("given number is single digit")
# else:
#     while num>0:
#         rem=num%10
#         print(rem)
#         num=num//10

# wap to find sum of digits of a given number
# num=int(input("enter the number: "))
# sum_result=0
# while num>0:
#     rem=num%10
#     sum_result+=rem
#     num//=10
# print("numbers digit:",sum_result)


# wap to find if a given number is arestrong
# 123==1^3+2^3+3^3
# 1234==1^4+2^4+3^4+4^4
# num=int(input("enter the number"))
# temp1=num
# temp=num
# count_digit=0
# while num>0:
#     rem=num%10
#    #  print(rem)
#     num=num//10
#     count_digit+=1
# print(count_digit)

# sum_of_digit=0

# while temp>0:
#     rem=temp%10
#     sum_of_digit+=(rem**count_digit)
#     temp=temp//10
# print(sum_of_digit)

# if sum_of_digit==temp1:
#     print("given numer is armstrong!!!")
# else:
#     print("given number is not armstrong!!")


# wap to find bmi oof a person
# weight=float(input("enter yourr weight in kilograms: "))
# height=float(input("enter yourr height in meters: "))
# bmi=weight/(height**2)
# print(bmi)
# if bmi<18.5:
#     print("underweight")
# elif bmi>=18.5 and bmi<+24.5:
#     print("normal weight")
# else:
#     print("overweight")

# wap to check if a given number is prime or not
# 2 3,5,7,9,11,13

# n=int(input("enter the number:"  ))
# if n<=1:
#     print("number should be greater than 1")
# else:
#     flag=0
# for i in range(2,n):
#    if n%i==0:
#        flag=1
#        break
#    #  print("not a prime:")
# if flag==0:
#     print("given number is prime:")
# else:
#     print("is not a prime:")





# wap to print fibnocci nubers
# 0
# 1
# n1=1
# n2=2
# n1+n2=3
# 5
# 8,13,21,34,55,89

# n = int(input("Enter number: "))

# a, b = 0, 1
# print(a, b, end=" ")

# for i in range(n - 2):
#     a, b = b, a + b
#     print(b, end=" ")

# n1=0
# n2=1
# limit=int(input("enter the limit"))
# while n1<=limit:
#     print(n1)
#     n3=n1+n2
#     n1=n2
#     n2=n3

# wap  print first n fibnoccci series elements
# n = int(input("Enter number: "))
# n1=0
# n2=1
# for i in range(n):
#     print(n1)
#     n3=n1+n2
#     n1 = n2
#     n2=n3
    



