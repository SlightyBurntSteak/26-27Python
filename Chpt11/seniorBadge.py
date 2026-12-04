# Senior Badge Builder
# This program builds a printable class badge from a few pieces of data
# Not dealing with input() function yet, all data will be hard coded 


# =======================================
# STEP 1 - Store the data (string literals and numbers)
# =======================================

firstName = "Kohl"
lastName = "Goodfellow"
gradYear = 2027
program = "Computer & Information Science"
motto = "FIO - Figure it Out"
idText = " 9430 "

# =======================================
# STEP 2 - Build names with indexing, methods, and concatenation
# =======================================
fullName = firstName + " " + lastName
initials = firstName[0] + lastName[0]
lastLetter = lastName[-1]

# Username: first initial + last name all lowercase + last two digits of grad year
# gradYear: Currently and intiger, needs to be converted
yearText = str(gradYear)
username = (firstName[0] + lastName).lower() + yearText[-2] + yearText[-1]

# =======================================
# STEP 3 - Covert between numbers and strings 
# =======================================
studentId = int(idText)
badgeNumber = studentId * 10 * 7
badgeLabel = "Badge #" + str(badgeNumber)

# =======================================
# STEP 4 - Character codes with ord() and chr()
# =======================================

firstCode = ord(initials[0])
nextLetter = chr(firstCode + 1)
secretCode = chr(ord(initials[0]) + 3) + chr(ord(initials[1]) + 3)

# =======================================
# STEP 5 - Print the badge
# =======================================

title = "⭐️ Class of " + yearText + " ⭐️"
border = "=" * (len(program) + 15)
print("\n\n")
print(border)
print(title.upper())
print(border + "\n")

print("Name:     " + fullName.upper())
print("Initials: " + initials + "   Last Letter of last name: " + lastLetter + ")")
print("Username: " + username)
print("Program:  " + program)
print(badgeLabel) 
print("Motto:    \"" + motto + "\"")
print(border) 
print("Secret Code: " + secretCode + "\nCode for " + initials[0] + " is " + str(firstCode) + " next letter is " + nextLetter)
print("Saved to C:\\Badges\\" + username + ".txt")
print("The star symbol is Unicode " + str(ord("⭐️")))
print("Name length: " + str(len(fullName)) + " characters (the space counts)")
print("\n\n")

