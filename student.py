
import json
import os


class StudentManagementSystem:

    def __init__(self):

        self.filename = "students.json"
        self.students = self.load_students()

    # Load Student Records
    def load_students(self):

        if os.path.exists(self.filename):

            with open(self.filename, "r") as file:
                return json.load(file)

        return []

    # Save Student Records
    def save_students(self):

        with open(self.filename, "w") as file:
            json.dump(self.students, file, indent=4)

    # Add Student
    def add_student(self):

        print("\n===== ADD STUDENT =====")

        roll_no = input("Enter Roll Number: ")

        for student in self.students:

            if student["roll_no"] == roll_no:
                print("Roll Number Already Exists!")
                return

        name = input("Enter Student Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")

        student = {
            "roll_no": roll_no,
            "name": name,
            "age": age,
            "course": course
        }

        self.students.append(student)
        self.save_students()

        print("Student Added Successfully!")

    # View Students
    def view_students(self):

        print("\n===== ALL STUDENTS =====")

        if not self.students:
            print("No Student Records Found!")
            return

        for student in self.students:

            print("-------------------------")
            print("Roll Number:", student["roll_no"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])

    # Search Student
    def search_student(self):

        print("\n===== SEARCH STUDENT =====")

        roll_no = input("Enter Roll Number: ")

        for student in self.students:

            if student["roll_no"] == roll_no:

                print("\nStudent Found!")
                print("Name:", student["name"])
                print("Age:", student["age"])
                print("Course:", student["course"])
                return

        print("Student Not Found!")
