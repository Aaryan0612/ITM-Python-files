original = {'A': 1, 'B': 2, 'C': 3}

# Swap k and v
reversed_dict = {v: k for k, v in original.items()}

print(f"Original: {original}")
print(f"Reversed: {reversed_dict}")