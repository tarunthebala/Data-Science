"""
Author: Tarun Balasubramaniam
Assignment Title: Unique Random Numbers
Assignment Description:   generate a list of how_many unique 
    random integers from 0 to max_num
Due Date: 10/2/2026
Date Created: 09/24/2026
Date Last Modified: 10/01/2026
"""
from datetime import datetime

# --- Custom Exceptions ---

class ParkingLotFullException(Exception):
    """Raised when the parking lot reaches its maximum capacity for cars or bikes."""
    def __init__(self, message):
        super().__init__(message)
        self.message = message


class VehicleNotFoundException(Exception):
    """Raised when attempting to unpark a vehicle that is not found in the parking lot."""
    def __init__(self, message):
        super().__init__(message)
        self.message = message


class InvalidVehicleTypeException(Exception):
    """Raised when attempting to park or create a vehicle with an invalid type."""
    def __init__(self, message):
        super().__init__(message)
        self.message = message


# --- Vehicle Class ---

class Vehicle:
    """Represents a vehicle entering the parking lot."""
    def __init__(self, vehicle_type, reg_number):
        if vehicle_type.lower() not in ["car", "bike"]:
            raise InvalidVehicleTypeException(f"Invalid vehicle type '{vehicle_type}'. Must be 'car' or 'bike'.")
        self.vehicle_type = vehicle_type.lower()
        self.reg_number = reg_number
        self.entry_time = datetime.now()
        self.exit_time = None

    def set_exit_time(self):
        """Sets the exit time to the current timestamp."""
        self.exit_time = datetime.now()

    def calculate_parking_duration(self):
        """Calculates and returns the duration of parking."""
        if self.exit_time is None:
            self.set_exit_time()
        return self.exit_time - self.entry_time


# --- ParkingLot Class ---

class ParkingLot:
    """Manages parking slots and capacities for cars and bikes."""
    def __init__(self, car_capacity, bike_capacity):
        self.car_capacity = car_capacity
        self.bike_capacity = bike_capacity
        self.parked_cars = []
        self.parked_bikes = []

    def park_vehicle(self, vehicle):
        """Parks a vehicle if capacity permits and type is valid."""
        v_type = vehicle.vehicle_type.lower()
        
        if v_type == "car":
            if len(self.parked_cars) >= self.car_capacity:
                raise ParkingLotFullException("Car parking lot is full!")
            if vehicle not in self.parked_cars:
                self.parked_cars.append(vehicle)
                slot = len(self.parked_cars)
                print(f"Car-{vehicle.reg_number} parked successfully at slot {slot}")
        elif v_type == "bike":
            if len(self.parked_bikes) >= self.bike_capacity:
                raise ParkingLotFullException("Parking lot for bikes is full")
            if vehicle not in self.parked_bikes:
                self.parked_bikes.append(vehicle)
                slot = len(self.parked_bikes)
                print(f"Bike-{vehicle.reg_number} parked successfully at slot {slot}")
        else:
            raise InvalidVehicleTypeException(f"Invalid vehicle type: {vehicle.vehicle_type}")

    def unpark_vehicle(self, vehicle):
        """Unparks a vehicle, setting its exit time and removing it from the lot."""
        v_type = vehicle.vehicle_type.lower()
        vehicle.set_exit_time()
        
        found = False
        if v_type == "car":
            for v in self.parked_cars:
                if v == vehicle or v.reg_number == vehicle.reg_number:
                    self.parked_cars.remove(v)
                    found = True
                    print(f"Car {vehicle.reg_number} unparked successfully")
                    break
            if not found:
                raise VehicleNotFoundException(f"Car with registration {vehicle.reg_number} not found in the parking lot.")
        elif v_type == "bike":
            for v in self.parked_bikes:
                if v == vehicle or v.reg_number == vehicle.reg_number:
                    self.parked_bikes.remove(v)
                    found = True
                    print(f"Bike {vehicle.reg_number} unparked successfully")
                    break
            if not found:
                raise VehicleNotFoundException(f"Bike with registration {vehicle.reg_number} not found in the parking lot.")
        else:
            raise InvalidVehicleTypeException(f"Invalid vehicle type: {vehicle.vehicle_type}")


# --- Simulation and Testing ---

if __name__ == '__main__':
    try:
        # Initialize parking lot capacities
        lot = ParkingLot(car_capacity=3, bike_capacity=1)
        
        car1 = Vehicle("car", "ABC123")
        car2 = Vehicle("car", "XYZ789")
        bike1 = Vehicle("bike", "DEF456")
        car3 = Vehicle("car", "QRT456")
        
        lot.park_vehicle(car1)
        lot.park_vehicle(car2)
        lot.park_vehicle(bike1)
        lot.park_vehicle(car3)
        
        # Test bike capacity limit exception
        try:
            bike2 = Vehicle("bike", "GHI789")
            lot.park_vehicle(bike2)
        except ParkingLotFullException as e:
            print(e)
            
        # Unpark vehicles
        lot.unpark_vehicle(car1)
        lot.unpark_vehicle(car2)
        lot.unpark_vehicle(bike1)
        lot.unpark_vehicle(car3)
        
        # Park another bike successfully after space is freed
        bike_new = Vehicle("bike", "GHI789")
        lot.park_vehicle(bike_new)
        
        # Print sample durations
        print(f"Car 3 Duration: {car3.calculate_parking_duration()}")
        print(f"Car 1 Duration: {car1.calculate_parking_duration()}")

    except Exception as e:
        print(f"Error during simulation: {e}")