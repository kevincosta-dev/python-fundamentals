# Python Fundamentals
# Module 05: Data Structures


# 01. Creating Lists

print("=== Creating Lists ===")

fruits = ["Apple", "Banana", "Orange"]

print(fruits)


# 02. Accessing List Elements

print("\n=== Accessing List Elements ===")

print("First fruit:", fruits[0])
print("Second fruit:", fruits[1])
print("Last fruit:", fruits[-1])


# 03. Modifying List Elements

print("\n=== Modifying Lists ===")

fruits[1] = "Grape"

print(fruits)


# 04. Adding Elements

print("\n=== Adding Elements ===")

fruits.append("Mango")
fruits.insert(1, "Pineapple")

print(fruits)


# 05. Removing Elements

print("\n=== Removing Elements ===")

fruits.remove("Apple")
removed_fruit = fruits.pop()

print("Removed:", removed_fruit)
print("Updated list:", fruits)


# 06. List Length

print("\n=== List Length ===")

print("Number of fruits:", len(fruits))


# 07. Checking Elements

print("\n=== Checking Elements ===")

print("Banana" in fruits)
print("Grape" in fruits)


# 08. Looping Through Lists

print("\n=== Looping Through Lists ===")

for fruit in fruits:
    print(fruit)


# 09. Sorting Lists

print("\n=== Sorting Lists ===")

numbers = [5, 2, 8, 1, 9]

numbers.sort()

print("Ascending:", numbers)

numbers.sort(reverse=True)

print("Descending:", numbers)


# 10. Creating Tuples

print("\n=== Creating Tuples ===")

coordinates = (10, 20)

print("Coordinates:", coordinates)
print("X:", coordinates[0])
print("Y:", coordinates[1])


# 11. Tuple with Multiple Values

print("\n=== Tuple Values ===")

person = ("Kevin", 16, "Brazil")

print("Name:", person[0])
print("Age:", person[1])
print("Country:", person[2])


# 12. Creating Dictionaries

print("\n=== Creating Dictionaries ===")

student = {
    "name": "Kevin",
    "age": 16,
    "course": "Python"
}

print(student)


# 13. Accessing Dictionary Values

print("\n=== Accessing Dictionary Values ===")

print("Name:", student["name"])
print("Age:", student["age"])
print("Course:", student["course"])


# 14. Modifying Dictionaries

print("\n=== Modifying Dictionaries ===")

student["age"] = 17
student["city"] = "Brazil"

print(student)


# 15. Removing Dictionary Items

print("\n=== Removing Dictionary Items ===")

student.pop("course")

print(student)


# 16. Dictionary Keys and Values

print("\n=== Dictionary Keys and Values ===")

print("Keys:", student.keys())
print("Values:", student.values())


# 17. Looping Through Dictionaries

print("\n=== Looping Through Dictionaries ===")

for key, value in student.items():
    print(key, ":", value)


# 18. Nested Data Structures

print("\n=== Nested Data Structures ===")

students = [
    {"name": "Alex", "grade": 85},
    {"name": "Maria", "grade": 92},
    {"name": "John", "grade": 78}
]

for student in students:
    print(student["name"], "-", student["grade"])


# 19. Practical Exercise: Shopping List

print("\n=== Shopping List ===")

shopping_list = ["Bread", "Milk", "Eggs"]

shopping_list.append("Rice")
shopping_list.remove("Milk")

print("Shopping list:", shopping_list)


# 20. Practical Exercise: Student Information

print("\n=== Student Information ===")

student_info = {
    "name": "Alex",
    "age": 20,
    "grades": [85, 90, 95]
}

print("Name:", student_info["name"])
print("Age:", student_info["age"])
print("Grades:", student_info["grades"])
