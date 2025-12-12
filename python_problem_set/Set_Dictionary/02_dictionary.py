# Creating the dictionary
students = {
    "Rohan": 85,
    "Alya": 92,
    "Vikram": 78,
    "Simran": 95,
    "Karan": 88
}

# Pythonic way to find the key with maximum value
topper = max(students, key=students.get)
highest_marks = students[topper]

print("--- Class Result ---")
print(f"Topper is {topper} with {highest_marks} marks.")