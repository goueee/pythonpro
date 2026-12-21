
class Vehicle:
    def __init__(self, vehicle_id, brand, model, rent_per_day):
        self.vehicle_id = vehicle_id
        self.brand = brand
        self.model = model
        self.rent_per_day = rent_per_day
        self.available = True

    def calculate_rent(self, days):
        return self.rent_per_day * days

    def rent_vehicle(self):
        if self.available:
            self.available = False
            return True
        return False

    def return_vehicle(self):
        self.available = True


class Car(Vehicle):
    def calculate_rent(self, days):
        return (self.rent_per_day * days) + 500


class Bike(Vehicle):
    def calculate_rent(self, days):
        return (self.rent_per_day * days) + 100


class Truck(Vehicle):
    def calculate_rent(self, days):
        return (self.rent_per_day * days) + 1000


class Customer:
    def __init__(self, customer_id, name):
        self.customer_id = customer_id
        self.name = name


class Rental:
    def __init__(self, customer, vehicle, days):
        self.customer = customer
        self.vehicle = vehicle
        self.days = days
        self.total_cost = vehicle.calculate_rent(days)

    def display_details(self):
        print("\nRental Details")
        print("Customer:", self.customer.name)
        print("Vehicle:", self.vehicle.brand, self.vehicle.model)
        print("Vehicle ID:", self.vehicle.vehicle_id)
        print("Rental Days:", self.days)
        print("Total Rent: Rs.", self.total_cost)


car = Car(101, "Toyota", "Innova", 2000)
bike = Bike(102, "Honda", "Activa", 500)
truck = Truck(103, "Tata", "Ace", 3000)

customer1 = Customer(1, "Ashish")
customer2 = Customer(2, "Gouri")

if car.rent_vehicle():
    rental1 = Rental(customer1, car, 3)
    rental1.display_details()
else:
    print("Car is not available")

if bike.rent_vehicle():
    rental2 = Rental(customer2, bike, 2)
    rental2.display_details()
else:
    print("Bike is not available")

if not car.rent_vehicle():
    print("\nCar is already rented!")

car.return_vehicle()
bike.return_vehicle()

print("\nVehicles returned successfully!")

print("Car Available:", car.available)
print("Bike Available:", bike.available)
print("Truck Available:", truck.available)
