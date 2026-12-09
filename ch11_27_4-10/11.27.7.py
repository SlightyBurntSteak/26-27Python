radius = float(input("Enter the radius of a circle: "))

from math import pi, sqrt

# Circle
area = pi * (radius ** 2)
circumfrence = (2 * pi) * radius

# Sphere
volume = (4 / 3) * pi * (radius ** 3)
surfaceArea = 4 * pi * (radius ** 2)

print("--------------- Circle ----------------")
print("Area:               %.6f" % area)
print("Circumfrence:       %.6f" % circumfrence)
print("--------------- Sphere ----------------")
print("Volume:             %.6f" % volume)
print("Surface Area:       %.6f" % surfaceArea)

