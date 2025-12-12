d1 = {'a': 10, 'b': 20, 'c': 30, 'd': 50}
d2 = {'x': 20, 'y': 30, 'z': 40, 'w': 50}

# Problem 7: Common Values
# set(d1.values()) -> {10, 20, 30, 50}
common_vals = set(d1.values()) & set(d2.values())
print(f"Common values between dicts: {common_vals}")

# Problem 8: Unique Values across items
# Combine all values then make a set
all_unique = set(d1.values()) | set(d2.values())
print(f"Total unique values count: {len(all_unique)}")