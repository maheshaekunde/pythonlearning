from abc import ABC, abstractmethod

#Abstraction in python is defined as a process of handling complexity by hiding unnecessary information from the user.
# This is one of the core concepts of object-oriented programming (OOP) languages.
class A(ABC):

    def sample_one(self):       #this is implemented function
        print("inside sample one")

    @abstractmethod     # This is not implemented function.
    def sample_two(self):
        pass

class B(A):
    def sample_two(self):
        print("This is implemented from class A")


obj=B()
obj.sample_one()        #inside sample one
obj.sample_two()        #This is implemented from class A