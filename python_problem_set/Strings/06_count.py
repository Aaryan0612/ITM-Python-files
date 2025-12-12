text = input("Enter a string: ").lower()
target = input("Enter character to find: ").lower()

count = text.count(target)
print(f"The character '{target}' appears {count} times.")
