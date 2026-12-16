import student_utils.result , student_utils.marks , student_utils.display

name = input("Enter student name:")
py = int(input("Enter marks in Python:"))
java = int(input("Enter marks in Java:"))
c = int(input("Enter marks in C:"))

total = student_utils.marks.calculate_total(py,java , c)
percentage = student_utils.marks.calculate_percentage(total)
check = student_utils.result.check_pass(py,java,c)
grade = student_utils.result.calculate_grade(percentage)

student_utils.display.display_report(name,total , percentage , grade ,check)