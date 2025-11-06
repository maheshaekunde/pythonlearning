# Arithmetic operator
# a=5
# b=2
#
# print(a+b)      # addition  7
# print(a-b)      # substration    3
# print(a/b)      # division   2.5
# print(a//b)     # return quotient value 2
# print(a%b)      # return reminder     1 (% = modulus)
# print(a**b)     # exponent  25


# Normal Division (/):

# 10/3 = − 3.3333
# −10/3=−3.3333  If we were using normal division (/), the result would be -3.3333.
#
# Floor Division (//):
#
# The // operator rounds down to the nearest smaller integer.
# The next smallest integer below -3.3333 is -4, not -3 (because -4 is smaller than -3).
# So, -10 // 3 results in -4.


#Relational operator/comparision        >, <, >=,<= ,!=, ==
# return a boolean values
# a=5
# b=10
#
# print(a>b)      #False
# print(a<b)      #True
# print(a>=b)     #False
# print(a<=b)     #True
# print(a!=b)     #True
# print(a==b)     #False


# Logical Operators:  and, or, not
a= True
b= False

print(a and b)      #False
print(a or b)       #True
print(not a)        #False


# a or b → 10 or 5
# The or operator checks a first:
# 10 is truthy (since any nonzero number is truthy).
# Since or returns the first truthy value, it stops and returns 10, without checking b.

# a and b → 10 and 5
# Since 10 is truthy, Python moves to check b (the second operand).
# b (which is 5) is also truthy, so the and operator returns the last checked value, which is 5.

a = 0
b = 5
print(a and b) #0

print(a or b)  #5