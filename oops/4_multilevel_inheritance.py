class A:
    a=15        #class variable/functions
    def sample_a(self):     #method
        print("Inside sample_a method of class A")

class B(A):     #B is child of A, B acquire the properties of A
    b=20
    def sample_b(self):
        print("Inside sample_b method of class B")

class C(B):     #C is child of B, C acquire the properties of B
    c=5
    def sample_c(self):
        print("Inside sample_c method of class C")

obj_b=B()   #creating single object for class A and class B
print(obj_b.a)  #calling function
print(obj_b.b)  #calling function
obj_b.sample_a()    #calling method
obj_b.sample_b()    #calling method



