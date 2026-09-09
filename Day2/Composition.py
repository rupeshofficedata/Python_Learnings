# Aggregation = A relationship where one object contains another object. It is a "has-a" relationship. In aggregation, the contained object can exist independently of the container object.
# Composition = A relationship where one object is composed of another object. It is a "part-of" relationship. In composition, the contained object cannot exist independently of the container object.

class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower

    def start(self):
        print("Engine started with horsepower:", self.horsepower)

class Wheel:
    def __init__(self, size):
        self.size = size

    def rotate(self):
        print("Wheel of size", self.size, "is rotating.")
class Car:
    def __init__(self, engine, wheels):
        self.engine = engine  # Aggregation: Car has an Engine
        self.wheels = wheels  # Aggregation: Car has Wheels

    def start(self):
        self.engine.start()
        for wheel in self.wheels:
            wheel.rotate()
car_engine = Engine(200)
car_wheels = [Wheel(16), Wheel(32), Wheel(12), Wheel(22)]
my_car = Car(car_engine, car_wheels)
my_car.start()