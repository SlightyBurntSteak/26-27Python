# Constants
WIDTH_OF_PAPER = 8.5
HEIGHT_OF_PAPER = 11

from math import sqrt

a = WIDTH_OF_PAPER ** 2
b = HEIGHT_OF_PAPER ** 2
c = sqrt(a + b)


# Print
print("Perimeter of paper:", 2 * (WIDTH_OF_PAPER + HEIGHT_OF_PAPER))
print("Diagonal of paper:", c)
