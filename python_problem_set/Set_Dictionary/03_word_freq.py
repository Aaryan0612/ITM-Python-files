text = input("Enter a paragraph: ").lower()
# Remove punctuation (simple approach) and split
words = text.replace('.', '').replace(',', '').split()

freq_dict = {}
for word in words:
    freq_dict[word] = freq_dict.get(word, 0) + 1

print("\n--- Word Frequencies ---")
for word, count in freq_dict.items():
    print(f"'{word}': {count}")