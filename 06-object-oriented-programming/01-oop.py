# Python Fundamentals
# Module 06: Object-Oriented Programming (OOP)


# 01. Creating Classes

print("=== Creating Classes ===")

class Student:
    pass


# 02. Creating Objects

print("\n=== Creating Objects ===")

student1 = Student()
student2 = Student()

print("Student 1:", student1)
print("Student 2:", student2)


# 03. Attributes

print("\n=== Attributes ===")

student1.name = "Alex"
student1.age = 16

print("Name:", student1.name)
print("Age:", student1.age)


# 04. Methods

print("\n=== Methods ===")

class Greeter:

    def greet(self):
        print("Hello! Welcome to Python OOP.")


greeter = Greeter()
greeter.greet()


# 05. Constructor (__init__)

print("\n=== Constructor ===")

class Person:

    def __init__(self, name):
        self.name = name


person1 = Person("Maria")

print("Name:", person1.name)


# 06. The self Parameter

print("\n=== The self Parameter ===")

class Animal:

    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"My name is {self.name}.")


animal1 = Animal("Max")
animal1.introduce()


# 07. Instance Attributes

print("\n=== Instance Attributes ===")

class Car:

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model


car1 = Car("Toyota", "Corolla")
car2 = Car("Honda", "Civic")

print(car1.brand, car1.model)
print(car2.brand, car2.model)


# 08. Class Attributes

print("\n=== Class Attributes ===")

class Employee:

    company = "ASTRYON"

    def __init__(self, name):
        self.name = name


employee1 = Employee("Alex")
employee2 = Employee("Maria")

print(employee1.name, "-", employee1.company)
print(employee2.name, "-", employee2.company)


# 09. Encapsulation

print("\n=== Encapsulation ===")

class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance


account = BankAccount(1000)

print("Balance:", account.get_balance())


# 10. Inheritance

print("\n=== Inheritance ===")

class AnimalBase:

    def eat(self):
        print("This animal is eating.")


class Dog(AnimalBase):

    def bark(self):
        print("Woof! Woof!")


dog = Dog()

dog.eat()
dog.bark()


# 11. Method Overriding and super()

print("\n=== Method Overriding ===")

class Parent:

    def introduce(self):
        print("I am the parent class.")


class Child(Parent):

    def introduce(self):
        super().introduce()
        print("I am the child class.")


child = Child()
child.introduce()


# 12. Practical Exercise: Student Management

print("\n=== Student Management ===")

class StudentRecord:

    school = "Python Academy"

    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def display_info(self):
        print(f"Student: {self.name}")
        print(f"Grade: {self.grade}")
        print(f"School: {self.school}")


student = StudentRecord("Alex", 9.5)
student.display_info()
