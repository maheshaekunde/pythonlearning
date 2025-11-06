##--------------- Polymorphism----------------------
# shape--> circle, rectangle,square...
# poly=many, morphism= forms,    polymorphism= many forms.
# Polymorphism defines the ability to take different forms.
# Polymorphism in Python allows us to define methods in the child class with the same name as
#     defined in their parent class.

# Ex 6: Overriding methods: Same methods names in child class as same in parent class.
# class A:
#     def m1(self):
#         print("This is m1 method from class A...")
# class B(A):
#     def m1(self):
#         print("This is m1 method from class B...")
#         super().m1()    # to invoke m1 method from class A(parent)
#
# b_obj=B()
# b_obj.m1()  #This is m1 method from class B...
# #After super().m1()     #This is m1 method from class A...



# Ex 7:
# class A:
#     a,b=10,20
#
# class B(A):
#     i,j=100,200     #Class variables
#     def m(self,x,y):        #local variable
#         print(x+y)
#         print(self.i+self.j)    #calling class variable by self.
#         print(self.a+self.b)    #calling class variables from class A
#
# b_obj=B()
# b_obj.m(1000,2000)
#
# # Output:
# # 3000
# # 300
# # 30


# Ex 8: Overriding variables.
# class Parent:
#     name="Scott"
#
# class Child(Parent):
#     name="John"     #overriding the variable name
#
# c_obj=Child()
# print(c_obj.name)       #John


# Ex 9: Overriding methods.
# class Bank:
#     def rateofinterest(self):
#         return 0
#
# class Xbank(Bank):
#     def rateofinterest(self):
#         return 10
#
# class Ybank(Bank):
#     def rateofinterest(self):
#         return 12
#
# xobj=Xbank()
# print(xobj.rateofinterest())     #10
#
# yobj=Ybank()
# print(yobj.rateofinterest())     #12


# Ex 10: Overloading(Polymorphism)
# class Human:
#     def sayhello(self,name=None):
#         if name is not None:
#             print("Hello"+ name)
#         else:
#             print("Hello Only")
#
# h=Human()
# h.sayhello("scott")     #Helloscott
# h.sayhello()            #Hello Only


# Ex 11: Overloading(Polymorphism)
# Python does not support traditional method overloading found in languages like Java or C++. However, you can achieve similar functionality by using default arguments or by checking the types and numbers of arguments manually within the method.

#Function overloading allows a class to have more than one method having the same name, if their parameter lists
#   are different. This means you can create multiple functions with
#       the same name but different signatures (different numbers or types of parameters).

class Calculation():
    def add(self,a=0,b=0,c=0):
        print(a+b+c)


calobj=Calculation()
calobj.add()                     # 0
calobj.add(10,20)               # 30
calobj.add(100,200,300)         # 600
