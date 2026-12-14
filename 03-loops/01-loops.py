
# Python Fundamentals
# Module 03: Loops

# 01. The while Loop

print("=== While Loop ===")

counter = 1

while counter <= 5:
    print("Number:", counter)
    counter += 1


# 02. The for Loop

print("\n=== For Loop ===")

for number in range(1, 6):
    print("Number:", number)


# 03. The range() Function

print("\n=== Range Function ===")

for number in range(5):
    print(number)

for number in range(1, 6):
    print(number)

for number in range(0, 11, 2):
    print(number)


# 04. Counting Backwards

print("\n=== Counting Backwards ===")

for number in range(5, 0, -1):
    print(number)


# 05. The break Statement

print("\n=== Break Statement ===")

for number in range(1, 10):
    if number == 5:
        break

    print(number)


# 06. The continue Statement

print("\n=== Continue Statement ===")

for number in range(1, 6):
    if number == 3:
        continue

    print(number)


# 07. Accumulator

print("\n=== Accumulator ===")

total = 0

for number in range(1, 6):
    total += number

print("Total:", total)


# 08. Nested Loops

print("\n=== Nested Loops ===")

for row in range(1, 4):
    for column in range(1, 4):
        print("Row:", row, "Column:", column)


# 09. Multiplication Table

print("\n=== Multiplication Table ===")

number = 5

for multiplier in range(1, 11):
    result = number * multiplier
    print(number, "x", multiplier, "=", result)


# 10. Input with while

print("\n=== Input with While ===")

user_number = 0

while user_number != 5:
    user_number = int(input("Enter the number 5: "))

print("Correct number!")


# 11. Practical Exercise: Sum of Numbers

print("\n=== Sum of Numbers ===")

total = 0

for number in range(1, 11):
    total += number

print("Sum:", total)


# 12. Practical Exercise: Even Numbers

print("\n=== Even Numbers ===")

for number in range(1, 21):
    if number % 2 == 0:
        print(number)

total = 0

limite = int(input("Digite um número: "))

for numero in range(1, limite + 1):
    print(numero)
    total += numero

print("Total:", total)