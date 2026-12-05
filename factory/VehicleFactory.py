from enums.VehicleType import VehicleType
from model.Bike import Bike
from model.Car import Car
from model.Truck import Truck

class VehicleFactory:
    _VEHICLE_MAP = {
        VehicleType.CAR: Car,
        VehicleType.BIKE: Bike,
        VehicleType.TRUCK: Truck,
    }

    @staticmethod
    def create(number, vehicle_type):
        cls = VehicleFactory._VEHICLE_MAP.get(vehicle_type)
        if cls is None:
            raise ValueError(f"Unknown vehicle type: {vehicle_type}")
        return cls(number)