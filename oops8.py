# from abc import ABC,abstractmethod

# class AbstractExample(ABC):
#     @abstractmethod
#     def show(self):
#         pass
#     @abstractmethod
#     def exhibit(self):
#         pass
#     def display(self):
#         print("abstract class method")

# ob=AbstractExample()
# ob.display()


# class child(AbstractExample):
#     def add(self,a,b):
#         print(a+b)
#     def show(self):
#         print("absract method show implementation in child")
#     def exhibit(self):
#         print("absract method exhibit implementation in child")

# c=child()
# c.add(10,20)


from abc import ABC,abstractmethod
class vehicle(ABC):
    @abstractmethod
    def accelerate(self):
        pass
    @abstractmethod
    def breaking(self):
        pass

    
class car(vehicle):
    tyre=4
    fuel="petrol"
    seats=5
    def steering(self):
        print("car is moving")
    def accelerate(self):
        print("car moves fast")
    def breaking(self):
        print("car stops")

c1=car()
c1.steering()
c1.accelerate()
c1.breaking()