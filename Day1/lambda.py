# a function in python without any name is a lambda function.
# we can specify any no. of parameter
# only one expression, a result of expression can be assigned to a variable.
# when we need a short function or only for two to three time, we use lambda function
#  also known as anonymous function, nameless function

# c = lambda a,b:a+b
#
#
# print(c(10,20)) #30

a = lambda x: x**2
print(a(5))  # 25


c= lambda x: 'yes' if x>5 else 'No'
print(c(7))  #yes

d = lambda a, b : a + b
print(d(10,20))     #30
