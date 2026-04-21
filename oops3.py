# class Calculation:
#     def __init__(self,a,b):
#         self.val1=a
#         self.val2=b
#     def addition(self):
#         print("addition= ",self.val1+self.val2)
#     def substraction(self):
#         print("substration=",self.val1-self.val2)
#     def powerof(n):
#         print("powerof val1=",self.val1**n)
#         print("powerof val2=",self.val2**n)

# c1=Calculation(12,23)
# # print(c1.val1)
# c1.addition()
# c1.substraction()
# c1.powerof(2)

#wap where student is created for storing student name,and marksfrom two subject in an object.
# define methods for calcutating total  marks and average ,marks of each student

class students:
    def __init__(self,nm,m1,m2):
        self.name=nm
        self.mark1=m1
        self.mark2=m2
    def total_mark(self):
        print(f"{self.name} has total score of,{self.mark1+self.mark2}")
    def avg_score(self):
        print(f"{self.name} has average score of ,{(self.mark1+self.mark2)/2}")
        
s1=students( "ajith",23,45)
print(s1.name)
print(s1.mark1)
print(s1.mark2)
s1.avg_score()
s1.total_mark()

s2=students("rahul",22,44)
s2.avg_score()
s2.total_mark()