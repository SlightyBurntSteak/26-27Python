# Kohl Goodfellow
# A program to calculate pizza slices and prices


# Jordan
# organizer = "Jordan"
# numGuest = 23
# sliceGuest = 3
# pricePerPizza = $12.99
# cashPaid = $ 140
# slices = 23 * 3 = 69
# leftover slices = 5
# pizzas: 9
# Subtotal:        116.91
# Tax (8٪):        9.35
# Total:           126.26
# Paid:            $140
# Change:          $13.74  
# Give Back: 13 Dollars, 2 Quarters,  2 Dimes, 0 Nickels, 4 Pennies


# My Scenerio
# organizer = "Eggo"
# numGuest = 4
# sliceGuest = 6
# pricePerPizza = $15
# cashPaid = $50
# slices = 4 * 6 = 24
# leftover slices = 0
# pizzas: 3
# Subtotal:        15.00
# Tax (8٪):        1.20
# Total:           16.20
# Paid:            50.00
# Change:          33.80  
# Give Back: 33 Dollars, 3 Quarters,  1 Dimes, 0 Nickels, 0 Pennies

# Contstants
SLICES_PER_PIZZA = 8
TAX_RATE = 0.08
PENNIES_PER_DOLLAR = 100
PENNIES_PER_QUARTER = 25
PENNIES_PER_DIME = 10
PENNIES_PER_NICKEL = 5



# Inputs
organizer = input("Enter the Organizer: ")
numGuest = int(input("Enter the number of guests: "))
sliceGuest = int(input("Enter the slices per guests: "))
pricePerPizza = float(input("Enter the price of a pizza: "))
cashPaid = int(input("Enter the total cash paid (in whole dollars): "))

totalSlice = numGuest * sliceGuest

totalPizzas = totalSlice // SLICES_PER_PIZZA

remainingSlices = totalSlice % SLICES_PER_PIZZA 
if remainingSlices > 0: # cant buy individual slices
    totalPizzas = totalPizzas + 1




subTotal = pricePerPizza * PENNIES_PER_DOLLAR # Puts it in cents

tax = subTotal * TAX_RATE
total = subTotal + tax

change = (cashPaid * PENNIES_PER_DOLLAR) - total

# Change in dollars and coins
changeDollars = change // PENNIES_PER_DOLLAR
changeCoins = change % PENNIES_PER_DOLLAR

changeQuarters = changeCoins // PENNIES_PER_QUARTER
changeCoins = changeCoins % PENNIES_PER_QUARTER

changeDime = changeCoins // PENNIES_PER_DIME
changeCoins = changeCoins % PENNIES_PER_DIME

changeNickel = changeCoins // PENNIES_PER_NICKEL
changeCoins = changeCoins % PENNIES_PER_NICKEL



print("\n\nOrganizer name:  ", organizer)
print("Number of Guests:", numGuest)
print("Slices per Guest:", sliceGuest)
print("Price per Pizza:  " + "$" + str(pricePerPizza))
print("Cash paid:        " + "$" + str(cashPaid))

print("\nPIZZA PARTY PLAN FOR", organizer.upper()) 
print("==================================")
print("Guests:          ", numGuest)
print("Slices Needed:   ", totalSlice)
print("Pizzas to order: ", totalPizzas)
print("Leftover Slices: ", remainingSlices)



print("----------------------------------")
print("Subtotal:        %.2f" % (subTotal / 100))
print("Tax (8٪):        %.2f" % (tax / 100))
print("Total:           %.2f" % (total / 100))
print("Paid:            %.2f" % cashPaid)
print("Change:          %.2f  " % (change / 100))

print("\n\nGive Back:", int(changeDollars), ", Dollars", int(changeQuarters), ", Quarters", int(changeDime), ", Dimes", int(changeNickel), ", Nickels", int(changeCoins), "Pennies")

# Questions

# 1. Total | 126.26|
# 2. Its easier to convert back later instead of converting first
# 3. It always rounds up because the remainer of 1 or more slices needs to come from another pizza. it gives 9 pizzas for 69 and 72 slices, and 10 for 73 slices.
# 4. Skip since we didnt need to do it
# 5. It overflowed the number to 8-bit intiger limit, python can process things better and hold more values







