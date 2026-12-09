side1 = float(input("Enter the side of a rectangle:      "))
side2 = float(input("Enter the otherside of a rectangle: "))

area = side1 * side2
perimeter = 2 * (side1 + side2)

from math import sqrt
# a^2 + b^2 = c^2
diagonal = sqrt((side1 ** 2) + (side2 ** 2))

print("Area:      ", area)
print("Perimeter: ", perimeter)
print("diagonal:  ", diagonal)