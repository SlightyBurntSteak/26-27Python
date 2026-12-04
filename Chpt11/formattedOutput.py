##
# Section 11.12 - Input and Output, Part 2: Formatted Output

price = 1.2159692
quantity = 24
item = "Soda"

# --- Unformatted vs. formatted ---------
print("Unformatted:", price)
print("Formatted:    %.2f" % price)

# --- Field width: right-justified in 10 characters ------
print("[%10.2f]" % price)

# --- The three basic specifiers --------------
print("%d" % quantity)
print("%f" % price)
print("%s" % item)

# --- Several values at once: use paratheses, matched left to right ------------
total = quantity * 1.25
print("Quantity:, %d  Total: %10.2f" % (quantity, total))

# -- A neat table: left-justify labels, right-justify numbers --------
print("\n\n")
print("%-10s %10d" % ("Quantity:", 24))
print("%-10s %10.2f" % ("Prices:", price))


print("%2f" % (4.25 * 100))