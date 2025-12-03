# Create a café ordering program that displays a fixed menu and lets the customer order
# multiple items. For each entered item, check if it exists in the menu—if yes,
# add it to the order list and update the total bill; if not, show an “item not available” message
# and ask whether the user wants to exit. After every valid order, ask if they want to order more.
# When the customer chooses not to continue, display the final list of ordered items and the total amount,
# then exit with a thank-you message.

from numpy.lib.function_base import append

menu= {
    "coffee": 80,
    "pizza": 100,
    "pasta": 60,
    "burger": 80,
    "salad": 40,
    "tea": 30,
}

print("Welcome to our cafe..")
print("Coffee:80rs \nPizza:100rs \nPasta:60rs \nBurger:80rs \nSalad:40rs \nTea:30rs")

# Req: if customer order any of above then we should ask for next order and if item is not available then say
# "item is not available" and we should display total amount with list of orders
total_amount= 0
order = []
flag = True
while flag:
    item = input("What would you like to order from above menu::")
    if item.lower() in menu:
        total_amount = total_amount + menu[item]
        order.append(item)
        print(f"Your order:{order} and total amount:{total_amount}")
        next_order = input("Would you like order something more?(Yes/No)::")
        if next_order.lower() == "no":
            flag= False
    else:
        print(f"Sorry!! this item:{item}, we are not serving yet! please order from above menu..")
        exit = input("would you like to exit?(Yes/No)::")
        if exit.lower()=='yes':
            print("Thank you, Visit again!!")
            flag=False