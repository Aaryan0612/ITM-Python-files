# Create a Student class with name, roll, and marks; add method to compute average.
class Student:
    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks

    def calculate_average(self):
        if not self.marks:
            return 0.0
        return sum(self.marks) / len(self.marks)
    
name_in = input("Enter student name: ")
roll_in = input("Enter roll number: ")
marks_in = list(map(int, input("Enter marks separated by spaces: ").split()))

s1 = Student(name_in, roll_in, marks_in)
print(f"Student: {s1.name}, Average Marks: {s1.calculate_average()}")