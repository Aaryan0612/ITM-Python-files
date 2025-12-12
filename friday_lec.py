# print("Student marks analyzer")

# total_marks = 0
# subject_counts = 0

# while True:
#     total_marks = float(input("Enter total marks for the subject (or -1 to finish): "))
#     if total_marks == -1:
#         break
#     if total_marks < 0 or total_marks > 100:
#         print("Invalid marks, please enter a value between 0 and 100.")
#         continue
#     subject_counts += 1     
#     total_marks += total_marks

# if subject_counts == 0:
#     print("No subjects were entered.")
# else:
#     average_marks = total_marks / subject_counts
#     # print(f"Average marks across {subject_counts} subjects: {average_marks}")
#     # print("Average marks: ", round(average_marks, 2))
#     print(f"Average marks across {subject_counts} subjects: {average_marks:.2f}")

#     if average_marks >= 90:
#         print("Grade: A")
#     elif average_marks >= 80:
#         print("Grade: B")
#     elif average_marks >= 70:
#         print("Grade: C")
#     elif average_marks >= 60:
#         print("Grade: D")   
#     elif average_marks < 60:
#         print("Grade: F")
#     else:
#         print("Invalid average marks.")   


# print("Grade chart")
# grade_ranges = {
#     "A": range{"90-100"},
#     "B": range{"80-89"},
#     "C": "70-79",
#     "D": "60-69",
#     "F": "0-59"
# }

# for g in grade_ranges:
#     print(f"Grade {g}: Marks {grade_ranges[g]}")
#     start = min(grade_ranges[g])
#     end = max(grade_ranges[g])


print("Student marks analyzer")

total_marks = 0.0
subject_counts = 0

while True:
    try:
        marks = float(input("Enter total marks for the subject (or -1 to finish): "))
    except ValueError:
        print("Please enter a numeric value.")
        continue

    if marks == -1:
        break
    if marks < 0 or marks > 100:
        print("Invalid marks, please enter a value between 0 and 100.")
        continue

    subject_counts += 1
    total_marks += marks

if subject_counts == 0:
    print("No subjects were entered.")
else:
    average_marks = total_marks / subject_counts
    print(f"Average marks across {subject_counts} subjects: {average_marks:.2f}")

    if average_marks >= 90:
        print("Grade: A")
    elif average_marks >= 80:
        print("Grade: B")
    elif average_marks >= 70:
        print("Grade: C")
    elif average_marks >= 60:
        print("Grade: D")
    else:
        print("Grade: F")