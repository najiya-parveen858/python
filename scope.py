a=[1,2,3] #global; variable
# def fun():
#    print("fromm fun: ",a)
# fun()
  

for i in a:
   print(i)

if True:
  print("from if: ",a)


# def fun():
  a=[1,2,3] #local variable
#    print("fromm fun: ",a)
# fun()
  

for i in a:
   print(i)
   
if True:
  print("from if: ",a)

  
  def fun():
        a=10
        print(a)
fun()
print(a)

if True:
   print(a)
  
  
def fun():
        global a
        a=10
        print(a)
fun()
print(a)

if True:
   print(a)