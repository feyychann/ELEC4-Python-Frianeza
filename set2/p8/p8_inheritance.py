# Name: Maribel Frianeza
# Section: IV-BSIT B
# Activity: P8 - Inheritance and Polymorphism
# Date: December 6, 2026


# This is the Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("I am " + self.name + ", " + str(self.age) + " years old.")


# This is the Child class: Student
class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def introduce(self):
        print("I am " + self.name + ", a student of " + self.course + ".")


# This is the Child class: Teacher
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        print("I am " + self.name + ", I teach " + self.subject + ".")


# The main program
people = [
    Person("Grace", 33),
    Student("Maribel Frianeza", 19, "BS Information Technology"),
    Teacher("Mr. Fernandez", 42, "Networking"),
]

for person in people:
    person.introduce()

# The Student and Teacher classes are derived from the Person class,
# and therefore both share the common attributes of name 
# and age through super().__init__(). Also, there are other 
# unique attributes for each class like course for the 
# Student class and subject for the Teacher class. 
# There are separate implementations of the introduce() method 
# in each of these classes so that they can print separate introductions. 
# This illustrates inheritance since they utilize the attributes of their parent class. 
# The concept of polymorphism is illustrated by the loop 
# that calls the same method and prints different output.
