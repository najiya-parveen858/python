class Laptop:
    #members
    #members variables
    ram=4
    rom=256
    processor="intel i3"

    #member/memer methods
    def booting(self):
        print("Laptop booting.....")

dell=Laptop()      #object creation/instanciation
print(dell.ram)
print(dell.rom)
print(dell.processor)
dell.booting()

hp=Laptop()
print(hp.ram)
print(hp.rom)
print(hp.processor)
hp.booting