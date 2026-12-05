from enums.GateType import GateType
from model.Gate import Gate
from service.ParkingLot import ParkingLot

class ExitGate(Gate):
    def __init__(self, gate_id):
        super().__init__(gate_id)

    def get_type(self):
        return GateType.EXIT

    def unpark_vehicle(self, ticket_id, exit_time, payment_mode):
        ParkingLot.get_instance().unpark_vehicle(ticket_id, exit_time, payment_mode)