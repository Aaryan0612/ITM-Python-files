sentence = input("Enter a sentence: ")
words = sentence.split()

# Finds the word where len(word) is highest
longest = max(words, key=len)

print(f"Longest word is: '{longest}' (Length: {len(longest)})")