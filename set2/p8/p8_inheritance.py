# Name: Danica A. Cabuay
# Section: IV-BSIT B
# Activity: P8
# Date: December 4, 2026

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"Hello, I am {self.name}, {self.age} years old."


class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)   # reuse the parent's setup
        self.course = course

    # Method overriding: a different introduce() for students
    def introduce(self):
        return f"Hi! I'm {self.name}, {self.age}, a {self.course} student."


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    # Method overriding: a different introduce() for teachers
    def introduce(self):
        return f"Good day. I am Prof. {self.name}, {self.age}, and I teach {self.subject}."


def main():
    print("=== Inheritance and Polymorphism by Danica A. Cabuay ===")
    people = [
        Person("Mario Lopez", 40),
        Student("Danica A. Cabuay", 21, "BSIT"),
        Teacher("Carl Gustaf Patrik Ferrer", 35, "Node.js"),
        Student("Ana Reyes", 20, "BSIT"),
    ]

    # Polymorphism: the same call, a different result for each object
    for person in people:
        print(person.introduce())


if __name__ == "__main__":
    main()


# Inheritance and polymorphism: Student and Teacher inherit name and age from Person,
# and each calls super().__init__() before adding its own attribute. Both override
# introduce(), so each class gives a different message. The loop calls introduce()
# on every object in one list without checking its type. Python runs the version
# that belongs to each object, which is polymorphism.