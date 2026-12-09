actualFloor = 0;

# if <conditional>:
#       Run this code
# else:
#       Run this code
#

floor = (int(input("Enter your floor:")))
# if floor > 13 :
#     actualFloor = floor - 1
# else : actualFloor = floor
# print("You are actually on floor: ", actualFloor)

print("\n\nCondtiional Expressions")

actualFloor = floor - 1 if floor > 13 else floor
print("You are actually on floor: ", actualFloor)
