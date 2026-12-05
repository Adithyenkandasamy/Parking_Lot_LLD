from abc import ABC

class Vehicle(ABC):
    def __init__(self, number, vehicle_type):
        self.number = number
        self.type = vehicle_type
