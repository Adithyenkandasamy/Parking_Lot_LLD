import threading

from enums.PaymentMode import PaymentMode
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
    lot.set_pricing_strategy(PricingStrategyFactory.get(PricingStrategyType["EVENT_BASED"]))

    floor1 = ParkingFloor("Floor1")
    floor1.add_spot(ParkingSpot("F1S1", VehicleType.BIKE))
    floor1.add_spot(ParkingSpot("F1S2", VehicleType.CAR))
    floor1.add_spot(ParkingSpot("F1S3", VehicleType.TRUCK))
    floor1.add_spot(ParkingSpot("F1S4", VehicleType.CAR))
    lot.add_floor(floor1)

    print("--------------------------")

    bike1 = VehicleFactory.create("KA01AB1234", VehicleType.BIKE)
    bike2 = VehicleFactory.create("KA01AB5678", VehicleType.BIKE)
    entry_time = DateTimeParser.parse("21 May 7:30 AM 2025")
    print(entry_time.replace(minute=0, second=0, microsecond=0))

    t1 = threading.Thread(target=entry_gate.park_vehicle, args=(bike1, entry_time))
    t2 = threading.Thread(target=entry_gate.park_vehicle, args=(bike2, entry_time))

    t1.start()
    t2.start()
    print("--------------------------")
    t1.join()
    t2.join()

    car = VehicleFactory.create("KA01AB9999", VehicleType.CAR)
    ticket = entry_gate.park_vehicle(car, entry_time)

    print("--------------------------")
    lot.print_status()
    print("--------------------------")

    exit_time = DateTimeParser.parse("21 May 1:15 PM 2025")
    exit_gate.unpark_vehicle(ticket.ticket_id, exit_time, PaymentMode.UPI)

    print("--------------------------")
    lot.print_status()
if __name__ ==  "__main__":
    main()
