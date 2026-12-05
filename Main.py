import threading

from enums.VehicleType import VehicleType
from enums.PricingStrategyType import PricingStrategyType

from factory.PricingStrategyFactory import PricingStrategyFactory
from factory.VehicleFactory import VehicleFactory

from model.EntryGate import EntryGate
from model.ExitGate import ExitGate
from model.ParkingFloor import ParkingFloor 
from model.ParkingSpot import ParkingSpot

from service.ParkingLot import ParkingLot

from utils.DateTimeParser import DateTimeParser

def main():
    lot = ParkingLot.get_instance()
    entry_gate = EntryGate("EG1")
    exit_gate = ExitGate("XG1")

if __name__ ==  "__main__":
    main()
