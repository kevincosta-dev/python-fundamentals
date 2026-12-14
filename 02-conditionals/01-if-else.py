
# Python Fundamentals
# Module 02: Conditional Statements

# 01. The if Statement

temperature = 30

if temperature > 25:
    print("Hot day")


# 02. The else Statement

temperature = 20

if temperature > 25:
    print("Hot day")
else:
    print("Cold day")


# 03. The elif Statement

grade = 75

if grade >= 90:
    print("Excellent")
elif grade >= 70:
    print("Good")
elif grade >= 50:
    print("Average")
else:
    print("Needs improvement")


# 04. Comparison Operators

number = 10

print("Equal:", number == 10)
print("Not equal:", number != 5)
print("Greater than:", number > 5)
print("Less than:", number < 20)
print("Greater or equal:", number >= 10)
print("Less or equal:", number <= 10)


# 05. Logical Operators

age = 20
has_ticket = True

print("AND:", age >= 18 and has_ticket)
print("OR:", age >= 18 or has_ticket)
print("NOT:", not has_ticket)


# 06. Nested Conditions

age = 20
has_permission = True

if age >= 18:
    if has_permission:
        print("Access allowed")
    else:
        print("Permission required")
else:
    print("Access denied")


# 07. Checking Even and Odd Numbers

number = 8

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")


# 08. Checking Positive, Negative or Zero

number = -5

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")


# 09. Multiple Conditions

temperature = 28
is_sunny = True

if temperature > 25 and is_sunny:
    print("Good weather")
else:
    print("Weather conditions are different")


# 10. Input and Conditional Statements

user_name = input("Enter your name: ")
age = int(input("Enter your age: "))

if age >= 18:
    print("Hello", user_name)
    print("You are an adult.")
else:
    print("Hello", user_name)
    print("You are under 18.")


# 11. Practical Exercise: Grade Evaluation

grade = 85

if grade >= 90:
    print("Grade: A")
elif grade >= 80:
    print("Grade: B")
elif grade >= 70:
    print("Grade: C")
elif grade >= 60:
    print("Grade: D")
else:
    print("Grade: F")


# 12. Practical Exercise: Simple Calculator

first_number = 10
second_number = 5
operator = "+"

if operator == "+":
    print("Result:", first_number + second_number)
elif operator == "-":
    print("Result:", first_number - second_number)
elif operator == "*":
    print("Result:", first_number * second_number)
elif operator == "/":
    if second_number != 0:
        print("Result:", first_number / second_number)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid operator")

numero = input("Digite um número: ")

# 2. Converter para int
numero = int(numero)

# 3. Verificar se é positivo, negativo ou zero
if numero > 0:
    print("O número é positivo.")
elif numero < 0:
    print("O número é negativo.")
else:
    print("O número é zero.")

# 4. Verificar se é par ou ímpar (quando não for zero)
if numero != 0:
    if numero % 2 == 0:
        print("O número é par.")
    else:
        print("O número é ímpar.")