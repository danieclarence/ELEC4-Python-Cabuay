# Name: Danica A. Cabuay
# Section: IV-BSIT B
# Activity: P7
# Date: December 4, 2026

# Subject: stores the code and title of one subject
class Subject:
    def __init__(self, code, title):
        self.code = code
        self.title = title

    def __str__(self):
        return f"{self.code} - {self.title}"


# Student: the grade is private (__grade), so it can only be changed through set_grade()
class Student:
    school = "College of Computing Sciences"  # class variable shared by all students

    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = 0          # private: cannot be changed directly from outside
        self.set_grade(grade)

    # Read the private grade
    def get_grade(self):
        return self.__grade

    # Change the private grade, but reject invalid values
    def set_grade(self, new_grade):
        if isinstance(new_grade, bool) or not isinstance(new_grade, (int, float)):
            raise ValueError("Grade must be a number.")
        if not 0 <= new_grade <= 100:
            raise ValueError("Grade must be from 0 to 100.")
        self.__grade = new_grade

    def update_info(self, name):
        self.name = name

    def display_info(self):
        print(f"{self.student_id} | {self.name} | Grade: {self.get_grade()} | {Student.school}")


# Section: holds many students and subjects, and computes the class average
class Section:
    def __init__(self, name):
        self.name = name
        self.students = []   # a Section holds many Student objects
        self.subjects = []   # and many Subject objects

    def add_student(self, student):
        self.students.append(student)

    def add_subject(self, subject):
        self.subjects.append(subject)

    def list_students(self):
        print(f"\nSection {self.name} students:")
        for student in self.students:
            student.display_info()

    def list_subjects(self):
        print(f"\nSection {self.name} subjects:")
        for subject in self.subjects:
            print(f"  {subject}")

    def class_average(self):
        return sum(s.get_grade() for s in self.students) / len(self.students)


def main():
    print("=== School System by Danica A. Cabuay ===")
    section = Section("IV-BSIT B")

    # Create three student objects
    s1 = Student("2026-001", "Ana Reyes", 88)
    s2 = Student("2026-002", "Ben Santos", 92)
    s3 = Student("2026-003", "Carla Dela Cruz", 79)
    for student in (s1, s2, s3):
        section.add_student(student)

    section.add_subject(Subject("ELEC 3", "Node.js"))
    section.add_subject(Subject("ELEC 4", "Python Programming"))

    section.list_students()
    section.list_subjects()

    print("\nUpdating Ben Santos...")
    s2.update_info("Benjamin Santos")
    s2.set_grade(95)

    print("\nTrying to set an invalid grade (150) for Ana Reyes...")
    try:
        s1.set_grade(150)
    except ValueError as error:
        print(f"Rejected: {error}")

    section.list_students()
    print(f"\nClass average: {section.class_average():.2f}")


if __name__ == "__main__":
    main()