raw_list = [10, 20, 20, 30, 40, 10, 50]
clean_list = []

for item in raw_list:
    if item not in clean_list:
        clean_list.append(item)

print(f"Original: {raw_list}")
print(f"Without Duplicates: {clean_list}")