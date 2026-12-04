#student grading system - that prompts student's name, mark, check validity, calculate grade and display results

Name = input("Enter the students name:")
marks = int(input("Enter the student's mark:"))

# calculating grades
if marks >= 90 and marks <=100:
    grade = "O"
    perf = "Outstanding"
elif marks >= 80 and marks <= 89:
    grade = "A++"
    perf = "Excellent"
elif marks >= 70 and marks <= 79:
    grade = "A"
    perf = "Very good"
elif marks >= 60 and marks <= 69:
    grade = "B+"
    perf = "Good"
elif marks >= 50 and marks <= 59:
    grade = "B"
    perf = "Above average"
elif marks >= 40 and marks <= 49:
    grade = "C"
    perf = "Average"
elif marks > 40:
    grade = "F"
    marks = "Fail"
else:
    print("Invalid Marks! Marks must be between 0 and 100")

# Displaying results
print("Name of the student : ", Name)
print("Marks (for 100) : ", marks)
print("Grade : ", grade)
print("Performance : ", perf)
