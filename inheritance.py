# Task 5-6: Inheritance and Method Overriding
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def show_details(self):
        return f"Vehicle: {self.brand} {self.model}"

class Car(Vehicle):
    def __init__(self, brand, model, seats):
        super().__init__(brand, model)
        self.seats = seats
    
    def show_details(self):  # Method overriding
        return f"Car: {self.brand} {self.model} with {self.seats} seats"

print("=== Task 5-6: Inheritance ===")
vehicle = Vehicle("Generic", "Vehicle")
car = Car("Toyota", "Camry", 5)
print(vehicle.show_details())
print(car.show_details())
print()