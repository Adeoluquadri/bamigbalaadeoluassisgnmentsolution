# DTS 216 Assignment
# Question 1(a)
# Student Grade Calculator

scores = []

for i in range(5):
    score = float(input(f"Enter score for Course {i+1}: "))
    scores.append(score)

average = sum(scores) / len(scores)

if average >= 70:
    grade = "A"
elif average >= 60:
    grade = "B"
elif average >= 50:
    grade = "C"
elif average >= 45:
    grade = "D"
elif average >= 40:
    grade = "E"
else:
    grade = "F"

print("\n----- STUDENT RESULT -----")
print("Course Scores:", scores)
print("Average Score:", round(average, 2))
print("Grade:", grade)
