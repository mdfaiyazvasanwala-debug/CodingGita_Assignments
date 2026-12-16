import student.student_utils

name = input("Enter Student Name:")
py = int(input("Enter marks in Python:"))
java = int(input("Enter marks in Java:"))
c = int(input("Enter marks in C:"))

print("------ STUDENT RESULT ------")
print("Name:" , name)
print("Total Marks:" , student.student_utils.calculate_total(py , java , c))
print("Percentage:" , student.student_utils.calculate_percentage(py+java+c))
print("Result:" , student.student_utils.check_pass(py , java , c))