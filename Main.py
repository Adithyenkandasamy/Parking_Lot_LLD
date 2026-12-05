import enums
import factory
import model
import service
import utils.DateTimeParser

import datetime

class ParkingLot:
    def __init__(self):
        self.available_slots = 100
    
    @classmethod
    def get_instance(cls):
        if cls.instance is None:
            print("Creating ParkingLot...")
            cls.instance = ParkingLot()

        return cls.instance


# First call
lot1 = ParkingLot.get_instance()

# Second call
lot2 = ParkingLot.get_instance()

# Third call
lot3 = ParkingLot.get_instance()

