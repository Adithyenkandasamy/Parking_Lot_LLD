from enums.VehicleType import VehicleType
from model.Vehicle import Vehicle

class Truck(Vehicle):
    def __init__(self, number):
        super().__init__(number, VehicleType.TRUCK)