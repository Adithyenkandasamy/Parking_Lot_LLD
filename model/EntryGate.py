from enums.GateType import GateType
from model.Gate import Gate
from service.ParkingLot import ParkingLot

class EntryGate(Gate):
    def __init__(self, gate_id):
        super().__init__(gate_id)

    def get_type(self):
        return GateType.ENTRY

    def park_vehicle(self, vehicle, entry_time):
        return ParkingLot.get_instance().park_vehicle(vehicle, entry_time)
