# Generator is type of function. which returns generator object in iterations.
# yield can use multiple times
# whenever u call next yield value of next comes


# def sample_gen():       # up to this normal function
#     yield 9                 #yeild used to convert into generator function
#     yield 1
#     yield 2
#     yield 5
#
# obj=sample_gen()
#
# print(next(obj))  #9     #take first yield value 9
#
# print(next(obj))  #1      #take second yield value 1

#same for other values also.


# for continues yield values

# def sampl_gen(x):
#     i = 1
#     while i<=x:
#         yield i
#         i=i+1
#
# obj=sampl_gen(5)
# print(next(obj))    #1
# print(next(obj))    #2
# print(next(obj))    #3
# print(next(obj))    #4
# print(next(obj))    #5
# print(next(obj))    #error:StopIteration
# print(next(obj))


# Here's a generator that generates Fibonacci numbers:
# def fibonocci_generator():
#     a,b=0,1
#     while True:
#         yield a
#         a,b=b,a+b
#
# gen=fibonocci_generator()
#
# for i in range(10):
#     print(next(gen))

