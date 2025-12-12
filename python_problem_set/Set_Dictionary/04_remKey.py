my_dict = {"a": 1, "b": 2, "c": 3}
print(f"Original: {my_dict}")

key_to_remove = input("Enter key to remove (a, b, c): ")
# None avoids error if key is missing
removed_val = my_dict.pop(key_to_remove, None) 

if removed_val is not None:
    print(f"Removed {key_to_remove}. New Dict: {my_dict}")
else:
    print("Key not found.")