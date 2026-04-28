import re

# PART 1: Student class with necessary methods.

class Student:
    # initializes the empty grades list. 

    # initializes the attributes
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.grades = []
        
    # funciton that adds new grades to the list  
    def add_grade(self, grades):
        self.grades.append(grades)
        
    # function that calculates the average of all the grades in list    
    def avg_grades(self):
        if not self.grades:
            return 0
        
        return sum(self.grades) / len(self.grades)
    
    # Tuple conversion
    def grades_tuple(self):
        return tuple(self.grades)
   
    # display function
    def display_info(self):
        print(f"{self.name} has a grade of {self.avg_grades()}")
        
    
# PART 2: Student Objects

student_1 = Student("Ava Carter", "ava.carter@example.com")
student_1.add_grade(88)
student_1.add_grade(91)
student_1.add_grade(94)

student_2 = Student("Noah Bennett", "noah.bennett@example.com")
student_2.add_grade(76)
student_2.add_grade(82)
student_2.add_grade(85)

student_3 = Student("Mia Torres", "mia.torres@example.com")
student_3.add_grade(93)
student_3.add_grade(95)
student_3.add_grade(97)

student_1.display_info()
student_2.display_info()
student_3.display_info()


# PART 3: The Dict and Set

student_dict = {
    student_1.email: student_1,
    student_2.email: student_2,
    student_3.email: student_3,
}


def get_student_by_email(email):
    return student_dict.get(email)


unique_grades = set(student_1.grades + student_2.grades + student_3.grades)
print(unique_grades)


# Tuple immutability demo

student_1_grades_tuple = student_1.grades_tuple()

try:
    student_1_grades_tuple[0] = 100
except TypeError as error:
    print(f"Tuples are immutable: {error}")


# List updates and access

student_1.grades.pop()
student_2.grades.pop()
student_3.grades.pop()

print(f"{student_1.name}: first grade = {student_1.grades[0]}, last grade = {student_1.grades[-1]}")
print(f"{student_2.name}: first grade = {student_2.grades[0]}, last grade = {student_2.grades[-1]}")
print(f"{student_3.name}: first grade = {student_3.grades[0]}, last grade = {student_3.grades[-1]}")

print(f"{student_1.name} has {len(student_1.grades)} grades")
print(f"{student_2.name} has {len(student_2.grades)} grades")
print(f"{student_3.name} has {len(student_3.grades)} grades")


# Email validation and grade counting

email_pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.com$"

for student in student_dict.values():
    if re.match(email_pattern, student.email):
        print(f"{student.email} is a valid email")
    else:
        print(f"{student.email} is not a valid email")

grades_above_90 = sum(
    grade > 90
    for student in student_dict.values()
    for grade in student.grades
)

print(f"Number of grades above 90: {grades_above_90}")


