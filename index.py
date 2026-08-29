def calculate_change(amount_due, amount_recieved):
    return amount_recieved - amount_due
print("Welcome to the snack vending machine!")
print("Please enter the coins of 1,5,10 to pay for your snack.")
total_inserted = 0
coins_inserted = 0
snack_amount = 15
while True:
    coin = int(input("Insert the coin of 1,5 or 10:"))
    if coin != 1 and coin!= 5 and coin != 10:
        print("Invalid coin.")
    else:
        total_inserted += coin
        coins_inserted += 1
        print(f"Total amount inserted so far: {total_inserted}")
        if total_inserted >= 15:
            print(f"Total amount inserted: {total_inserted}")
            break
change = calculate_change(snack_amount, total_inserted)
if change == 0:
    pass
else:
    print(f"Your change is: {change}")
print("Purchase Summary:")
print(f"Total amount inserted so far: {total_inserted}")
print(f"Total amount of snacks purchased:{snack_amount}")
print(f"Total number of coins inserted so far: {coins_inserted}")
print(f"Total change returned: {change}")
print("Thank you for your purchase!")