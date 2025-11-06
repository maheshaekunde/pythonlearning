# while loop: while loop is control statement comes in looping statements
# block of a statement which we can execute in multiple time
# while loop is used to run a block code until a certain condition is met.

# print 1 to 10 number individual
# i= 1 #Initilization
#
# while i< 10:
#     print(i)
#     i=i+1
# print("Done")

# print 1 to 10 in descending order:(10,9,8 ......1)
# i = 10
# while i>=1:
#     print(i)
#     i=i-1

# # Ex 1: WAP for loop counts down from 5 to 1 and prints each number.
# countdown=5
#
# while countdown>0:
#         print(countdown)
#         countdown=countdown-1

# Ex 2: This loop prompts the user for input until they enter either "yes" or "no."
# It validates the input to ensure it matches one of these options.

# valid_input= False
#
# while not valid_input:
# 	user_input=input("Enter 'yes' or 'no' :-")
# 	if user_input.lower() in ['yes' , 'no']:
# 		valid_input=True


# Ex 3: WAP loop calculates the sum of numbers from 1 to 10.
# total = 0
# num = 1
## while num <= 10:
# 	total = total + num
# 	num = num + 1
# print(total)

# ex 4:WAP to loop generates a random target number and asks the user to guess it.
# It provides hints and continues until the user guesses correctly.

# import random
# target_number=random.randint(1,100)
# guessed = False
#
# while not guessed:
# 	guess=int(input("Guess the number:-"))
# 	if guess == target_number:
# 		print("Correct guessed!!")
# 		guessed = True
# 	elif guess<target_number:
# 		print("Guess highter!!")
# 	else:
# 		print("Guess lower!!")

# Ex 5:This loop generates and prints the Fibonacci series until it reaches a value less than 100.
# a=0
# b=1
#
# while a<100:
#     print(a)
#     a,b=b, a + b

# Ex 6: This loop asks the user to enter a password, and it gives them three attempts to enter the correct password.
# correct_password="secret123"
# attempt=3
#
# while attempt>0:
#     user_password=input("Enter your password:-")
#     if correct_password == user_password:
#         print("Correct password")
#         break
#     else:
#         attempt=attempt-1
#         print("Incorrect password.You have only", attempt, "attempt lefts")

# Ex 7:This example generates a random password of a specified length.(password generator)
import random
import string

password_length=8
password=""

while len(password)<password_length:
    password=password + random.choice(string.ascii_letters + string.digits + string.punctuation)

print("Genrated Password:", password)

