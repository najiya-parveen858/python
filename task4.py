#1)write a program to check anumber is even or odd
# num=int(input("enter the number:  "))
# if num%2 == 0:
#     print("the number is even")
# else:
#     print("the number is odd")

#7)ENTER THE NUMBER=7 ,ENTER SECOND NUMBER=9, ENTER OPERATOR=+, YOUR ANSWER=16
# a=int(input("enter the first number:  "))
# b=int(input("enter the second number: "))
# operator=input("enter operator: (+,-,*,/)=:   ")
# if operator== "+":
#     print("a+b",a+b)
# elif operator== "-":
#      print("a-b",a-b)
# elif operator== "*":
#      print("a*b",a*b)
# elif operator== "/":
#      print("a/b",a/b)


#2) write a program to check whether given yearr is leap or not
# n=int(input("enter the year: "))
# if n % 4 == 0 and n%100 !=0 or(n%400 ==0):
#     print("given year is leap year")
# else:
#     print("given year is not leap year")

# 3)write a program to find greatest number among three numbers
# a=int(input(" enter the first number: "))
# b=int(input(" enter the second number: "))
# c=int(input(" enter the third number: "))
# if a>=b and a>=c:
#     print("greatest number is :",a)
# elif b>=a and b>=c:
#     print("greatest number is: ",b)
# else:
#     print("greatest number is: ",c)


#4)accept the age sex(m/f) number of days and diplay the wages accordingly 

# age=int(input("enter the age: "))
# sex=input("enter the sex (M/F): ").lower()
# days=int(input("enter the working days: "))
# if age>=18 and age<30:
#     if sex == "m":
#         print("your salary is:" ,days*700)
#     elif sex=="f":
#         print("your salary is:" ,days*750)
#     else:
#         print("invalid sex")
# elif age>=30 and age<=40:
#     if sex=="m":
#         print("your salary is:" ,days*800)
#     elif sex=="f":
#          print("your salary is:" ,days*850)
#     else:
#         print("invalid sex")
# else:
#     print("your age is greater the 40 or less than 18")




#5)a shop will give discount of 10% if the cost of purchased quantity is more than 1000.
#ask user for quantity
#suppose one unit will cost 100.
#judge and print total cost for user.

# quantity=int(input("enter thequantity of purchased: "))
# unit_price=100
# total_cost=quantity*unit_price
# if total_cost>1000:
#     discount=total_cost*0.10
# else:
#     print("discount is not eligible")
# final_amount=total_cost-discount
# print("discount:",discount)
# print("total_cost:",total_cost)
# print("total amount to pay:",final_amount)


#6) accept three sides of a triangles and check whether it is an equilateral,isosceles or scalene triangle.
#note
#an equitorilateral triangle is atriangle in which all three side are equal,
#a scalene triangle is a triangle that has three unequal sides.
#an isosceless triangles is a triangles with (at least) two equal sides

# a=float(input("enter the number: "))
# b=float(input("enter the number: "))
# c=float(input("enter the number: "))
# if a+b>c and a+c>b and b+c>a:
#     if a==b and b==c:
#         print("it is a equilateral triangle:")
#     elif a==b or b==c or a==c:
#         print("it is an isosceles triange:")
#     else:
#         print("it is a scalene triangle:")
# else:
#     print("not a valid triangle sides:")




#8)A SCHOOL HAS FOLLOWING RULES FOR GRADING SYSTEM:
# mark=float(input("enter the mark: "))
# if mark>80:
#     print("grade A")
# elif mark>60 and mark <=80:
#     print("grade  B")
# elif mark>50 and mark <=60:
#     print("grade C")
# elif mark >45 and mark<=50:
#     print("grade D")
# elif mark >25 and mark <=45:
#     print("grade E")
# elif mark <25:
#     print("your are failed!!!!!!!!!!")



#9)accept any city from the user and display monument of that  city.
# city   |monument
# delhi  |red fort
# agra   |taj mahal
# jaipur |jal mahal
# city=input("enter the city name(delhi/agra/jaipur):").strip().lower()
# if city=="delhi":
#     print("monument :Red Fort")
# elif city=="agra":
#     print("monument:Taj Mahal")
# elif city=="jaipur":
#     print("monument:Jal Mahal")
# else:
#     print("sorry... monument not found for this city")    

#10)take values of length and breadth of a rectangle from user and check if it is square or not,
# length=float(input("enter the length:" ))
# breadth=float(input("enter the breadth:" ))
# if length==breadth:
#     print("it is a square!!!!!")
# else:
#     print("it is not a square!!!!!!!!!!")