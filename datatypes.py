# #list
students = ["shubham", "rahul", "aakash", "sachin"]
print(students)

students.append("Aaryan")
print(f"after appending: {students}")
# # ------------------------------------------------------
# #set
students_set = {"shubham", "rahul", "aakash", "sachin", "shubham"}
print(students_set)

students_set.add("Aaryan")
print(f"after adding in set: {students_set}")
print("--------------------------------------------------------")
#tuple is used in dbms and the row is reffered to as tuple and columns are reffered to as attributes
students_tuple = ("shubham", "rahul", "aakash", "sachin", "shubham")
print(students_tuple)
students_tuple.count("shubham")
print(f"count of shubham in tuple: {students_tuple.count('shubham')}")
print("--------------------------------------------------------")
# --------------------------------------------------------
#Dictionary is mutable means we can change the values of the keys. it has key value pairs.
student_dict = {
    "fail": "shubham",
    "age": 21,
    "courses": ["math", "science", "english"],
    "name": "shubham"
}

student_dict["age"] = 31
print(student_dict)