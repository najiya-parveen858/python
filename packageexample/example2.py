from tkinter import ACTIVE
from multiprocessing import set_executable


from mutidispatch import dispatch

from example1 import factorial
from example1 import display







import example1

# num=12
# res=example1.factorial(12)
# print(res)
# example1.display(res)

# --------------------------------
# num=12
# import example1 as ex
# res=ex.factorial(12)
# ex.display(res)

# --------------------------------
num=12
# from example1 import facrotial ,display
from example1 import *
res=factorial(12)
display(res)
