# ===========================================================
# DTS 216 Assignment
# Question 2(b)
# Student Class
#
# Name: Bamigbala Adeolu Quadri
# Matric Number: DSA/2024/1050
# ===========================================================

class Student:

    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks

    def calculate_grade(self):

        if self.marks >= 70:
            return "A"
        elif self.marks >= 60:
            return "B"
        elif self.marks >= 50:
            return "C"
        elif self.marks >= 45:
            return "D"
        elif self.marks >= 40:
            return "E"
        else:
            return "F"

    def display_information(self):
        print("========== STUDENT DETAILS ==========")
        print("Name:", self.name)
        print("Roll Number:", self.roll_number)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())


student1 = Student(
    "Bamigbala Adeolu Quadri",
    "DSA/2024/1050",
    82
)

student1.display_information()
