from enums.VehicleType import VehicleType
from model.Vehicle import Vehicle

class Car(Vehicle):
    def __init__(self, number):
        super().__init__(number, VehicleType.CAR)