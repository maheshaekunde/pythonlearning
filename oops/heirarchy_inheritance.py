# single parent multiple childs

class A:        #defining single parent
    a =5
    def sample_a(self):
        print("Inside the sample_a method of class A")

class B(A):     # child of class A
    b = 10
    def sample_b(self):
        print("Inside the sample_b method of class B")

class C(A):     # child of class A
    c = 15
    def sample_c(self):
        print("Inside the sample_c method of class C")

class D(A):     # child of class A
    d = 20
    def sample_d(self):
        print("Inside the sample_d method of class D")