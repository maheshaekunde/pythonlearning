'''overloading: giving same function/method in single class'''
'''Two or more methods have the same name but different numbers of parameters or different types of parameters,
 or both. T'''

class A:
    a = 9
    def sample_a(self):
        print("inside sample_a for class A")

    def sample_a(self): #creating same function/methode
        print("inside sample_a for class A duplicate")

# obj=A()
# obj.sample_a()  #inside sample_a for class A duplicate
''' it will print latest function/method values'''
'''Overloading is not possible in python directly'''

class B:
    def sample_b(self,a=None,b=None):
        if a!=None and b!=None:
            print(a+b)
        elif a!=None:
            print(a)
        else:
            print("No arguments passed")

'''single functions can use in different forms'''
obj_b=B()
obj_b.sample_b()        #No arguments passed
obj_b.sample_b(9)       #9
obj_b.sample_b(5,15)    #9
'''here we have used methode/function 3 times in different forms is nothing but OVERLOADING'''
