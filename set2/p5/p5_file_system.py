# Name: Danica A. Cabuay
# Section: IV-BSIT B
# Activity: P5
# Date: December 2, 2026

import os

# students.txt is saved in the same folder as this program
FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.txt")


# Remove the "|" symbol because it separates the fields in the file
def clean(text):
    return " ".join(text.replace("|", " ").split())


# Load every record from the file; start with an empty list if there is no file yet
def load_students():
    students = []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split("|")
                try:
                    if len(parts) == 4:
                        students.append({"id": parts[0], "name": parts[1],
                                         "section": parts[2], "average": float(parts[3])})
                except ValueError:
                    print(f"Skipped a bad line: {line.strip()}")
    except FileNotFoundError:
        print("students.txt not found yet. Starting with an empty list.")
    return students


# Rewrite the whole file (used after an update)
def save_all(students):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for s in students:
            file.write(f"{s['id']}|{s['name']}|{s['section']}|{s['average']}\n")


# Add one record at the end of the file
def append_student(student):
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(f"{student['id']}|{student['name']}|{student['section']}|{student['average']}\n")


def find_student(students, student_id):
    for s in students:
        if s["id"].casefold() == student_id.casefold():
            return s
    return None


# Keep asking until the average is a number from 0 to 100
def get_average(prompt):
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("Invalid input. The average must be a number.")
            continue
        if 0 <= value <= 100:
            return value
        print("The average must be from 0 to 100.")


def show_student(s):
    print(f"ID: {s['id']} | Name: {s['name']} | Section: {s['section']} | Average: {s['average']:.2f}")


def add_student(students):
    student_id = clean(input("Student ID: "))
    name = clean(input("Full name: "))
    section = clean(input("Course/section: "))
    if not student_id or not name or not section:
        print("No field can be empty.")
        return
    if find_student(students, student_id):
        print("That ID already exists.")
        return
    student = {"id": student_id, "name": name, "section": section,
               "average": get_average("General average: ")}
    students.append(student)
    append_student(student)
    print("Student saved to students.txt.")


def display_students(students):
    if not students:
        print("No records yet.")
    for s in students:
        show_student(s)
    print(f"Total: {len(students)}")


def search_student(students):
    s = find_student(students, clean(input("Student ID to search: ")))
    if s:
        show_student(s)
    else:
        print("Student not found.")


def update_student(students):
    s = find_student(students, clean(input("Student ID to update: ")))
    if not s:
        print("Student not found.")
        return
    print("Press Enter to keep the current value.")
    name = clean(input(f"Full name [{s['name']}]: "))
    section = clean(input(f"Course/section [{s['section']}]: "))
    average = input(f"General average [{s['average']}]: ").strip()
    if name:
        s["name"] = name
    if section:
        s["section"] = section
    if average:
        try:
            value = float(average)
            if 0 <= value <= 100:
                s["average"] = value
            else:
                print("Average not changed: it must be from 0 to 100.")
        except ValueError:
            print("Average not changed: it must be a number.")
    save_all(students)
    print("Record updated and saved.")


def main():
    students = load_students()  # records are loaded when the program starts
    while True:
        print("\n=== Student File System by Danica A. Cabuay ===")
        print("1. Add  2. Display all  3. Search by ID  4. Update  5. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1 to 5.")


if __name__ == "__main__":
    main()