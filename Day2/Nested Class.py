# Nested Class = a class defined within another class. It is used to logically group classes that are only used in one place, increasing encapsulation and readability. The nested class can access the members of the outer class, but the outer class cannot directly access the members of the nested class unless it has an instance of it.
# Benifits of Nested Class:
# 1. Encapsulation: Nested classes can access the members of the outer class, which allows for better encapsulation of related functionality.
# 2. Readability: Nested classes can help to logically group related classes together, making the code more readable and easier to understand.
# 3. Namespace Management: Nested classes can help to avoid naming conflicts by providing a separate namespace for the nested class.

class Company:
    def __init__(self, Company_name):
        self.name = Company_name
        self.employees = []

    def add_employee(self, name, position):
        employee = self.Employee(name, position) # creating an instance of the nested class Employee
        self.employees.append(employee)
        print(f"Added employee: {name}, Position: {position} to {self.name} Company.")

    def list_employees(self):
        print(f"Employees in {self.name} Company:")
        for employee in self.employees:
            employee.get_details()

    class Employee:
        def __init__(self, name, position):
            self.name = name
            self.position = position

        def get_details(self):
            print(f"Employee Name: {self.name}, Position: {self.position}")

company = Company("TechCorp")
company.add_employee("Alice", "Software Engineer")
company.add_employee("Bob", "Data Scientist")
company.list_employees()

company2 = Company("InnovateX")
company2.add_employee("Charlie", "Product Manager")
company2.list_employees()