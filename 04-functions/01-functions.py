# Python Fundamentals
# Module 04: Functions


# 01. Creating a Function

def greet():
    print("Hello, world!")


greet()


# 02. Calling a Function Multiple Times

def say_hello():
    print("Hello!")


say_hello()
say_hello()
say_hello()


# 03. Functions with Parameters

def greet_user(name):
    print("Hello,", name)


greet_user("Kevin")
greet_user("Alex")


# 04. Functions with Multiple Parameters

def introduce(name, age):
    print("Name:", name)
    print("Age:", age)


introduce("Kevin", 16)


# 05. The return Statement

def add(first_number, second_number):
    return first_number + second_number


result = add(10, 5)

print("Result:", result)


# 06. Functions with Default Parameters

def greet_person(name="Guest"):
    print("Welcome,", name)


greet_person()
greet_person("Kevin")


# 07. Returning Different Results

def calculate_area(width, height):
    return width * height


area = calculate_area(5, 4)

print("Area:", area)


# 08. Local Variables

def calculate_total():
    price = 100
    quantity = 3

    total = price * quantity

    print("Total:", total)


calculate_total()


# 09. Functions with Conditional Statements

def check_number(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"


print(check_number(10))
print(check_number(-5))
print(check_number(0))


# 10. Practical Example: Simple Calculator

def calculator(first_number, second_number, operator):
    if operator == "+":
        return first_number + second_number
    elif operator == "-":
        return first_number - second_number
    elif operator == "*":
        return first_number * second_number
    elif operator == "/":
        if second_number != 0:
            return first_number / second_number
        else:
            return "Cannot divide by zero"
    else:
        return "Invalid operator"


print(calculator(10, 5, "+"))
print(calculator(10, 5, "-"))
print(calculator(10, 5, "*"))
print(calculator(10, 5, "/"))

# 11. Practical Exercise: Grade Average

def calculate_average(grade1, grade2, grade3):
    average = (grade1 + grade2 + grade3) / 3
    return average


result = calculate_average(8, 7, 9)

print("Average:", result)