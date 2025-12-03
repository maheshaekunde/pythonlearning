# 1. Movie Ticket Booking System
# Create a program that shows a list of movies with ticket prices.
# Ask the user to choose a movie and number of seats.
# Calculate the total cost.
# If the movie doesn't exist, show an error message.

movies={
    "back_panther": 200,
    "superman": 250,
    "spiderman": 150,
    "batman": 300,
}
print("Welcome to the show!! \nwe are currently running below movies:")
for m, p in movies.items():
    print(f"{m}: Rs.{p}")

movie=input("Enter movie name::")
num = int(input("Enter number of seats::"))
total_seats= 10
total_avail_seat = total_seats - num
total_amount = 0
flag = True
while flag:
    if total_avail_seat > 0:
        if movie in movies:
            for i in range(1, num):
                total_amount = total_amount + movies[movie]
            print(f"Your movie:{movie} and total amount will be {total_amount}Rs.")
            flag = False
        else:
            print(f"Sorry!Currently this movie:{movie} is not available, Please select movie from list..")
    else:
        print(f"Sorry!! currently we have only {total_avail_seat} seats available..")
        flag = False
