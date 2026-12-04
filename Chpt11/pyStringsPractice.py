##
# Chapter 11.8 - 11.11
# Strings, Character Values, Escape Sequences, and Unicode



# =======================================
# PART 1 - String Literals and length (11.8)
# =======================================

print("----- Part 1: String literals and length ----------")

greeting = "Hello" # double quotes
reply = 'Hi there' # single quotes
message = 'He said "Hello"' # single quotes let us use "" inside
contraction = "It's Friday" # double quotes let us use ' inside

print(greeting)
print(reply)
print(message)
print(contraction)

print(len("World!")) # 6 characters
empty = ""
print(len(empty)) # 0 
print(len(" ")) # 1 a space is not empty


# =======================================
# PART 2 - Concatenation (+) and repetition (*) (11.8)
# =======================================

print("\n----- Part 2: Concatenation (+) and repetition (*) ----------")

firstName = "Paul"
lastName = "Vile"
print(firstName + lastName)
print(firstName + " " + lastName)

equals = "=" * 30
print(equals)

print("Echo..." * 5) 
print("ab" + "cd")

# =======================================
# PART 3 - Converting between numbers and strings (11.8)
# =======================================

print("\n----- Part 3: Converting between numbers and strings ----------")

agentId = 1729
name = "Agent " + str(agentId)
print(name)

team = str(49) + "ers"
print(team)

price = float("17.29") # text --> float
count = int("42") # text --> int
print(price + 1) # 18.29
print(count + 135) # 177
print(int(" 1729 ")) #spaces are ignored
print(int("45") * float("1.5")) # 67.5
print("Hwy " + str(72))  # Hwy72

print("\nWhat if data was stored wrong?")

# print(int("x42")) # ValueError: invalid literal for int() with base 10: 'x42'

# =======================================
# PART 4 - Strings and Characters: indexing (11.8)
# =======================================

print("\n----- Part 4: Strings and Characters: indexing ----------")

# S h a y d e n
# 0 1 2 3 4 5 6
# name = input("Enter a first name: ")
first = name[0] 
second = name[1]
last = name[len(name) - 1] 
print("First:", first, "Second:", second, "Last:", last)

word = "First name?"
middle = word[len(word) // 2] # integer division   
print(middle)

# destination = "Eiffel Tower"
# print(destination[0] + " " + destination[7]) 

# -- UNICODE examples - Ctrl + Comamand + Spacevar --
print(chr(127930)) # trumpet
print(chr(9733)) # star
