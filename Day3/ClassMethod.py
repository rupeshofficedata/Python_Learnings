# Class Method = Allow operation relation to the class itself rather than instances of the class. It is defined using the @classmethod decorator and takes cls as its first parameter, which refers to the class itself.
# take (cls) as its first parameter, which refers to the class itself.

class Student:

    count = 0  # Class variable to keep track of the number of students
    total_gpa = 0.0  # Class variable to keep track of the total GPA of all students
    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa
        Student.count += 1  # Increment the count whenever a new student is created
        Student.total_gpa += gpa  # Add the student's GPA to the total
    def get_info(self):
        return f"Student Name: {self.name}, GPA: {self.gpa}"

    @classmethod
    def get_student_count(cls):
        return f"Total students: {cls.count}"

    @classmethod
    def get_average_gpa(cls):
        if cls.count == 0:
            return 0
        return f"Average GPA: {cls.total_gpa / cls.count:.2f}"

# Example usage
student1 = Student("Alice", 3.8)
student2 = Student("Bob", 3.5)
print(Student.get_student_count())  # Output: Total students: 2
print(Student.get_average_gpa())  # Output: Average GPA: 3.65