# Efficient one-liner input for a list
print("Enter 10 numbers separated by space:")
nums = list(map(int, input().split()))

# set(nums) removes duplicates, then we convert back to list and sort
unique_nums = sorted(list(set(nums)))

if len(unique_nums) < 2:
    print("Not enough unique numbers to find the second largest.")
else:
    # Index -1 is largest, -2 is second largest
    print(f"Second Largest: {unique_nums[-2]}")