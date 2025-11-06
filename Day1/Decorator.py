# A decorator is a design pattern in Python that allows a user to add new functionality to an
# Existing object without modifying its structure.
# Without touching the function, changing the behevier of function is called decorator.

def sub(a, b):
    print(a-b)

# creating decorator
def sub_dec(func):
    def inner_func(a, b):
        if a < b:
            a, b = b, a
        return sub(a, b)
    return inner_func

# sub(5,10)       #-7, but we want to +7

deco = sub_dec(sub)
deco(5, 10)