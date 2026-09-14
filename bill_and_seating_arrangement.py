print("Welcome to The Happy Plate!")

# Customer Arrives
name = input("Please enter your name: ")
guests = int(input("How many guests are dining today? "))

# Recursive Seating Function
def seating_arrangements(guests):
    """Calculates the number of seating arrangements for guests."""

    # Base case
    if guests == 0 or guests == 1:
        return 1

    # Recursive case
    else:
        return guests * seating_arrangements(guests - 1)

print("\nFunction explanation:")
print(seating_arrangements.__doc__)

# Display results for different guest counts
print("\nSeating arrangement examples:")
print("1 guest:", seating_arrangements(1))
print("2 guests:", seating_arrangements(2))
print("3 guests:", seating_arrangements(3))
print("5 guests:", seating_arrangements(5))

# Customer's seating
if guests == 0:
    print("\nThere are no guests, so no seating arrangement is needed.")
else:
    print("\nLet's find you a table!")

    print("Your group can be seated in",
          seating_arrangements(guests), "different ways!")

    print("\nYour table is ready. Enjoy your meal!")

    input("Press Enter when you have finished eating...")

    # Cashier Section
    print("\nTime for the bill!")

    bill = int(input("Cashier, enter the food bill: "))

    print("\nPlease pass the screen to the customer.")

    # Customer Section
    tip = int(input("What percentage would you like to tip? "))

    # Bill function
    def total_bill(bill_amount, tip_perc):
        tip_amount = bill_amount * tip_perc / 100
        total = bill_amount + tip_amount

        print("\nYOUR FINAL BILL")
        print("Food bill:", bill_amount)
        print("Tip:", tip_amount)
        print("Final bill:", total)

    # Calling the function
    total_bill(bill, tip)

    print("\nThank you,", name, "!")
    print("We hope you enjoyed your meal at The Happy Plate!")