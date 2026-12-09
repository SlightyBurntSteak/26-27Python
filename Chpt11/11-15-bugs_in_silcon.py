#
# Section xx.xx - Title here
# 
# ---- The Pentium FDIV test (1994) ------------
# Mathmatically this is exactly 0
# A correct processor gives 0; the flawed Pentium returned 256.
x = 4195835
y = 3145727
result = x - (x / y) * y
print("4195835 - (4195835 / 3145727) * 3145727", result)
print("Fortmatted to 2 places: %.2f" % result)

# --- Normal roundoff is NOT a hardware bug ------------
# These tiny errors happen on every correct processor, because most decials have no exact binary form (see Common Error 11.2.1)
print(0.1 + 0.2) # 0.30000000000000004
print("%.2f" % (0.1 + 0.2)) # 0.30
print(4.35 * 100) # 434.9999999999999994, not 435


# ---- Scale of the problem --------------------
print("\n\nScale of the problem")
REPLACEMENT_COST = 475000000  # dollars Intel spent replacing chips
print("Intel's replacement cost: $%d" % REPLACEMENT_COST)
print("In millions: $%.0f million" % (REPLACEMENT_COST / 1000000))