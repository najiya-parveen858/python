# class Laptop:
#     #members
#     #members variables
#     ram=4
#     rom=256
#     processor="intel i3"

#     #methods /member methods
#     def booting(self):
#         print("Laptop booting.....")


#  #default constructor
#     def __init__(self):
#         print("constructor++++++++++++")
# hp=Laptop() # construct calling
# hp.booting()



class Laptop:
    #parameters constructor
    def __init__(self,ro,ra,pr):
        self.rom=ro
        self.ram=ra
        self.processor=pr
        

    def booting(self):
        print(self)
        print("booting............."+self.processor)


dell=Laptop(4,128,"intel i3")

# print(dell.rom)
# print(dell.ram)
# print(dell.processor)


dell.booting()
print(dell)

hp=Laptop(8,256,"intel i5")

# print(hp.rom)
# print(hp.ram)
# print(hp.processor)
hp.booting()
