# ===========================================================
# DTS 216 Assignment
# Question 2(c)
# Inheritance in Python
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


class GraduateStudent(Student):

    def __init__(self, name, roll_number, marks, research_topic):
        super().__init__(name, roll_number, marks)
        self.research_topic = research_topic

    def display_information(self):
        print("========== GRADUATE STUDENT ==========")
        print("Name:", self.name)
        print("Roll Number:", self.roll_number)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())
        print("Research Topic:", self.research_topic)


student1 = GraduateStudent(
    "Bamigbala Adeolu Quadri",
    "DSA/2024/1050",
    85,
    "Artificial Intelligence in Data Science"
)

student1.display_information()
