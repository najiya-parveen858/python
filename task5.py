#print numbers divisible by 3 or 5 from 1 t0 20 using for loop

# for i in range(1, 21):
#     if i % 3 == 0 or i % 5 == 0:
#         print(i) 
   
#print  numbers from 1 to 10 if  a numbers is divisible by 4,stop the loop using a for loop and break  statement 
# for i in range(1, 11):
#     if i % 4 == 0:
#         break
#     print(i)

#python program that accept a word from user and reverse it.

# word = input("Enter a word: ")
# reverse = word[::-1]
# print("Reversed word:", reverse)

#python program to check if a given numberr  is an amstrong number

# num = int(input("Enter a number: "))
# temp = num
# sum = 0

# while temp > 0:
#     digit = temp % 10
#     sum = sum + digit**3
#     temp = temp // 10

# if sum == num:
#     print("Armstrong Number")
# else:
#     print("Not an Armstrong Number")

#python program to display all numbers within range expect the prime numbers
# start = int(input("Enter starting number: "))
# end = int(input("Enter ending number: "))

# for num in range(start, end + 1):
#     if num > 1:
#         for i in range(2, num):
#             if num % i == 0:
#                 print(num)
#                 break
#     else:
#         print(num)
#python program to check the validity of password input by users
# password=input("enter the password:  ")
# if len(password) >= 8 and any(char.isdigit() for char in password):
#     print("Valid Password")
# else:
#     print("Invalid Password")  

#write a program to accept a number and check whether its a perfect number or not.perfect number is a number which is equal to sumof its divisors.for ex:6,its divisors are1,2,3 so sum of divisors 1+2+3 is also 6
# num = int(input("Enter a number: "))
# sum = 0

# for i in range(1, num):
#     if num % i == 0:
#         sum = sum + i

# if sum == num:
#     print("Perfect Number")
# else:
#     print("Not a Perfect Number")
#write a python program to print all permutations using those three variables original collection:[1,2,3] collection of permutation:[[3,2,1],[2,3,1],[2,1,3],[3,1,2],[1,3,2],[1,2,3]]
# import itertools

# original = [1, 2, 3]

# permutations = list(itertools.permutations(original))

# result = []
# for p in permutations:
#     result.append(list(p))

# print("Original collection:", original)
# print("Collection of permutations:", result)


#count the total number of digit in anumber
# num = int(input("Enter a number: "))
# count = 0

# while num != 0:
#     num = num // 10
#     count = count + 1

# print("Total number of digits:", count)

#write a python program to read four numbers(representing the four octets of an ip)and print the next five ip address
#eg:input:192 168 255 252 output:192 168 255 252  ,192 168 255 254  , 192 168 255 255,192 169 0 0,192 169 0 1
a = int(input("Enter first octet: "))
b = int(input("Enter second octet: "))
c = int(input("Enter third octet: "))
d = int(input("Enter fourth octet: "))

for i in range(5):
    print(a, b, c, d)

    d = d + 1

    if d > 255:
        d = 0
        c = c + 1

    if c > 255:
        c = 0
        b = b + 1

    if b > 255:
        b = 0
        a = a + 1