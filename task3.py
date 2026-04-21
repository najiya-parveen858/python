# 9)write a program that takes inputs from users and print the multiplication table of the numbers
# num=int(input("enter the number: "))
# for i in range(1,11):
#     print(i,"*",num,"=",i*num)

#3) write a python program thattakes three numbers as input from the user and print out thesum of those numbers
# a=int(input("enter the number: "))
# b=int(input("enter the number: "))
# c=int(input("enter the number: "))
# res=a+b+c
# print( res )

#6)write a python program that takes two numbers as inputs from the user and performs arithmatic 
#operations(+,-,*,/,%)on them display the results of each operation
# a=int(input("enter the first number: "))
# b=int(input("enter the second number: "))
# print("addition= ",a+b)
# print("substraction= ",a-b)
# print("multiplication= ",a*b)
# print("divition= ",a/b)
# print("modulus= ",a%b)

# 7)create a python programthat prompts the user to enter two numbers.compare the no using comparison operation#
# (<,>,==,!=,>=,<=) and print the out the result of each comparison
# a = int(input("Enter the first number: "))
# b = int(input("Enter the second number: "))
# if a > b:
#     print("a is big ")
# else:
#     print("b is big")
# if a < b:
#     print("a is less than b")
# else:
#     print("a is not less than b")
# if a == b:
#     print("a is equal to b")
# else:
#     print("a is not equal to b")
# if a != b:
#     print("a is not equal to b")
# else:
#     print("a is equal to b")
# if a >= b:
#     print("a is greater than or equal to b")
# else:
#     print("a is less than b")
# if a <= b:
#     print("a is less than or equal to b")
# else:
#     print("a is greater than b")

# a = int(input("Enter the first number: "))
# b = int(input("Enter the second number: "))

# print("a < b  :", a < b)
# print("a > b  :", a > b)
# print("a == b :", a == b)
# print("a != b :", a != b)
# print("a >= b :", a >= b)
# print("a <= b :", a <= b)

#2)password checker(logical and) length >=8 characters ,contains at least one digit
# password=input("enter the password:  ")
# if len(password) >= 8 and any(char.isdigit() for char in password):
#     print("Valid Password")
# else:
#     print("Invalid Password")  


#5)create a simple mark sheet program input marks of 5 subjectss calculate average and print the grade
#based on average marks

# m1=int(input(" enter the number:  "))
# m2=int(input("enter the number: "))
# m3=int(input("enter the number: "))
# m4=int(input("enter the number: "))
# m5=int(input("enter the number: "))
# total=m1+m2+m3+m4+m5
# avg=total/5
# print("total_mark:"  , total)
# print("average_score: ",avg)
# if avg>=90:
#     print("A+")
# elif avg>=80:
#     print("A")
# elif avg>=70:
#     print("B+")
# elif avg>=60:
#     print("B")
# elif avg>=50:
#     print("C+")
# elif avg>=40:
#     print("C")
# elif avg>=30:
#     print("D+")
# else:
#     print("fail")

#10)swap the value of two variables x and y without using a temporaary variables(use arithmatic operators)


# x = int(input("Enter value of x: "))
# y = int(input("Enter value of y: "))

# print("Before Swapping:")
# print("x =", x)
# print("y =", y)
# x = x + y
# y = x - y
# x = x - y
# print("After Swapping:")
# print("x =", x)
# print("y =", y)


# 8)create a python program that prompts the user to enter their age and check 
# if they are eligible to vote  use logicaloperators to check 
# if the age is greater than or equal to 18and less than or equal to 120 print a message 
# indicating whether the person can vote or not

# age = int(input("Enter your age: "))
# if age >= 18 and age <= 120:
#     print("You are eligible to vote ")
# else:
#     print("You are not eligible to vote ")

#1)write a python program to check if a given string  is valid identifier or not an identifier is valid if it starts with
#a letter (a-zA-z)or an underscore(_)followed by zero or more letters,underscore , or digits(0-9)

# import re

# identifier = input("Enter a string: ")

# pattern = "^[a-zA-Z_][a-zA-Z0-9_]*$"

# if re.match(pattern, identifier):
#     print("Valid Identifier ")
# else:
#     print("Invalid Identifier ")


#4)


from itertools import permutations
import re
arr=[]


lent=int(input("enter the length of identifier: "))
for i in range(lent):
    chars=input("enter the characters:  ")
    arr.append(chars)

tem_lis=["".join(word) for word in permutations(arr)]
print(tem_lis)

id_lis=[]

pat="^[_a-zA-Z][a-zA-Z0-9_]{1,}$"
for i in tem_lis:
    if re.match(pat,i):
        id_lis.append(i)

print(id_lis)