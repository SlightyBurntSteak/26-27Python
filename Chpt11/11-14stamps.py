#
# Section 11.14 - Worked Example: Computing the Cost of Stamps
# A stamp machine takes dollar bills, gives first-class stamps,
# and returns the change as penny stamps;
# 
# The 7-step process: 
# 1. Understand the problem: inputs = 
# 2. Work an example by hand: 
#       $1.00 with 49-cent stamps
#       100 // 49 = 2 first-class stamps
#       100 - 2 * 49 = 2 penny stamps
# 3. Psuedocode:
#       Read the number of dollars from the user
#       Convert dollars to pennies (dollars * 100)
#       First-class stamps = pennies // stamp price
#       Change = pennies - first-class stamps * stamp price
#       Print the number of first-class stamps 
#       Print the number of penny stamps (the change)
# 4. Variables and constants: all integers (we use // and %)
#       The book uses 40 cent stamps. Create a constants for the things we do know
FIRST_CLASS_STAMP_PRICE = 49 # CENTS
PENNIES_PER_DOLLAR = 100

# 5. Turn psuedo code into Python
dollars = int(input("Enter number of dollars: "))

firstClassStamps = PENNIES_PER_DOLLAR * dollars // FIRST_CLASS_STAMP_PRICE
change = PENNIES_PER_DOLLAR * dollars - firstClassStamps * FIRST_CLASS_STAMP_PRICE
# 6. Add input and output
# 7. Put it together and test with the hand example
print("----------------------------------------------")
print("First class stamps: %12d" % firstClassStamps)
print("Penny stamps:       %12d" % change)
print("----------------------------------------------")
