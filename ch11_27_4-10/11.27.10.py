

# Psuedocode:
# INPUT COST, MILES, GAS, MILES PER GALLON, and RESALE
# total would be 0 at the start
# total - cost
# miles * 5 (years)
# total - (miles / miles per gallon ) * 5 (years)
# total + resale (how much you gain back from selling)
# OUTPUT total

# Test Values:
# cost = 5000
# miles = 1000
# gas = 5
# milesGallon = 25
# resale = 3000

# -- INPUTS
cost = float(input("Cost of new car:                        "))
miles = int(input("Estimated Miles per year:               "))
gas = float(input("Estimated Gas price:                    "))
milesGallon = float(input("Miles per gallon:                       "))
resale = float(input("Estimated resale value after 5 years:   "))
years = 5 # just so its easier to know what the 5 means
total = 0 # money added up


# -- CALCULATIONS
total = total - cost
miles = miles * years # 5000
total = total - ((miles / milesGallon) * 5) # Now 6000 because 1000 added
total = total + resale 

# -- OUTPUT
print("\n\nIt would cost you $%.2f" % total)
