square = lambda x:x*x
print(square(5))
print("-----------index value now 0----------------")
students = [("Ram", 20), ("Daksh", 18), ("geeta", 22)]
students.sort(key=lambda x:x[0])
print(students)
print("-----------index value now 1----------------")
students = [("Ram", 20), ("Daksh", 18), ("geeta", 22)]
students.sort(key=lambda x:x[1])
print(students)
print("-----------index value now 2----------------")
students = [("Ram", 20, 11), ("Daksh", 18, 21), ("geeta", 22, 65), ("Aaryan", 31,89)]
students.sort(key=lambda x:x[2])
print(students)