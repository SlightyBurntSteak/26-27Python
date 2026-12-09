
print("\n\n=========== Vending Machine Application ===============")
# Constants
PENNIES_PER_DOLLAR = 100
PENNIES_PER_QUARTER = 25

# Input (step 6)
billValue = int(input("Enter bill value(1 = $1 bill, 5 = $5 bill etc.): "))
quatersInsert = int(input("Enter any quarters (Put 0 if None): "))
itemPrice = int(input("Enter item price in pennies: "))

# Computations 
changeDue = ((PENNIES_PER_DOLLAR * billValue) + (quatersInsert * PENNIES_PER_QUARTER)) - itemPrice
changeDue = abs(changeDue)
print(changeDue)

dollarCoins = changeDue // PENNIES_PER_DOLLAR 
changeDue = changeDue % PENNIES_PER_DOLLAR
quarters = changeDue // PENNIES_PER_QUARTER

# Output (step 6)
print("Dollar coins: %6d" % dollarCoins)
print("Quarters:     %6d" % quarters )
print("\n\n=======================================================\n\n")



