
# Python Fundamentals
# Module 01: Variables and Data Types

# 01. Variables

product_name = "Laptop"
product_price = 3500.50
product_quantity = 2
product_available = True

book_title = "The Little Prince"
book_author = "Antoine de Saint-Exupery"
book_publication_year = 1943

print("=== Variables ===")

print("Product:", product_name)
print("Price:", product_price)
print("Quantity:", product_quantity)
print("Available:", product_available)


# 02. Data Types

text_value = "Python"
integer_value = 25
float_value = 19.99
boolean_value = True

print("\n=== Data Types ===")

print("Text:", type(text_value))
print("Integer:", type(integer_value))
print("Float:", type(float_value))
print("Boolean:", type(boolean_value))


# 03. Type Conversion

number_text = "25"
number_integer = int(number_text)

quantity_text = str(10)

print("\n=== Type Conversion ===")

print("Converted number:", number_integer + 5)
print("Quantity:", quantity_text + " units")


# 04. Arithmetic Operators

print("\n=== Arithmetic Operators ===")

print("Addition:", 10 + 5)
print("Subtraction:", 10 - 5)
print("Multiplication:", 10 * 5)
print("Division:", 10 / 5)
print("Floor division:", 10 // 3)
print("Remainder:", 10 % 3)
print("Exponentiation:", 2 ** 3)


# 05. Order of Operations

print("\n=== Order of Operations ===")

print("Multiplication first:", 10 + 5 * 2)
print("Parentheses first:", (10 + 5) * 2)
print("Exponentiation first:", 2 ** 3 + 4)


# 06. Comparison Operators

print("\n=== Comparison Operators ===")

minimum_quantity = 5
current_quantity = 10

print("Greater than:", current_quantity > minimum_quantity)
print("Equal:", current_quantity == minimum_quantity)
print("Different:", current_quantity != minimum_quantity)
print("Greater than or equal:", current_quantity >= minimum_quantity)


# 07. Logical Operators

print("\n=== Logical Operators ===")

print("AND:", 10 > 5 and 8 > 3)
print("OR:", 10 > 5 or 8 < 3)
print("NOT:", not (10 > 5))


# 08. Result Types

print("\n=== Result Types ===")

division_result = 10 / 5

print("Division result:", division_result)
print("Division result type:", type(division_result))


# 09. Practical Exercise

print("\n=== Practical Exercise ===")

product_total = product_price * product_quantity

print("Product:", product_name)
print("Total price:", product_total)
print("Is available:", product_available)
