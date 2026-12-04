## 
# Section 11.12 - Input and Output, Part1: User Input
##


# ------ Example 1: Reading Text ----------
#print("\n\n")
#first =input("Enter your first name: ")
#second =input("Enter your best friend's first name: ")
#
#initials = first[0] + "&" + second[0]
#print("Initials:", initials)

# ------ Example 2: Reading an Integer ---------

#userInput = input("How many bottles are you buying?")
#bottles = int(userInput) # "6" --> 6
#
# ------ Example 3: Reading a Float ---------
#price = float(input("Price per bottle:"))

#total = bottles * price
#print("Total price: $", total)

# ------ Example 4: Why conversion matters ---------

a = input("Type a number:")
b = input("Type another number:")
print("Without converting:", a + b)
print("After converting:", int(a) + int(b))
