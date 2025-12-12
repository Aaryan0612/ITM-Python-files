text = input("Enter a string: ").lower()

# [::-1] creates a reversed copy
if text == text[::-1]:
    print("It is a Palindrome.")
else:
    print("It is NOT a Palindrome.")