# def student(name, age):
#     print("Name:", name, "|Age:", age)

# student("Arun", 20)
# student(age = 22, name = "Meena")

#---------------------------------------------------
# numbers = [2,5,8,1,9]
# print("Length: ", len(numbers))
# print("sum: ",sum(numbers))
# print("Maximum: ", max(numbers))
# print("sorted: ", sorted(numbers))
# print("Rounded value: ", round(3.14159, 2))
#---------------------------------------------

import datetime
import math, random
# print(math.sqrt(49))
# print(math.pi)

# print(math.ceil(4.2))
# print(math.floor(4.9))
# print(math.pow(2,3))
# print(math.factorial(5))

print(random.randint(1,10))
print(random.choice(['red', 'blue', 'green']))

lst = [1,2,3]
random.shuffle(lst)
print(lst)

colors = ['red', 'blue', 'green']
print(random.choice(colors))
print(random.randint(1, 100))

print(random.random())

print(datetime.datetime.now())
print(datetime.date.today())
print(datetime.datetime(2025, 8, 11))