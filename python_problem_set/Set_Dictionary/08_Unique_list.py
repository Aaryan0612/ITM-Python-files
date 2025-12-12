raw_input = input("Enter numbers with duplicates (e.g., 1 2 2 3): ").split()
numbers = list(map(int, raw_input))

unique_numbers = set(numbers)

print(f"Original List: {numbers}")
print(f"Unique Elements: {unique_numbers}")