class A:
    a = 9
    def sample_a(self):
        print("Inside sample_a function of class A")

class B(A):
    b = 5
    def sample_b(self):
        print("Inside sample_b function of class b")

obj_b=B()       # we can access the all properties of class a and class b by single object
obj_b.sample_a()        #Inside sample_a function of class A
obj_b.sample_b()        #Inside sample_b function of class b
print(obj_b.a)      #9      # calling functions
print(obj_b.b)      #5      #calling functions