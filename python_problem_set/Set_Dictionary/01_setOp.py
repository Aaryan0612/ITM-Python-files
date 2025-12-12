print("--- Set Operations ---")
# Input two sets of numbers separated by space
set1 = set(map(int, input("Enter Set A (e.g., 1 2 3): ").split()))
set2 = set(map(int, input("Enter Set B (e.g., 3 4 5): ").split()))

print(f"Union (A | B): {set1 | set2}")         # All unique elements
print(f"Intersection (A & B): {set1 & set2}")  # Common elements
print(f"Difference (A - B): {set1 - set2}")    # Elements in A but not in B
print(f"Difference (A - B): {set2 - set1}")    # Elements in B but not in A