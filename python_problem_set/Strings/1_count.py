text = input("Enter a string: ").lower()
vowels = "aeiou"
v_count = c_count = d_count = s_count = 0

for char in text:
    if char in vowels:
        v_count += 1
    elif char.isalpha(): # If it's a letter but not a vowel
        c_count += 1
    elif char.isdigit():
        d_count += 1
    elif char.isspace():
        s_count += 1

print(f"Vowels: {v_count}, Consonants: {c_count}")
print(f"Digits: {d_count}, Spaces: {s_count}")