# ex 1: Single Inheritance: single parent single child
# class A:
#     def m1(self):
#         print("this is m1 method from class A...")
#
# class B(A):             #B is child class of class A
#     def m2(self):
#         print("this is m2 method from class B...")
#
# b_obj=B()
# b_obj.m1()      # this is m1 method from class A...
# b_obj.m2()      # this is m2 method from class B...


# ex 2: Single Inheritance:

# class A:
#     x,y=10,20       #class variables
#     def m1(self):   # method
#         print(self.x+self.y)      #converting into local variable
#
# class B(A):
#     a,b=200,100
#     def m2(self):
#         print(self.a-self.b)      #converting into local variable
#
# b_obj=B()
# b_obj.m1()  #30
# b_obj.m2()  #100


# Ex 3: Multilevel Inheritance: parent>>child1(parent2)>>child2(parent3)>>child3
# class A:
#     a,b=200,100
#     def m1(self):
#         print(self.a+self.b)
# class B(A):       # B is child of class A
#     x,y=50,20
#     def m2(self):
#         print(self.x-self.y)
# class C(B):       # C is child of class B
#     p,q=15,5
#     def m3(self):
#         print(self.p*self.q)
#
# c_obj=C()
# c_obj.m1()  #300
# c_obj.m2()  #30
# c_obj.m3()  #75


# Ex 4: Hierarchy Inheritance: Single parent multiple child.
# class A:
#     a,b=10,20
#     def m1(self):
#         print(self.a+self.b)
# class B(A):       # B is child of A class
#     x,y=20,30
#     def m2(self):
#         print(self.x-self.y)
# class C(A):       # C is child of A class
#     p,q=10,15
#     def m3(self):
#         print(self.p*self.q)
#
# b_obj=B()
# b_obj.m1()  #30
# b_obj.m2()  #-10
#
# c_obj=C()
# c_obj.m1()  #30
# c_obj.m3()  #150


# Ex 5: Multiple inheritance: Multiple parent single child:
# class A:
#     a,b=200,100
#     def m1(self):
#         print(self.a+self.b)
# class B:
#     x,y=20,10
#     def m2(self):
#         print(self.x-self.y)
#
# class C(A,B):       # C is child of class A and B
#     p,q=5,12
#     def m3(self):
#         print(self.p*self.q)
#
# c_obj=C()
# c_obj.m1()      # 300
# c_obj.m2()      # 10
# c_obj.m3()      # 60

