# static methods = A static method is a method that belongs to a class rather than an instance of the class. It does not require an instance of the class to be called and does not have access to the instance (self) or class (cls) variables. Static methods are defined using the @staticmethod decorator.
#benefits of static methods:
#1. Utility Functions: Static methods are often used to define utility functions that perform a specific task and do not require access to instance or class variables. They can be called directly on the class without creating an instance, making them convenient for performing common operations.
#2. Code Organization: Static methods can help organize code within a class by grouping related functionality together. They can be used to encapsulate logic that is relevant to the class but does not depend on instance-specific data. This can improve code readability and maintainability.
#3. Performance: Since static methods do not require an instance of the class to be created, they can be more efficient in terms of memory usage and performance. They can be called directly on the class without the overhead of creating an object, which can be beneficial in scenarios where performance is critical.
#4. Inheritance: Static methods can be inherited by subclasses, allowing them to be called on the subclass without the need for an instance. This can be useful when defining common functionality that should be shared across multiple classes in an inheritance hierarchy.
#5. Testing: Static methods can be easier to test compared to instance methods since they do not rely on the state of an object. They can be tested in isolation, making it easier to write unit tests and verify their behavior without the need for setting up complex object states. This can lead to more reliable and maintainable test suites. 

class Employee:
    def __init__(self, name, position):
        self.name = name
        self.position = position
    
    def get_details(self):
        print(f"Employee Name: {self.name}, Position: {self.position}")

    @staticmethod
    def company_policy():
        print("Company policy: All employees must adhere to the code of conduct.")

    @staticmethod
    def calculate_bonus(salary, performance_rating):
        if performance_rating == "excellent":
            return salary * 0.2
        elif performance_rating == "good":
            return salary * 0.1
        else:
            return 0

# Example usage
employee1 = Employee("Alice", "Software Engineer")
employee2 = Employee("Bob", "Data Scientist")
employee3 = Employee("Charlie", "Product Manager")
employee1.get_details()
employee2.get_details()
employee3.get_details()
Employee.company_policy()  # Calling static method without creating an instance
bonus = Employee.calculate_bonus(50000, "excellent")
print(f"Bonus for {employee1.name}: ${bonus}")  