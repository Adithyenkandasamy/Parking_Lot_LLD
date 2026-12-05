import threading
import uuid

from enums.PricingStrategyType import PricingStrategyType
from factory.PaymentStrategyFactory import PaymentStrategyFactory
from factory.PricingStrategyFactory import PricingStrategyFactory
from model.Ticket import Ticket
from service.PaymentProcessor import PaymentProcessor

class ParkingLot:
    _instance = None
    _lock = threading.Lock()

    def __init__(self):
        self.floors = {}
        self.active_tickets = {}
        self.pricing_strategy = PricingStrategyFactory.get(PricingStrategyType.TIME_BASED)

    @classmethod
    def get_instance(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = cls()
            return cls._instance

    def set_pricing_strategy(self, pricing_strategy):
        self.pricing_strategy = pricing_strategy

    def add_floor(self, floor):
        self.floors[floor.id] = floor

    def park_vehicle(self, vehicle, entry_time):
        for floor in self.floors.values():
            spot = floor.find_available_spot(vehicle.type)
            if spot is not None:
                ticket_id = str(uuid.uuid4())
                ticket = Ticket(
                    ticket_id=ticket_id,
                    entry_time=entry_time,
                    vehicle=vehicle,
                    floor_id=floor.id,
                    spot_id=spot.id,
                )
                self.active_tickets[ticket_id] = ticket
                print(f"Vehicle parked. Ticket: {ticket_id}")
                return ticket

        print(f"No spot available for vehicle type: {vehicle.type.name}")
        return None

    def unpark_vehicle(self, ticket_id, exit_time, payment_mode):
        ticket = self.active_tickets.get(ticket_id)
        if ticket is None:
            print("Invalid ticket ID.")
            return

        fee = self.pricing_strategy.calculate_fee(
            ticket.vehicle.type,
            ticket.entry_time,
            exit_time,
        )

        strategy = PaymentStrategyFactory.get(payment_mode)
        processor = PaymentProcessor(strategy)
        paid = processor.pay(ticket, fee)

        if not paid:
            print("Vehicle cannot exit. Payment unsuccessful.")
            return

        spot = self.floors[ticket.floor_id].spots[ticket.spot_id]
        spot.vacate()
        self.active_tickets.pop(ticket_id)

        print(f"Vehicle exited. Fee charged: ₹{fee}")

    def print_status(self):
        for floor_id, floor in self.floors.items():
            print(f"Floor: {floor_id}")
            for spot in floor.spots.values():
                status = "Occupied" if spot.is_occupied() else "Free"
                print(f" Spot {spot.id} [{spot.allowed_type.name}] - {status}")