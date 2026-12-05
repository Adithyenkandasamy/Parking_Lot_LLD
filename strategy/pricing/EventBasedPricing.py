import math
from datetime import datetime
from enums.VehicleType import VehicleType
from strategy.pricing.PricingStrategy import PricingStrategy

class EventBasedPricing(PricingStrategy):
    EVENT_HOURLY_RATES = {
        VehicleType.CAR: 50.0,
        VehicleType.BIKE: 30.0,
        VehicleType.TRUCK: 70.0,
    }

    def calculate_fee(self, vehicle_type, entry_time, exit_time):
        duration_minutes = (exit_time - entry_time).total_seconds() / 60
        hours = math.ceil(duration_minutes / 60.0)
        rate_per_hour = self.EVENT_HOURLY_RATES.get(vehicle_type, 0.0)
        return rate_per_hour * hours