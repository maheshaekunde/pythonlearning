# ex 1:
# global_variable=20  #Variables which are declared outside function
# def func():
#     local_var=10   # variables which are declared inside the function
#     print(local_var)
#     print(global_variable)
#
# func()

# ex 2:
# global_variable=20
# def func():
#     local_var=10
#     print(local_var)
#
# func()      #10
# print(global_variable)  #20 -- this will print variable which is outside the function.


# ex 3:
# xy=200
# def func():
#     global xy           #if same name of variable we should mention global
#     xy=100
#     print(xy)
#
# func()      #100
# print(xy)     # 100       #if we print global variable then it will consider local variable as global variable.


# ex 4:
# gv=200
# def func():
#     global gv           #if same name of variable we should mention global
#     xy=100
#     print(xy)
#     print(gv)
#
# func()      #100
# print(gv)  # 200


# ex 5:
# x=100
# def cool():
#     global x
#     x=500
#     print(x)
#
# cool()      #500
# print(x)        #500

# ex 6:
# def cool():
#     global x
#     x=100
#     print(x)
#
# cool()      #100
# print(x)        #100