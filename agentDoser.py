# Kohl Goodfellow
#### Program where a made up agent is on a mission, and I print information about said agent into the python console.
# Agent Name: Demarcus Garcias

# --------------------------------------
# Variables
agentFirst = "Demarcus"
agentLast = "Garcias"
agentNumber = 777
clearanceText = " 5 " 
missionCity = "Arizona City"
missionNote = "The mission is to infiltrate into Trater Joes HQ located in " + missionCity + " and steal their hashbrown recipe. " + missionCity + " is where the famous recipe is kept locked up"
unicodeSymbol = "\u00A9" # copyright symbol

# ----------------------------------------
# Title and Banner
title = "TOP SECRET AGENT DOSER"
banner = "#" * (len(title) + 15)
print(banner + "\n "+ title + "\n" + banner)
# ----------------------------------------
# Code Name & Email
print("\n")
codeName = agentLast.upper() + "-" + str(agentNumber)  
print("Agent Name:          " + agentFirst + " " + agentLast)
print ("Code Name:           " + codeName)
agentEmail = agentFirst.lower() + "." + agentLast.lower() + "@agency.gov"
print("Email:               " + agentEmail)
print("\n")

# Initials
print("Initials:            " + agentFirst[0] + agentLast[0])
print("Last Letter of last name:  " + agentLast[-1])
print("Code Name middle Letter:   " + codeName[len(codeName) // 2])

# Convert clearanceText to an integer 
clearanceLevel = int(clearanceText)
print("\n")
print("Clearance Level:     " + str(clearanceLevel) + "  ||  Next Clearance Level:    " + str(clearanceLevel + 1))

# Incryptings the initials using ord() and chr()
firstCode = ord(agentFirst[0])
nextLetter = chr(firstCode + 1)

initialsCode = (ord(agentFirst[0]) + 1) + (ord(agentLast[0]) + 1)
encryptedInitials = chr(ord(agentFirst[0]) + 1) + chr(ord(agentLast[0]) + 1)

print("Initial Code:             " + str(initialsCode))
print("Encrypted Initials:       " + encryptedInitials)
print("\n")
# Print the mission note but REDACT it first
missionNote = missionNote.replace(missionCity, "REDACTED")
print("Mission:             " + missionNote)
print("\n")
# File path for saving the agent's information
print("File:                C:\\Agency\\" + codeName + ".txt")

print("Status:              ACTIVE")
print("Review:              PENDING")
# Print the copyright symbol and the banner again
print(unicodeSymbol + " Classifed " + unicodeSymbol + "        (symbol code: U+00A9)")
print(banner)






