
# Get student details
student_name = input("Enter student name: ")
roll_number = input("Enter roll number: ")

# Get subject marks
tamil = int(input("Enter Tamil marks: "))
english = int(input("Enter English marks: "))
maths = int(input("Enter Maths marks: "))
science = int(input("Enter Science marks: "))
social = int(input("Enter Social Science marks: "))

# Calculate total and average
total = tamil + english + maths + science + social
average = total / 5

# Calculate grade
if average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"

# Display student report
print("\n===== STUDENT REPORT CARD =====")

print("Student Name:", student_name)
print("Roll Number:", roll_number)
print("Tamil:", tamil)
print("English:", english)
print("Maths:", maths)
print("Science:", science)
print("Social Science:", social)
print("Total Marks:", total, "/ 500")
print("Average Marks:", average)
print("Grade:", grade)
