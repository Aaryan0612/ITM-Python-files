items = [1, 2, 2, 3, 3, 3, 4]
counts = {}

for item in items:
    # get(item, 0) fetches current count or 0 if not found
    counts[item] = counts.get(item, 0) + 1

print("--- Item Frequencies ---")
for item, freq in counts.items():
    print(f"{item} appears {freq} times")