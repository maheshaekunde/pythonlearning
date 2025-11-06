
# Encapsulation: It describes the idea of wrapping data and the methods that work on data within one unit.
# This puts restrictions on accessing variables and methods directly and can prevent the accidental modification of data
class A:
    __a = 9     #making variable private to avoid accidental modification
    def __sample_private(self):     #creating private method/function.
        print("This is private function")

# '''By setter and getter we can access or change value of private variable'''
    def set_a(self,a):      # setting private variable.
        self.__a=a

    def get_a(self):
        print(self.__a) # Accessing private variable.
        self.__sample_private()  #accessing methode

obj=A()
# print(obj.__a)  #AttributeError: 'A' object has no attribute '__a'
# '''we can not use variable as its private'''
obj._A__pvt_sample() # we can access like this..or by getter and setter.


obj.get_a() #9 before set
obj.set_a(19)
obj.get_a()  #19 after set