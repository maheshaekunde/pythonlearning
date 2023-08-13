'''overriding: When you have two methods with the same name that each perform different tasks. '''
class A:
    a = 9
    def sample_a(self):
        print("Inside sample_a for class A")

class B(A):
    a = 5       #class variable name of B is same as A
    def sample_a(self): # #function name of B is same as A
        print("Inside sample_b for class B")


obj=B()
obj.sample_a()   #Inside sample_b for class B
print(obj.a)        #5
'''values of class A will replaced by value of class B this is nothing but OVERRIDING'''

