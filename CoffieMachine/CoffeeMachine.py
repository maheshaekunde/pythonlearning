# MANU = {
#     "espresso": {
#         "ingredients": {
#             "water": 50,
#             "coffee": 18,
#         },
#         "cost": 1.5,
#     },
#     "latte": {
#         "ingredients": {
#             "water": 200,
#             "milk": 150,
#             "coffee": 24,
#         },
#         "cost": 2.5,
#     },
#     "cappuccino": {
#         "ingredients": {
#             "water": 250,
#             "milk": 100,
#             "coffee": 24,
#         },
#         "cost": 3.0,
#     }
# }
#
#
# profit = 0
# resources = {
#     "water": 300,
#     "milk": 200,
#     "coffee": 100,
# }
#
# def is_resource_sufficient(ordered_ingredient):
#     for item in ordered_ingredient:
#         if ordered_ingredient[item] >= resources[item]:
#             print(f"Sorry there is not enough {item}.")
#         return False
#     return True
#
#
#
# is_on = True
# while is_on:     #The prompt should show every time action has completed, e.g. once the drink is dispensed. The prompt should show again to serve the next customer.
#     choice = input("What would you like? (espresso/latte/cappuccino):")
#      # For maintainers of the coffee machine, they can use “off” as the secret word to turn off the machine. Your code should end execution when this happens.
#     if choice.lower() == "off":
#         is_on = False
#     # When the user enters “report” to the prompt, a report should be generated that shows the current resource values.
#     elif choice.lower() == "report":
#         print(f"Water: {resources['water']}ml")   #f = to put variable into string
#         print(f"Milk: {resources['milk']}ml")
#         print(f"Coffee: {resources['coffee']}g")
#         print(f"Money: ${profit}")
#     else:
#         drink= MANU[choice]
#         if is_resource_sufficient(drink["ingredients"])