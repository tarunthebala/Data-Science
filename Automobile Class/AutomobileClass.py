"""
Author: Tarun Balasubramaniam
Assignment Title: Automobile Class
Assignment Description: Car inventory management
Due Date: 10/20/2026
Date Created: 10/19/2026
Date Last Modified: 10/19/2026
"""
class Automobile:
    def __init__(self, make, model, mileage, price):
        self.make = make
        self.model = model
        self.mileage = mileage
        self.price = price

    def print_info(self):
        print(f"Make: {self.make}\n"
              f"Model: {self.model}\n"
              f"Mileage: {self.mileage}\n"
              f"Price: {self.price}")

class Car(Automobile):
    def __init__(self, make, model, mileage, price, doors):
        super().__init__(make,model,mileage,price)
        self.doors = doors

    def print_info(self):
        super().print_info()
        print(f"Doors: {self.doors}")
        print("----------------------")

class Truck(Automobile):
    def __init__(self, make, model, mileage, price, drive):
        super().__init__(make,model,mileage,price)
        self.drive = drive

    def print_info(self):
        super().print_info()
        print(f"Drive Type: {self.drive}")
        print("----------------------")

class SUV(Automobile):
    def __init__(self, make, model, mileage, price, passengers):
        super().__init__(make,model,mileage,price)
        self.passengers = passengers

    def print_info(self):
        super().print_info()
        print(f"Passenger Capacity: {self.passengers}")
        print("----------------------")

if __name__ == "__main__":
    #data abstraction
    c = Car("Toyota", "Camry", 30000, 25000, 4)
    t = Truck("Ford", "F-150", 50000, 35000, "4WD")
    s = SUV("Chevrolet", "Tahoe", 40000, 45000, 8)

    vehicles = [c,t,s]

    c.print_info()
    t.print_info()
    s.print_info()

    #input
    update_make = input("Enter the make of the vehicle you want to update: \n").strip()
    update_model = input("Enter the model of the vehicle you want to update: \n").strip()
    update_price = int(input("Enter the new price: \n"))

    #process
    count = 0
    for vehicle in vehicles:
        if vehicle.make == update_make and vehicle.model == update_model:
            vehicle.price = update_price
        else:
            count+=1

    if count == len(vehicles):
        print(f"\nNo vehicle with make {update_make} and model {update_model} found in inventory.")

    #output
    print("\nUpdated Inventory:")
    c.print_info()
    t.print_info()
    s.print_info()

    #assumptions
    #User must enter correct numeric and nonnumeric values respectively